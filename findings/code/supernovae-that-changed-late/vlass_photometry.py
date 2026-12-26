"""Brightness of SN 2004et and PTF10xfl in public VLASS images (3 GHz).

Usage: python3 vlass_photometry.py FOLDER
FOLDER holds the image cutouts (0.05 degree around each supernova, primary-beam corrected) from the
Canadian Astronomy Data Centre, https://ws-uv.canfar.net/minoc/files/<uri>?CIRCLE=ra dec radius ;
the image names are in vlass.csv. Writes one line per image: flux of a point source (the image's own
beam, plus a constant) at the supernova, the noise from 300 random places 15 to 90 arcsec away, and
the offset of a free fit.
"""
import csv, glob, os, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares

POS = {"SN2004et": (308.855667, 60.121594), "PTF10xfl": (34.955924, 15.294948)}


def beam(h, pix):
    return h["BMAJ"] * 3600 / pix / 2.3548, h["BMIN"] * 3600 / pix / 2.3548, np.radians(h["BPA"])


def model(q, X, Y, B):
    a, b, p = B
    A, dx, dy, c = q
    de, dn = -(X - dx), Y - dy
    u, v = de * np.sin(p) + dn * np.cos(p), de * np.cos(p) - dn * np.sin(p)
    return A * np.exp(-u**2 / 2 / a**2 - v**2 / 2 / b**2) + c


def fit(d, B, x, y, free, hw=4):
    ix, iy = int(round(x)), int(round(y))
    if min(ix, iy) < hw or ix >= d.shape[1] - hw or iy >= d.shape[0] - hw:
        return None
    s = d[iy - hw:iy + hw + 1, ix - hw:ix + hw + 1]
    if not np.isfinite(s).all():
        return None
    Y, X = np.mgrid[-hw:hw + 1, -hw:hw + 1]
    if free:
        r = least_squares(lambda q: (model(q, X, Y, B) - s).ravel(), [s.max(), x - ix, y - iy, 0])
        return r.x[0], ix + r.x[1], iy + r.x[2]
    r = least_squares(lambda q: (model([q[0], x - ix, y - iy, 0], X, Y, B) - s).ravel(), [s.max()])
    return r.x[0], x, y


def measure(path, ra, dec, seed=1):
    h = fits.open(path)[0]
    w = WCS(h.header).celestial
    d = np.squeeze(h.data).astype(float) * 1e3
    pix = abs(h.header["CDELT2"]) * 3600
    B = beam(h.header, pix)
    x, y = (float(v) for v in w.world_to_pixel_values(ra, dec))
    rng = np.random.default_rng(seed)
    v = []
    while len(v) < 300:
        t, r = rng.uniform(0, 2 * np.pi), rng.uniform(15, 90) / pix
        q = fit(d, B, x + r * np.cos(t), y + r * np.sin(t), False)
        if q:
            v.append(q[0])
    v = np.array(v)
    e = 1.4826 * np.median(abs(v - np.median(v)))
    g, f = fit(d, B, x, y, True), fit(d, B, x, y, False)
    return h.header["DATE-OBS"][:10], f[0], g[0], e, -(g[1] - x) * pix, (g[2] - y) * pix


if __name__ == "__main__":
    out = csv.writer(sys.stdout)
    out.writerow("object image date forced_mJy free_mJy noise_mJy offset_E_arcsec offset_N_arcsec".split())
    for n, (ra, dec) in POS.items():
        for f in sorted(glob.glob(os.path.join(sys.argv[1], n, "*.fits"))):
            m = measure(f, ra, dec)
            out.writerow([n, os.path.basename(f)[:-5], m[0]] + [f"{v:.3f}" for v in m[1:]])
