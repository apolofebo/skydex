"""From the public IRTF/SpeX frames to the spectrum of J1421+0143 (NSC DR2 95282_2177).

Usage: python reduce_spectrum.py RAW_DIR ARC_SOLUTION STAR_TEMPLATE > spectrum.csv

RAW_DIR        frames 114, 115, 122-125, 126-139 of 2025-04-27, programme 2025A040, from
               https://irsa.ipac.caltech.edu/data/IRTF/2025A/20250427/data/2025A040/
ARC_SOLUTION   Prism_wavecalinfo.fits of the uSpeX set-up in pyspextool 2.5.1
STAR_TEMPLATE  M4.5V_Gl268AB.fits, IRTF Spectral Library (Rayner et al. 2009); the pair's
               own star has the colour of an M4 to M5 dwarf (Gaia BP-RP 3.08) and was observed just before

Steps: subtract frame pairs (object at two places on the slit), flatten, mask cosmic-ray
hits, set wavelengths with the argon lamp, extract, then divide by the star's own
spectrum over its template, which takes out the instrument and most of our air.
"""
import glob
import sys

import numpy as np
from astropy.io import fits
from scipy.ndimage import binary_dilation, gaussian_filter1d, median_filter, uniform_filter
from scipy.signal import correlate

RAW, ARC, TEMPLATE = sys.argv[1:4]
FILES = {name.split(".")[-3]: name for name in glob.glob(RAW + "/*.fits")}
ROWS, COLS = slice(860, 1045), slice(960, 1900)
GAIN, READ_NOISE = 1.5, 12.0
SLIT_POSITION = {"star": 10.5, "companion": 12.0}  # rows from the trace of HR 5511
AIR = {"star": 1.79, "companion": 2.33}  # mean airmass


def read(number):
    with fits.open(FILES[f"{number:05d}"]) as hdu:
        head = hdu[0].header
        return hdu[0].data.astype(float)[ROWS, COLS] / head["DIVISOR"], head["ITIME"] * head["CO_ADDS"]


lamp = np.median([read(i)[0] for i in range(128, 133)], axis=0)
inside = np.where(lamp[:, 350:450].mean(1) > 0.5 * lamp[:, 350:450].mean(1).max())[0]
TOP, END = inside[0] + 4, inside[-1] - 4
flat = np.ones_like(lamp)
flat[TOP:END] = lamp[TOP:END] / np.maximum(gaussian_filter1d(lamp[TOP:END].mean(0), 6), 1)
flat = np.where((flat > 0.6) & (flat < 1.4), flat, np.nan)
row, col = np.arange(END - TOP)[:, None], np.arange(lamp.shape[1])


def wavelengths():
    known = fits.getdata(ARC)
    seen = np.nansum(read(133)[0][TOP:END], 0)
    root = lambda v: np.sign(v) * np.sqrt(abs(v))
    a, b = root(seen - np.median(seen)), root(np.nan_to_num(known[1] - np.nanmedian(known[1])))
    match = correlate(a - a.mean(), b - b.mean(), "full")
    peak = match.argmax()
    p = np.polyfit(np.arange(-2, 3), match[peak - 2 : peak + 3], 2)
    shift = peak - (len(b) - 1) - p[1] / 2 / p[0]
    return np.interp(col - shift, np.arange(known.shape[1]), known[0], left=np.nan, right=np.nan)


def pair(first, second, clean=False):
    (a, t), (b, _) = read(first), read(second)
    diff = (a - b) / flat / t
    var = (np.maximum(a + b, 0) / GAIN + 2 * READ_NOISE**2 / GAIN**2 / 32) / flat**2 / t**2
    if clean:  # cosmic-ray hits: compact spots far above the noise of their own columns
        d = diff[TOP:END]
        r = d - np.nanmedian(d, 0)
        noise = np.nan_to_num(1.48 * np.nanmedian(abs(r), 0), nan=1e9)
        u = np.nan_to_num(r / np.maximum(median_filter(noise, 31), 1e-9))
        hit = binary_dilation((abs(uniform_filter(np.clip(u, -30, 30), 5)) > 1.9) | (abs(u) > 6), iterations=4)
        diff[TOP:END] = np.where(hit, np.nan, d)
    return diff, var


