"""Search the SDSS-V APOGEE spectrum of HD 7977 for the light of a cool companion.

Usage: python companion_spectrum.py DATA_FOLDER   (needs numpy, scipy, astropy)

The 416 spectra (apStar files of data release 19, about 900 MB) are downloaded into
DATA_FOLDER; files already there are kept. The analysis then takes a few minutes.

The bright star is modelled with principal components of comparison stars, and the
companion with one observed M dwarf at a trial velocity, both fitted together; results
are averaged over the M dwarfs. Every comparison star goes through the same fit, with a
basis built without it. M dwarfs are also planted in comparison stars to test the method.

spectrum_stars.csv lists the 400 APOGEE stars most similar to HD 7977 in temperature,
gravity, metallicity, colour and absolute magnitude (without those that have broad lines,
a velocity offset above 1 km/s or a poor match to the mean spectrum), and 15 well observed
M dwarfs of 3400-3850 K, the range that fits the companion best.
"""
import argparse
import csv
import os
import socket
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from astropy.io import fits
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d

TARGET = ("2M01203159+6152569", "apo25m", 11721)         # HD 7977
URL = ("https://data.sdss.org/sas/dr19/spectro/apogee/redux/1.3/stars/"
       "{tel}/{group}/{healpix}/apStar-1.3-{tel}-{name}.fits")

C_KMS = 299792.458
N_PIXELS = 8575                       # apStar grid, log10(wavelength) step 6e-6
LOG_STEP = 6e-6 * np.log(10)
DETECTORS = {"1.51-1.58um": (260, 3250), "1.59-1.64um": (3600, 6060),
             "1.65-1.70um": (6370, 8310)}                # pixel ranges without the edges
USED = np.concatenate([np.arange(a, b) for a, b in DETECTORS.values()])
BANDS = {"all": slice(0, len(USED))}  # the same ranges as positions in USED
BANDS.update((name, slice(*np.searchsorted(USED, ends))) for name, ends in DETECTORS.items())
BAD_BITS = 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 16384   # APOGEE pixel mask

SMOOTHING = 50                        # pixels, width of the running mean
VELOCITIES = np.arange(-40.0, 41.0)   # trial velocities, km/s
N_FOLDS = 8
BINARY_SN = 5                         # comparison stars above this leave the basis
TEMPLATE_ZERO_ERROR = 0.25            # km/s, adopted for the M dwarfs' own velocity scale


