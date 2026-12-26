"""Look for the cold object in public DECam images of 2018 and 2019.

The object passed within 0.6 arcsec of a faint star (Gaia DR3 5364167763323051520) in those years, so each image is
fitted with that star, one more faint fixed source beside it, and a source at the place that the WISE motion predicts.
The image sharpness and the alignment come from other stars in the same image. As a control, the same fit is made
at ten other places at the same distance from the star.

Input:  decam_frames.csv (beside this script): one cutout link per image (NOIRLab Astro Data Lab). Two images were left
        out: in one the star falls on repaired bad pixels, the other has no brightness calibration.
        decam_field_stars.csv (beside this script): isolated Gaia DR3 stars in the field.
Output: decam_flux.csv in the current directory, and a summary on the screen. Brightness is in AB magnitudes.
"""
import csv
import os
import sys
import urllib.request
import warnings

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from scipy.optimize import least_squares

warnings.simplefilter("ignore", FITSFixedWarning)
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = sys.argv[1] if len(sys.argv) > 1 else "decam_cutouts"
STAR = (157.14808195, -49.54775534)          # the faint star, Gaia DR3, moved to 2018
THIRD = (-0.40, -1.30)                       # the other fixed source: arcsec east and north of the star, from the z images
OBJECT = (157.148177, -49.547936)            # the cold object in 2018.0
MOTION = (-0.542, 0.482)                     # arcsec a year, east and north, from WISE
BRIGHT = (2.55, -3.45)                       # the bright star: arcsec east and north of the faint star
COS = np.cos(np.radians(STAR[1]))


def load(row):
    """Return the image, its sky coordinates and its zero point, downloading the cutout once."""
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, row["file"])
    if not os.path.exists(path):
        urllib.request.urlretrieve(row["link"], path)
    with fits.open(path) as hdus:
        hdu = [h for h in hdus if h.data is not None][0]
        return hdu.data.astype(float), WCS(hdu.header), float(hdu.header["MAGZERO"])


def moffat(shape, x, y, x0, y0):
    """Elliptical star image with peak 1."""
    a, b, angle, beta = shape
    c, s = np.cos(angle), np.sin(angle)
    u, v = (x - x0) * c + (y - y0) * s, -(x - x0) * s + (y - y0) * c
    return (1 + (u / a) ** 2 + (v / b) ** 2) ** (-beta)


def field_stars(image, wcs, year, sky, noise, gaia):
    """Fit isolated Gaia stars: they give the alignment and the shape of a star image."""
    found = []
    yy, xx = np.mgrid[-7:8, -7:8].astype(float)
    for ra, dec, pmra, pmdec in gaia:
        x, y = wcs.all_world2pix(ra + (year - 2016) * pmra / 3.6e6 / COS, dec + (year - 2016) * pmdec / 3.6e6, 0)
        xi, yi = int(round(float(x))), int(round(float(y)))
        if min(xi, yi) < 9 or xi > image.shape[1] - 10 or yi > image.shape[0] - 10:
            continue
        cut = image[yi - 7:yi + 8, xi - 7:xi + 8] - sky
        if cut.max() < 12 * noise or cut.max() > 25000:
            continue
        fit = least_squares(
            lambda p: ((p[0] * moffat((p[3], p[3], 0, p[4]), xx, yy, p[1], p[2]) + p[5]) - cut).ravel() / noise,
            [cut.max(), x - xi, y - yi, 3.0, 2.5, 0.0],
            bounds=([0, -5, -5, 0.8, 1.2, -9 * noise], [1e6, 5, 5, 12, 8, 9 * noise]), loss="soft_l1")
        found.append((fit.x[1] - (x - xi), fit.x[2] - (y - yi), fit.x[3], fit.x[4], fit.x[0], fit.x[1], fit.x[2], cut - fit.x[5]))
    if len(found) < 4:
        return None
    dx, dy = np.median([f[0] for f in found]), np.median([f[1] for f in found])

    def residual(shape):
        parts = []
        for f in found:
            model = moffat(shape, xx, yy, f[5], f[6]).ravel()
            design = np.stack([model, np.ones_like(model)], 1)
            weight = 1 / np.sqrt(noise ** 2 + (0.03 * f[4] * model) ** 2 + np.maximum(f[7].ravel(), 0) * noise ** 2 / max(sky, 1))
            best = np.linalg.lstsq(design * weight[:, None], f[7].ravel() * weight, rcond=None)[0]
            parts.append((f[7].ravel() - design @ best) * weight)
        return np.concatenate(parts)

    width = np.median([f[2] for f in found])
    shape = least_squares(residual, [width, width, 0.3, np.median([f[3] for f in found])],
                          bounds=([0.5, 0.5, -4, 1.2], [15, 15, 4, 9]), loss="soft_l1").x
    return dx, dy, shape


