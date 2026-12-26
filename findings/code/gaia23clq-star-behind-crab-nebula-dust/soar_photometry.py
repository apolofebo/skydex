"""Brightness of the star in SOAR images against the stars around it.
python3 soar_photometry.py FOLDER   FOLDER holds the raw SOI images in V (through the four polarisers) of 5 December 2010, 8 January
and 28 December 2011 and 5 January 2013, names psi_*.fits.fz, from the NOIRLab Astro Data Archive. Needs numpy, scipy, astropy."""
import csv, glob, os, sys
import numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter, maximum_filter, median_filter

HERE = os.path.dirname(os.path.abspath(__file__)); LEFT = (0, 515, 575, 1090)
near = list(csv.DictReader(open(os.path.join(HERE, "gaia_dr4_stars_near_crab.csv"))))
sky = np.array([((float(r["ra"]) - 83.6331) * np.cos(np.radians(22.0145)) * 3600, (float(r["dec"]) - 22.0145) * 3600) for r in near])
target = sky[[r["source_id"] for r in near].index("3403818138212572032")]
with1 = lambda q: np.c_[q, np.ones(len(q))]


def image(path):
    f = fits.open(path); m = np.full((2048, 1602), np.nan); pair = lambda s: [int(v) for v in s.strip("[]").split(",")[0].split(":")]
    for k in range(1, 5):
        d, h = f[k].data.astype(float), f[k].header; (a, _), (p, q) = pair(h["DATASEC"]), pair(h["BIASSEC"])
        m[:, LEFT[k - 1]:LEFT[k - 1] + 512] = (d - median_filter(np.median(d[:, p + 2:q], axis=1), 31)[:, None])[:, a - 1:a + 511]
    return f[0].header, m


def peaks(m, limit):
    s = gaussian_filter(np.nan_to_num(m, nan=np.nanmedian(m)), 2.); b = np.kron(median_filter(s[::4, ::4], 21), np.ones((4, 4)))
    b = np.pad(b, ((0, max(0, s.shape[0] - b.shape[0])), (0, max(0, s.shape[1] - b.shape[1]))), "edge")[:s.shape[0], :s.shape[1]]
    r = s - b; y, x = np.where((r == maximum_filter(r, 15)) & (r > limit * 1.48 * np.median(abs(r)))); return np.c_[x, y][np.argsort(-r[y, x])[:80]]


def place(m):
    p, g = peaks(m, 8), sky / .1541 * [-1, 1]; d = (p[:, None] - g[None]).reshape(-1, 2); n, ex, ey = np.histogram2d(d[:, 0], d[:, 1], bins=[np.arange(-200, 1900, 8), np.arange(-200, 2300, 8)])
    i = np.unravel_index(n.argmax(), n.shape); A = np.array([[-1 / .1541, 0, ex[i[0]] + 4], [0, 1 / .1541, ey[i[1]] + 4]])
    for k in range(4):
        q = np.hypot(*(p[:, None] - (with1(sky) @ A.T)[None]).transpose(2, 0, 1)); j, ok = q.argmin(0), q.min(0) < (10 if k < 2 else 4); A = np.linalg.lstsq(with1(sky[ok]), p[j[ok]].astype(float), rcond=None)[0].T
    return A


def light(m, x, y, radius=9, n=26):
    i, j = int(round(x)), int(round(y)); c = m[max(0, j - n):j + n + 1, max(0, i - n):i + n + 1]
    if c.shape != (2 * n + 1,) * 2 or np.isnan(c).any(): return np.nan
    Y, X = np.mgrid[-n:n + 1, -n:n + 1]; u, v, b = x - i, y - j, np.median(c)
    for _ in range(8): w = np.clip(c - b, 0, None) * np.exp(-((X - u) ** 2 + (Y - v) ** 2) / 32); u, v = (w * X).sum() / w.sum(), (w * Y).sum() / w.sum()
    r = np.hypot(X - u, Y - v); f = ((c - np.median(c[(r > 14) & (r < 22)])) * np.clip(radius - r + .5, 0, 1)).sum()
    return -2.5 * np.log10(f) if f > 0 and np.hypot(u + i - x, v + j - y) < 4 else np.nan


if __name__ == "__main__":
    files = sorted(glob.glob(os.path.join(sys.argv[1], "psi_*"))); I = {}
    for f in files: h, m = image(f); I[f] = m, place(m)
    good = [f for f in files if "130105_04" in f or "130105_0356" in f or "130105_0359" in f]; lists = []
    for f in [f for f in good if any(k in f for k in ("040907", "041129", "041350"))]: m, A = I[f]; lists.append(np.linalg.solve(A[:, :2], (peaks(m, 5) - A[:, 2]).T).T)
    stars = np.array([s for s in lists[0] if all(np.hypot(*(b - s).T).min() < 1 for b in lists[1:])]); t = int(np.hypot(*(stars - target).T).argmin())
    M = {f: np.array([light(m, *p) for p in with1(stars) @ A.T]) for f, (m, A) in I.items() if 780 < (A @ [*target, 1])[0] < 1010}; good = [f for f in good if f in M]
    ref = np.nanmedian([M[f] - np.nanmedian(M[f]) for f in good], axis=0); use = (ref < ref[t] + 1.8) & (ref > ref[t] - 3); use[t] = False
    for f, v in M.items():
        z = v - ref; c = z[use & np.isfinite(z)]; s = 1.48 * np.median(abs(c - np.median(c))); c = c[abs(c - np.median(c)) < max(4 * s, .05)]; print(os.path.basename(f)[4:17], len(c), "%.3f" % (z[t] - np.median(c)))
