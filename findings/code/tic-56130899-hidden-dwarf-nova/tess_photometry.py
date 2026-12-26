#!/usr/bin/env python3
"""From a TESScut file to a light curve, as used for all TESS tables here (numpy, astropy).

  python3 tess_photometry.py CUTOUT.fits RA DEC OUT.csv [small]

Two apertures: radius 1.5 pixels (column flux_small, used for the clock and the eclipse) and 2.2 pixels
(flux_large, used for the outbursts), pixels at the edge counted in part. Background: a plane fitted in
every image to the faint pixels away from the star; images with much scattered light are left out.
Times are corrected to the barycentre for the position of the star.
With "small" only the first is written, which keeps the long tables short.
Cutouts: https://mast.stsci.edu/tesscut/ (13 x 13 pixels for TIC 56130899, 9 x 9 for the comparison star).
"""
import sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord, get_body_barycentric
import astropy.units as u


def bary(t, tc, ra, de):
    jd = Time(t - tc + 2457000, format="jd", scale="tdb")
    p = get_body_barycentric("earth", jd).xyz.to(u.au).value
    n = SkyCoord(ra * u.deg, de * u.deg).cartesian.xyz.value
    return t - tc + (p.T @ n) * 499.004784 / 86400


path, ra, de, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
h = fits.open(path)
d = h[1].data
t, q = np.array(d["TIME"], float), np.array(d["QUALITY"])
f, tc = np.array(d["FLUX"], np.float32), np.array(d["TIMECORR"], float)
ok = np.isfinite(t) & (t > 0) & ((q & 0b1001010011111111) == 0) & np.isfinite(f).all((1, 2)) & (np.abs(f).sum((1, 2)) > 0)
t, f = bary(t[ok], tc[ok], ra, de), f[ok]
x0, y0 = WCS(h[2].header).all_world2pix(ra, de, 0)
n1, n2 = f.shape[1:]
yy, xx = np.mgrid[:n1, :n2]
r = np.hypot(xx - x0, yy - y0)
med = np.median(f[::max(1, len(f) // 500)], 0)
mask = (med < np.percentile(med, 45)) & (r > (4 if n1 > 15 else 3.5))
A = np.c_[np.ones(n1 * n2), (xx - n2 / 2).ravel(), (yy - n1 / 2).ravel()]
m = mask.ravel()
X = np.linalg.lstsq(A[m], f.reshape(len(f), -1)[:, m].T, rcond=None)[0]
g = f - (A @ X).T.reshape(f.shape)
S, L = ((g * np.clip(a + 0.5 - r, 0, 1)).sum((1, 2)) for a in (1.5, 2.2))
k = X[0] < np.median(X[0]) + 250
cols, head = (np.c_[t, S], "btjd_tdb,flux_small") if sys.argv[5:] == ["small"] else (np.c_[t, S, L], "btjd_tdb,flux_small,flux_large")
np.savetxt(out, cols[k], fmt=["%.5f"] + ["%.1f"] * (cols.shape[1] - 1), delimiter=",", header=head, comments="")
print(len(t), "images,", int(k.sum()), "kept, median flux %.0f %.0f" % (np.median(S), np.median(L)), "place %.2f %.2f" % (x0, y0), "mask pixels", int(m.sum()))