def traces():
    """Rows of the two spectra along the detector, from the bright standard HR 5511."""
    diff, out = pair(126, 127)[0], []
    for sign in (1, -1):
        z, x = np.nan_to_num(sign * diff[TOP:END]), np.arange(150, 870, 15)
        light = np.array([np.maximum(z[:, i - 7 : i + 8].sum(1), 0) ** 2 for i in x])
        out.append(np.polyval(np.polyfit(x, light @ np.arange(END - TOP) / light.sum(1), 2), col)[None])
    return out


def star(pairs, tr, offset, half=9.0):
    out = []
    for diff, var in pairs:
        up, down = row - tr[0] - offset, row - tr[1] - offset
        z = diff[TOP:END]
        z = z - np.nanmedian(np.where((abs(up) > 2.2 * half) & (abs(down) > 2.2 * half), z, np.nan), 0)
        box = (abs(up) <= half) * 1.0 - (abs(down) <= half) * 1.0
        out.append((np.nansum(z * box, 0) / 2, np.sqrt(np.nansum(var[TOP:END] * abs(box), 0)) / 2))
    return np.array(out)


def companion(pairs, tr, offset, width=5.0):
    out, s, y = [], width / 2.35, row - (END - TOP) / 2.0
    for diff, var in pairs:
        up, down, z = row - tr[0] - offset, row - tr[1] - offset, diff[TOP:END].copy()
        v = np.where(np.isfinite(z), var[TOP:END], 1e30)
        sky = np.where((abs(up) > 1.8 * width) & (abs(down) > 1.8 * width), z, np.nan)
        mid = np.nanmedian(sky, 0)
        sky = np.where(abs(sky - mid) < 4 * 1.48 * np.nanmedian(abs(sky - mid), 0), sky, np.nan)
        good = np.isfinite(sky)
        n = good.sum(0)
        ym, zm = (y * good).sum(0) / n, np.nansum(sky, 0) / n
        slope = np.nansum((y - ym) * (sky - zm), 0) / np.where(good, (y - ym) ** 2, 0).sum(0)
        z -= zm + slope * (y - ym)
        shape = np.exp(-0.5 * (up / s) ** 2) - np.exp(-0.5 * (down / s) ** 2)
        shape /= np.exp(-0.5 * (np.arange(-40, 41) / s) ** 2).sum()
        ok = np.isfinite(z)
        for _ in range(3):
            flux = np.where(ok, z * shape / v, 0).sum(0) / np.where(ok, shape**2 / v, 0).sum(0)
            left = (z - flux * shape) / np.sqrt(v)
            extra = np.maximum(1, 1.48 * np.nanmedian(abs(left), 0))
            ok = np.isfinite(z) & (abs(left) < 5 * extra)
        out.append((flux, extra / np.sqrt(np.where(ok, shape**2 / v, 0).sum(0))))
    return np.array(out)


def mean(spectra):
    w = 1 / spectra[:, 1] ** 2
    return (spectra[:, 0] * w).sum(0) / w.sum(0), w.sum(0) ** -0.5


if __name__ == "__main__":
    np.seterr(all="ignore")
    wave, tr = wavelengths(), traces()
    host = mean(star([pair(122, 123), pair(125, 124)], tr, SLIT_POSITION["star"]))[0]
    faint = [pair(134, 135, True), pair(137, 136, True), pair(138, 139, True)]
    flux, error = mean(companion(faint, tr, SLIT_POSITION["companion"]))
    template = fits.getdata(TEMPLATE)
    response = host / np.interp(wave, template[0], gaussian_filter1d(np.nan_to_num(template[1]), 25))
    # the companion was seen through more air than the star: deepen the air's own bands to match
    clear = ((1.03, 1.075), (1.25, 1.30), (1.60, 1.70), (2.10, 2.25))
    level = [np.log(np.nanmedian(response[(wave > a) & (wave < b)])) for a, b in clear]
    smooth = np.exp(np.polyval(np.polyfit([np.mean(c) for c in clear], level, 3), wave))
    air = np.clip(response / smooth, 0.02, 1)
    response = response * air ** ((AIR["companion"] - AIR["star"]) / AIR["star"])
    flux, error = flux / response, error / response
    use = (wave > 0.95) & (wave < 2.40) & np.isfinite(flux) & np.isfinite(error)
    one = np.nanmedian(flux[(wave > 1.24) & (wave < 1.32)])
    print("wavelength_um,flux_relative,flux_error")
    for w, f, e in zip(wave[use], flux[use], error[use]):
        print(f"{w:.5f},{f / one:.4f},{e / one:.4f}")