def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, "decam_frames.csv"))))
    gaia = [tuple(float(r[k]) for k in ("ra", "dec", "pmra", "pmdec")) for r in csv.DictReader(open(os.path.join(HERE, "decam_field_stars.csv")))]
    out = []
    for row in rows:
        year = float(row["year"])
        image, wcs, zero = load(row)
        sky = np.nanmedian(image)
        noise = 1.4826 * np.nanmedian(abs(image - sky))
        stars = field_stars(image, wcs, year, sky, noise, gaia)
        if stars is None:
            continue
        dx, dy, shape = stars
        seeing = 2 * np.sqrt(shape[0] * shape[1] * (2 ** (1 / shape[3]) - 1)) * 0.263
        if seeing > 1.0:
            continue

        def pixel(east, north):
            x, y = wcs.all_world2pix(STAR[0] + east / 3600 / COS, STAR[1] + north / 3600, 0)
            return float(x) + dx, float(y) + dy

        ygrid, xgrid = np.mgrid[0:image.shape[0], 0:image.shape[1]].astype(float)
        x0, y0 = pixel(0, 0)
        bx, by = pixel(*BRIGHT)
        near = np.hypot(xgrid - x0, ygrid - y0)
        radius = np.hypot(xgrid - bx, ygrid - by)
        rings = np.arange(3, 40, 1.0)
        halo = [np.median((image - sky)[(abs(radius - r) < 0.8) & (near > 9)]) for r in rings]
        flat = image - sky - np.interp(radius, rings, halo)         # the halo of the bright star is taken out
        use = (near < 8) & (radius > 6.5)
        x, y, data = xgrid[use], ygrid[use], flat[use]
        weight = 1 / (noise ** 2 + np.maximum((image - sky)[use], 0) * noise ** 2 / max(sky, 1))
        to_flux = np.pi * shape[0] * shape[1] / (shape[3] - 1) * 10 ** (-0.4 * (zero - 25))

        def fit(east, north):
            design = np.stack([moffat(shape, x, y, *pixel(east, north)), moffat(shape, x, y, x0, y0),
                               moffat(shape, x, y, *pixel(*THIRD)), np.ones_like(x), x - x0, y - y0], 1)
            cov = np.linalg.inv((design * weight[:, None]).T @ design)
            best = cov @ ((design * weight[:, None]).T @ data)
            return best[0] * to_flux, np.sqrt(cov[0, 0]) * to_flux, best[1] * to_flux

        east = (OBJECT[0] - STAR[0]) * COS * 3600 + MOTION[0] * (year - 2018)
        north = (OBJECT[1] - STAR[1]) * 3600 + MOTION[1] * (year - 2018)
        flux, err, star = fit(east, north)
        size, angle = np.hypot(east, north), np.arctan2(north, east)
        controls = [fit(size * np.cos(angle + a), size * np.sin(angle + a))[0] for a in np.radians(np.arange(45, 316, 30))]
        out.append(dict(file=row["file"], filter=row["filter"], year=year, seeing=seeing, east=east, north=north,
                        flux=flux, err=err, star=star, controls=controls))
    with open("decam_flux.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow("file,filter,year,seeing_arcsec,east_arcsec,north_arcsec,object_flux,object_err,star_flux,mean_of_controls".split(","))
        for o in out:
            w.writerow([o["file"], o["filter"], o["year"]] + ["%.2f" % o[k] for k in ("seeing", "east", "north", "flux", "err", "star")]
                       + ["%.2f" % np.mean(o["controls"])])
    print("flux unit: AB magnitude 25; error = fit error and scatter of the ten control places added in quadrature")
    for band in "izY":
        for name, low, high in (("2018", 2018, 2019), ("2019", 2019, 2020)):
            some = [o for o in out if o["filter"] == band and low < o["year"] < high]
            if not some:
                continue
            w = np.array([1 / o["err"] ** 2 for o in some])
            flux = sum(o["flux"] * v for o, v in zip(some, w)) / w.sum()
            control = np.sum([np.array(o["controls"]) * v for o, v in zip(some, w)], 0) / w.sum()
            err = np.hypot(w.sum() ** -0.5, control.std(ddof=1))
            mag = "AB %.2f" % (25 - 2.5 * np.log10(flux)) if flux > 2 * err else "AB > %.2f (2 sigma)" % (25 - 2.5 * np.log10(max(flux, 0) + 2 * err))
            print(f"{band} {name}: {len(some)} images, object {flux:5.1f} +- {err:4.1f}, controls {control.mean():5.1f}, {mag}")


if __name__ == "__main__":
    main()
