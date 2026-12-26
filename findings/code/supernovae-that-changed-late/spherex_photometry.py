"""Brightness at one place in SPHEREx images (level 2, IRSA), two ways.

Usage: python3 spherex_photometry.py FOLDER "SN 2024pkt"
FOLDER holds one small file per exposure of spherex_exposures.csv (EXPOSURE.npz), cut from the
SPHEREx images of https://irsa.ipac.caltech.edu : I (image, MJy/sr), V (variance), F (flags),
31 x 31 pixels each, x and y (place of the object, from the image's own coordinates) and det.
Prints exposure, wavelength, flux of a fit (round Gaussian blurred by the pixel, plus a sloping sky)
and flux in a circle of 2.5 pixels, with errors, in mJy.
"""
import csv, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BAD = sum(1 << b for b in (0, 1, 2, 6, 7, 9, 10, 11, 14, 15, 17, 19))      # flagged pixels left out
WIDTH = dict(D1=.55, D2=.60, D3=.65, D4=.70, D5=.85, D6=.95)               # Gaussian sigma in pixels
MJY = (6.15 / 206265) ** 2 * 1e9
yy, xx = np.mgrid[:31, :31]


def measure(path):
    z = np.load(path)
    I, V, x, y = z["I"].astype(float), z["V"].astype(float), float(z["x"]), float(z["y"])
    s, bad, r = WIDTH[str(z["det"])], ((z["F"] & BAD) != 0) | ~np.isfinite(I), np.hypot(xx - x, yy - y)
    m = (r < 4.2) & ~bad
    if bad[r < 1.6].any() or m.sum() < 35:
        return None
    g = sum(np.exp(-((xx - x + a) ** 2 + (yy - y + b) ** 2) / 2 / s**2) for a in (-.33, 0, .33) for b in (-.33, 0, .33))
    g = g / 9 / (2 * np.pi * s * s)
    M = np.c_[g[m], np.ones(m.sum()), (xx - x)[m], (yy - y)[m]]
    w = 1 / np.sqrt(V[m] + (.02 * I[m]) ** 2)
    c = np.linalg.lstsq(M * w[:, None], I[m] * w, rcond=None)[0]
    chi = (((I[m] - M @ c) * w) ** 2).mean()
    e = np.sqrt(np.linalg.inv((M * w[:, None]).T @ (M * w[:, None]))[0, 0]) * max(1, chi**.5)
    sky, part = np.median(I[(r > 4) & (r < 7) & ~bad]), np.clip(3 - r, 0, 1)
    k = (r < 4) & ~bad
    return c[0] * MJY, e * MJY, ((I - sky) * part)[k].sum() * MJY, np.sqrt((V * part**2)[k].sum()) * MJY


if __name__ == "__main__":
    for row in csv.DictReader(open(os.path.join(HERE, "spherex_exposures.csv"))):
        f = os.path.join(sys.argv[1], row["exposure"] + ".npz")
        if row["object"] == sys.argv[2] and os.path.exists(f):
            q = measure(f)
            if q:
                print(row["exposure"], row["wavelength_um"], *("%.3f" % v for v in q))