def download(star, folder):
    """Fetch the spectrum of a star unless it is there already; return its path."""
    name, tel, healpix = star
    path = os.path.join(folder, name + ".fits")
    url = URL.format(tel=tel, group=healpix // 1000, healpix=healpix, name=name)
    for wait in range(1, 11):
        if os.path.exists(path):
            break
        try:
            urllib.request.urlretrieve(url, path + ".part")
            os.replace(path + ".part", path)     # so a broken download is never kept
        except OSError:
            if wait == 10:
                raise
            time.sleep(wait)
    return path


def read_spectrum(path):
    """Return flux divided by its running mean, its error (inf where bad), and the S/N."""
    with fits.open(path) as hdus:
        # The first row is the combined spectrum, at rest on the pipeline velocity.
        flux, error, mask = (np.atleast_2d(hdus[i].data)[0] for i in (1, 2, 3))
        sn = hdus[0].header["SNR"]
    flux, error = flux.astype(float), error.astype(float)
    good = (flux > 0) & (error > 0) & (mask.astype(int) & BAD_BITS == 0)
    good &= error < 0.2 * np.median(flux[USED][flux[USED] > 0])
    norm_flux, norm_error = np.ones(N_PIXELS), np.full(N_PIXELS, np.inf)
    for a, b in DETECTORS.values():
        g = good[a:b]
        # A plain running mean is linear in the flux, so the light of two stars simply adds.
        smooth = (gaussian_filter1d(np.where(g, flux[a:b], 0), SMOOTHING, mode="constant")
                  / np.maximum(gaussian_filter1d(g.astype(float), SMOOTHING, mode="constant"), 1e-6))
        x = np.arange(b - a)
        # Bad pixels are bridged, so that the principal components can use every star.
        norm_flux[a:b] = np.interp(x, x[g], flux[a:b][g] / smooth[g])
        norm_error[a:b][g] = error[a:b][g] / smooth[g]
    return norm_flux, norm_error, sn


def shift(spectrum, velocity):
    """Redshift a spectrum by each velocity (km/s); return the used pixels only."""
    x = USED - np.log1p(np.atleast_1d(velocity)[:, None] / C_KMS) / LOG_STEP
    return CubicSpline(np.arange(N_PIXELS), spectrum)(x)


def line_terms(mean):
    """Mean spectrum with free level, depth, line shift and line width."""
    slope = np.gradient(mean)
    return np.stack([np.ones(N_PIXELS), mean, slope, np.gradient(slope)])[:, USED]


def star_velocity(spectrum, mean):
    """Velocity of a star relative to the mean comparison star, from the line shifts."""
    c = np.linalg.lstsq(line_terms(mean).T, spectrum, rcond=None)[0]
    return -c[2] / c[1] * LOG_STEP * C_KMS


class StarModel:
    """Mean, line shift, line width and principal components of a set of stars."""

    def __init__(self, flux, error, n_components):
        self.mean = flux.mean(0)
        spread = 1.4826 * np.median(np.abs(flux - np.median(flux, 0)), 0)[USED]
        weight = 1 / np.maximum(spread, 0.002)
        axes = np.linalg.svd((flux - self.mean)[:, USED] * weight, full_matrices=False)[2]
        self.basis = np.vstack([line_terms(self.mean), axes[:n_components] / weight])
        # What the basis leaves in its own stars is noise that the errors do not include.
        scaled = np.linalg.qr((self.basis * weight).T)[0]
        y = flux[:, USED] * weight
        left = (y - (y @ scaled) @ scaled.T) / weight
        left[~np.isfinite(error[:, USED])] = np.nan
        floor = 1.4826 * np.nanmedian(np.abs(left), 0) / np.sqrt(1 - n_components / len(flux))
        self.floor = np.where(np.isfinite(floor), floor, np.inf)


class Fit:
    """Joint fit of star and companion; set up once for a given star and its errors."""

    def __init__(self, model, error, templates, pixels=slice(None)):
        self.model, self.templates, self.pixels = model, templates, pixels
        self.weight = (error[USED] ** 2 + model.floor ** 2 + 0.001 ** 2)[pixels].astype(np.float32) ** -0.5
        self.q = np.linalg.qr((model.basis[:, pixels] * self.weight).T)[0].astype(np.float32)
        self.t = templates[..., pixels] * self.weight
        t_q = self.t @ self.q
        # Only the part of the template that the star model cannot imitate counts.
        self.norm = (self.t ** 2).sum(-1) - (t_q ** 2).sum(-1)

    def scan(self, spectrum):
        """Return light share and signal-to-noise for each template and velocity."""
        y = (spectrum[self.pixels] * self.weight).astype(np.float32)
        left = y - self.q @ (self.q.T @ y)
        noise = np.sqrt(left @ left / (np.count_nonzero(self.weight) - self.q.shape[1]))
        product = self.t @ left
        return product / self.norm, product / np.sqrt(self.norm) / noise

    def measure(self, spectrum):
        """Return velocity, light share and S/N at the peak, averaged over the templates."""
        share, sn = self.scan(spectrum)
        velocity, height = np.array([find_peak(s) for s in sn]).T
        light = [np.interp(v, VELOCITIES, f) for v, f in zip(velocity, share)]
        return velocity.mean(), np.mean(light), height.mean()

    def star_shift(self, spectrum, velocity, light):
        """The star's own velocity once the companion's light has been taken out."""
        nearest = np.argmin(np.abs(VELOCITIES - velocity))
        star = spectrum - light * self.templates[:, nearest].mean(0)
        weighted = (self.model.basis * self.weight).T
        coefficients = np.linalg.lstsq(weighted, star * self.weight, rcond=None)[0]
        return star_velocity(coefficients @ self.model.basis, self.model.mean)


def find_peak(curve):
    """Velocity and height of the highest point, from a parabola through three points."""
    i = np.clip(np.argmax(curve), 1, len(curve) - 2)
    a, b, c = curve[i - 1:i + 2]
    step = np.clip(0.5 * (a - c) / min(a - 2 * b + c, -1e-9), -1, 1)
    return VELOCITIES[i] + step, b - 0.25 * (a - c) * step


def robust(x):
    """Median and robust standard deviation."""
    return np.median(x), 1.4826 * np.median(np.abs(x - np.median(x)))


def leave_out(flux, error, clean, n_components):
    """Split the stars into folds; yield a model made without the fold, and its members."""
    fold = np.arange(len(flux)) % N_FOLDS
    for k in range(N_FOLDS):
        others = clean & (fold != k)
        yield StarModel(flux[others], error[others], n_components), np.flatnonzero(fold == k)


def scan_comparison_stars(flux, error, clean, templates, n_components, bands):
    """S/N against velocity, averaged over the templates, for every band and star."""
    curves = np.zeros((len(bands), len(flux), len(VELOCITIES)))
    for model, members in leave_out(flux, error, clean, n_components):
        for i in members:
            for b, band in enumerate(bands):
                fit = Fit(model, error[i], templates, BANDS[band])
                curves[b, i] = fit.scan(flux[i, USED])[1].mean(0)
    return curves


def planting_test(flux, error, hosts, clean, templates, template_flux, n_components, light):
    """Add M dwarfs to the host stars; return velocity errors and recovered/true light."""
    rng = np.random.default_rng(1)
    results = []
    for model, members in leave_out(flux, error, clean, n_components):
        for i in np.intersect1d(members, hosts):
            # One half of the M dwarfs is planted, the other half recovers them.
            half, host = i % 2, flux[i, USED]
            fit = Fit(model, error[i], templates[half::2])
            own = star_velocity(host, model.mean)
            for _ in range(5):
                j, true = rng.choice(np.arange(1 - half, len(templates), 2)), rng.uniform(-15, 15)
                mixed = (1 - light) * host + light * shift(template_flux[j], true)[0]
                velocity, share, _ = fit.measure(mixed)
                velocity -= fit.star_shift(mixed, velocity, share)
                results.append((velocity - (true - own), share / light))
    return np.array(results).T


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", help="folder for the downloaded spectra")
    parser.add_argument("--components", type=int, default=60, help="size of the star model")
    parser.add_argument("--out", default="companion_spectrum.csv")
    args = parser.parse_args()

    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spectrum_stars.csv")) as f:
        rows = list(csv.DictReader(f))
    stars = [TARGET] + [(r["apogee_id"], r["telescope"], int(r["healpix"])) for r in rows]
    os.makedirs(args.folder, exist_ok=True)
    socket.setdefaulttimeout(90)
    with ThreadPoolExecutor(4) as pool:
        target_path, *paths = pool.map(lambda star: download(star, args.folder), stars)
    star_paths = [p for p, r in zip(paths, rows) if r["role"] == "comparison"]
    template_paths = [p for p, r in zip(paths, rows) if r["role"] == "template"]

    target, target_error, target_sn = read_spectrum(target_path)
    flux, error, sn = map(np.array, zip(*map(read_spectrum, star_paths)))
    template_flux = [read_spectrum(p)[0] for p in template_paths]
    templates = np.array([shift(t, VELOCITIES) for t in template_flux], dtype=np.float32)

    # Some comparison stars are binaries themselves. Two rounds find them; they leave
    # the basis but stay in the comparison.
    clean = np.ones(len(flux), bool)
    for _ in range(2):
        curves = scan_comparison_stars(flux, error, clean, templates, args.components, ["all"])[0]
        clean = curves.max(1) < BINARY_SN
    curves = scan_comparison_stars(flux, error, clean, templates, args.components, BANDS)
    print(f"{len(flux)} comparison stars ({clean.sum()} with no signal above {BINARY_SN} form the basis), "
          f"{len(templates)} M dwarfs")

    spectrum = target[USED]
    model = StarModel(flux[clean], error[clean], args.components)
    band_fits = [Fit(model, target_error, templates, p) for p in BANDS.values()]
    velocity, light, height = band_fits[0].measure(spectrum)
    own = band_fits[0].star_shift(spectrum, velocity, light)

    # The hosts are clean stars observed about as well as HD 7977.
    hosts = np.flatnonzero(clean & (sn > 200) & (sn < 380))[:120]
    offsets, ratio = planting_test(flux, error, hosts, clean, templates, template_flux,
                                   args.components, light)
    bias, scatter = robust(offsets)
    recovery, recovery_scatter = robust(ratio)
    velocity_error = np.hypot(scatter, TEMPLATE_ZERO_ERROR)

    print(f"\nHD 7977 (S/N of the spectrum {target_sn:.0f})")
    print(f"  velocity, companion minus star   {velocity - own:+.2f} +- {velocity_error:.2f} km/s")
    print(f"    (measured {velocity:+.2f}, star's own shift {own:+.2f})")
    print(f"  share of the H-band light        {100 * light / recovery:.1f} "
          f"+- {100 * light * recovery_scatter / recovery ** 2:.1f} %"
          f"   (measured {100 * light:.1f} %, recovery {recovery:.3f})")
    print(f"  signal-to-noise                  {height:.1f}")

    print("\nComparison stars at the same velocity, signal-to-noise")
    print("  band          HD 7977: velocity  S/N  | stars:   5 %  median   95 %   max  robust sigma")
    at = np.argmin(np.abs(VELOCITIES - velocity))
    for name, fit, c in zip(BANDS, band_fits, curves):
        v, _, s = fit.measure(spectrum)
        low, mid, high, top = np.percentile(c[:, at], [5, 50, 95, 100])
        print(f"  {name:12s}  {v - own:+15.2f} {s:6.1f}  | {low:12.1f} {mid:7.1f} {high:6.1f} {top:6.1f}"
              f" {robust(c[:, at])[1]:8.1f}")
    print(f"  {np.sum(curves[0][:, at] >= height)} of {len(flux)} reach {height:.1f} at this velocity, "
          f"{np.sum(curves[0].max(1) >= height)} at any velocity; lowest value {curves[0].min():.1f}\n")

    print(f"Planting test: {len(ratio)} M dwarfs of {100 * light:.1f} % light, -15 to +15 km/s")
    print(f"  velocity bias {bias:+.2f}, scatter {scatter:.2f} km/s, 95 % within "
          f"{np.percentile(np.abs(offsets), 95):.2f}")
    print(f"  recovered/true light {recovery:.3f}, scatter {recovery_scatter:.3f}")

    # The table is companion minus star: shift the curves by the star's own velocity.
    # The limits need no shift, as the comparison stars are at rest within 1 km/s.
    own_curves = [np.interp(VELOCITIES + own, VELOCITIES, fit.scan(spectrum)[1].mean(0))
                  for fit in band_fits]
    limits = np.percentile(curves[0], [5, 95], axis=0)
    header = ["velocity_kms", *("sn_" + b for b in BANDS), "comparison_5pct", "comparison_95pct"]
    np.savetxt(args.out, np.transpose([VELOCITIES, *own_curves, *limits]), "%.2f",
               delimiter=",", header=",".join(header), comments="")


if __name__ == "__main__":
    main()
