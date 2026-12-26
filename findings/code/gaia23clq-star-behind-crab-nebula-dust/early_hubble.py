"""Brightness of the star in the WFPC2 images of 1994 to 2008.
python3 early_hubble.py FOLDER   FOLDER holds, for each public _c0m.fits exposure (MAST), the 800 x 800 chip with the star as a FITS file
with EXPSTART, EXPTIME, DATE-OBS, ATODGAIN, CHIP and FILT in its header. Needs numpy, scipy, astropy.
Exposures of 900 s and more in F547M overfill the pixels in the core of the star. There its light is measured from 0.5 to 1.6 arcsec
from the centre, without the bleeding columns. Shorter and narrow-band exposures are compared with eight stars around it."""
import collections, glob, os, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, median_filter

STAR = (83.61764, 22.00854)
# right ascension, declination, magnitudes fainter than the star in F550M on 21 January 2015
OTHERS = [(83.61130, 22.00841, 1.75), (83.61201, 22.00020, 2.47), (83.61360, 22.00144, 1.01), (83.61434, 21.99898, 2.22),
          (83.61650, 22.01155, 1.21), (83.61837, 22.01768, 1.64), (83.62193, 22.00375, 1.42), (83.62389, 22.00879, 1.52)]
STEP = .0996                                        # arcsec per pixel
GAIN = {7.: 1., 15.: 2.036}                         # counts of the two amplifier settings


def centre(q, x, y, box=.5):
    n = 16; i, j = int(round(float(x))), int(round(float(y)))
    if not (n <= i < 800 - n and n <= j < 800 - n): return None
    c = q[j - n:j + n + 1, i - n:i + n + 1]; Y, X = np.mgrid[-n:n + 1, -n:n + 1]; k = np.clip(c - np.median(c), 0, 1500); u, v = x - i, y - j
    for _ in range(6):
        g = np.where(np.hypot(X - u, Y - v) < box / STEP, np.clip(k - .25 * k.max(), 0, None), 0)
        if g.sum() <= 0: return None
        u, v = (g * X).sum() / g.sum(), (g * Y).sum() / g.sum()
    return u + i, v + j


def outer(q, x, y):
    Y, X = np.indices(q.shape); dx, dy = (X - x) * STEP, (Y - y) * STEP; R = np.hypot(dx, dy); ok = (abs(dx) > .25) & (X > 48) & (Y > 48)
    b = np.median(q[(R > 2) & (R < 3) & ok]); total = 0
    for a in np.arange(.5, 1.59, .1):
        v = q[(R >= a) & (R < a + .1) & ok] - b; m = np.median(v); v = v[abs(v - m) < 5.92 * np.median(abs(v - m)) + 1e-9]
        total += v.mean() * np.pi * ((a + .1) ** 2 - a ** 2) / STEP ** 2
    return total


def whole(q, x, y):
    Y, X = np.indices(q.shape); R = np.hypot(X - x, Y - y) * STEP; return ((q - np.median(q[(R > .8) & (R < 1.3)])) * np.clip((.3 - R) / STEP + .5, 0, 1)).sum()


if __name__ == "__main__":
    visits = collections.OrderedDict()
    for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.fits")), key=lambda f: fits.getheader(f)["EXPSTART"]):
        h = fits.getheader(f); long = h.get("FILT", "F547M") == "F547M" and h["EXPTIME"] > 500
        visits.setdefault((os.path.basename(f)[:6], round(h["CRPIX1"]), round(h["CRVAL1"], 4)) if long else f, []).append((f, long))
    print("date,mjd,filter,method,chip,outer_light_counts,fainter_mag")
    for group in visits.values():
        D = [fits.open(f)[0] for f, _ in group]; h, long = D[0].header, group[0][1]; w = WCS(h); q = [np.nan_to_num(k.data.astype(float)) / k.header["EXPTIME"] * 1000 * GAIN[float(k.header["ATODGAIN"])] for k in D]
        if len(q) > 1: a, b = q[:2]; q = np.where(abs(a - b) > 40 + .15 * np.minimum(a, b), np.minimum(a, b), (a + b) / 2)   # cosmic rays
        else: q = q[0]
        x, y = w.all_world2pix(*STAR, 0, quiet=True); g = gaussian_filter(np.minimum(median_filter(q, 3), 600), 2.5); Y, X = np.indices(g.shape)
        j, i = np.unravel_index(np.where((np.hypot(X - x, Y - y) < 30) & (X > 55) & (Y > 55), g, -1e9).argmax(), g.shape); c = centre(q, i, j)
        head = "%s,%.4f,%s" % (h["DATE-OBS"], h["EXPSTART"], h.get("FILT", "F547M"))
        if long: print("%s,outer light,%s,%.0f," % (head, h["CHIP"], outer(q, *c))); continue
        r = []
        for ra, dec, faint in OTHERS:
            if faint > 2: continue
            u, v = w.all_world2pix(ra, dec, 0, quiet=True); p = centre(q, u + c[0] - x, v + c[1] - y, .35)
            if p and np.hypot(p[0] - u - c[0] + x, p[1] - v - c[1] + y) * STEP < .3 and whole(q, *p) > 0: r.append(-2.5 * np.log10(whole(q, *c) / whole(q, *p)) + faint)
        print("%s,against %d stars,%s,,%.3f" % (head, len(r), h["CHIP"], np.median(r)))
