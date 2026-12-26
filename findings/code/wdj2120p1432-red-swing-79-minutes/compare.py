"""Makes comparison_ztf.csv: the same fit for the 32 comparison stars as for WDJ212045.12+143207.11.
Needs numpy, pandas, astropy and one ZTF light curve per star from IRSA (cone of 0.0006 deg, CSV), saved as <folder>/<gaia_dr3_id>.csv.
Usage:  python3 compare.py <folder> <file of WDJ212045>      prints the table (about two minutes)"""
import sys, csv, warnings
from pathlib import Path
import numpy as np, pandas as pd
from astropy.timeseries import LombScargle
warnings.filterwarnings("ignore")
P0, T0 = 78.72595568567 / 1440, 58500.0


def ztf(p):
    d = pd.read_csv(p); d = d[(d.catflags == 0) & (d.magerr < .35)]; o = {}
    for b in ("zg", "zr"):
        q = d[d.filtercode == b]; q = q[q.groupby("oid").mag.transform("size") > 10]
        if len(q) < 5: continue
        y = (q.mag - q.groupby("oid").mag.transform("median")).values; s = 1.4826 * np.median(abs(y - np.median(y))); k = abs(y - np.median(y)) < 4.5 * s
        o[b[1]] = ((q.hjd.values - 2400000.5)[k], y[k], q.magerr.values[k])
    return o


def fit(D, P, ph=0.0):
    t, y, e = D; x = 2 * np.pi * ((t - T0) / P - ph); A = np.column_stack([np.ones_like(x), np.cos(x), np.sin(x)]); w = 1 / e
    c = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)[0]; r = (y - A @ c) * w; return c, np.linalg.inv((A * w[:, None] ** 2).T @ A) * max(1, r @ r / (len(t) - 3))


def red_green(o, P):
    c, C = fit(o["r"], P); h = np.hypot(c[1], c[2]); s = np.sqrt((c[1] ** 2 * C[1, 1] + c[2] ** 2 * C[2, 2] + 2 * c[1] * c[2] * C[1, 2]) / h ** 2); ph = np.arctan2(c[2], c[1]) / 2 / np.pi
    g, G = fit(o["g"], P, ph); q = 2 * h, 2 * s, 2 * g[1], 2 * G[1, 1] ** .5; return (*q, (q[0] - q[2]) / np.hypot(q[1], q[3]))


def best(D):               # strongest period in red, 1 to 60 waves per day, daily echoes included
    t, y, e = D; T = np.ptp(t); f = np.arange(1, 60, .15 / T); f0 = f[np.argmax(LombScargle(t, y, e).power(f, method="fast"))]
    F = np.linspace(f0 - .2 / T, f0 + .2 / T, 81); return 1 / F[np.argmax(LombScargle(t, y, e).power(F, method="slow"))]


if len(sys.argv) < 3: sys.exit(__doc__)
u = ztf(sys.argv[2]); print("WDJ212045", *("%.3f" % v for v in red_green(u, P0)), "own best period %.4f min" % (best(u["r"]) * 1440))
for s in csv.DictReader(open(Path(__file__).resolve().parent / "comparison_ztf.csv")):
    o = ztf(Path(sys.argv[1]) / (s["gaia_dr3_id"] + ".csv"))
    if min(len(o.get(b, [[]])[0]) for b in "gr") < 100: print(s["gaia_dr3_id"], "too few points"); continue
    p = best(o["r"]); print(s["gaia_dr3_id"], *("%.3f" % v for v in red_green(o, P0)), "| %.3f" % (p * 1440), *("%.3f" % v for v in red_green(o, p)))
