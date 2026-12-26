"""Second count of the Giant Ring, written separately from ../giant_ring.py: full catalogue files, own distances, the ring as a
polygon in the plane, and one overall normalisation. Only the orientation of the plane and the ring's shape are shared.
usage: ARC_DATA=... python ring.py"""

import os, sys
import numpy as np, fitsio
from matplotlib.path import Path

DATA = os.environ.get("ARC_DATA", "data") + "/desi/"
Z1, Z2 = 0.7178, 0.8663
FLAT = np.array([[0.619691, -0.782203, 0.064355], [0.538425, 0.483352, 0.690268]]), np.zeros(2)
TILTED = np.array([[0.630723, -0.772284, 0.075941], [0.580804, 0.534702, 0.613808]]), np.array([4.987, 268.277])
RINGS = {
    "predicted ring": (FLAT, 5.12, 52.15, 587.6, 442.0, 0.2782),
    "ring seen by eye": (TILTED, 120.0, 36.7, 530.0, 438.0, 0.304),
    "best-fitting ring": (TILTED, 40.0, 35.0, 570.0, 480.0, 0.0),
}


def distance(z, n=64):  # Gauss-Legendre integral, flat universe, H0 = 70, matter 0.27
    x, w = np.polynomial.legendre.leggauss(n)
    t = z[:, None] * (x + 1) / 2
    return 299792.458 / 70 * (w / np.sqrt(0.27 * (1 + t) ** 3 + 0.73)).sum(1) * z / 2


def ellipse(x, y, a, b, t, n=2000):
    s = np.linspace(0, 2 * np.pi, n)
    return Path(np.c_[x + a * np.cos(s) * np.cos(t) - b * np.sin(s) * np.sin(t), y + a * np.cos(s) * np.sin(t) + b * np.sin(s) * np.cos(t)])


def load(name):
    h, out = fitsio.FITS(DATA + name)[1], []
    for i in range(0, h.get_nrows(), 3000000):
        d = h[i : i + 3000000][["RA", "DEC", "Z", "WEIGHT"]]
        out.append(d[(d["Z"] > Z1) & (d["Z"] < Z2)])
    d = np.concatenate(out)
    a, b = np.deg2rad(d["RA"]), np.deg2rad(d["DEC"])
    D = distance(d["Z"].astype(float))
    return np.c_[np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)] * D[:, None], d["WEIGHT"].astype(float)


g, r = load("LRG_NGC_clustering.dat.fits"), load(f"LRG_NGC_{sys.argv[1] if len(sys.argv) > 1 else 4}_clustering.ran.fits")
scale = g[1].sum() / r[1].sum()
for name, ((M, o), x, y, a, b, t) in RINGS.items():
    big, small, n = ellipse(x, y, a + 20, b + 20, t), ellipse(x, y, a - 20, b - 20, t), []
    for X, w in (g, r):
        q, front = X @ M.T + o, X @ np.cross(*FLAT[0]) > 0
        k = front & big.contains_points(q) & ~small.contains_points(q)
        n += [k.sum(), w[k].sum()]
    print(f"{name:20s} {n[0]} galaxies, weighted {n[1]:.1f}, expected {n[3] * scale:.1f}, excess {n[1] / n[3] / scale - 1:+.3f}")
