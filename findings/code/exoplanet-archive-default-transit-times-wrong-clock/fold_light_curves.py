#!/usr/bin/env python3
"""Does the star dim at the listed transit time, and at the corrected one? Rebuilds light_curve_checks.csv from public light curves.
Usage: python3 fold_light_curves.py DATA_DIR ["XO-3 b" ...]
DATA_DIR/<planet name with _ for spaces>/ must hold the FITS files named in the light_curve column of light_curve_checks.csv, from MAST:
TESS 2-minute SPOC light curves, Kepler long-cadence light curves (DR25) or K2SFF light curves. Needs numpy, scipy, astropy."""
import csv, glob, os, sys
import numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter

HERE = os.path.dirname(os.path.abspath(__file__))


def read(path, kind):
    """Time (BJD_TDB) and flux of the good points."""
    with fits.open(path) as h:
        d = h[1].data
        if kind.startswith("K2"):
            t, y, ok = np.asarray(d["T"], float), np.asarray(d["FCOR"], float), np.asarray(d["MOVING"]) == 0
        else:
            t, y = np.asarray(d["TIME"], float), np.asarray(d["PDCSAP_FLUX"], float)
            ok = np.asarray(d["QUALITY" if kind.startswith("TESS") else "SAP_QUALITY"]) == 0
    ok = ok & np.isfinite(t) & np.isfinite(y) & (y > 0)
    return t[ok] + (2457000 if kind.startswith("TESS") else 2454833), y[ok]


def light_curve(files, kind, dur):
    """All files joined; slow trends removed with a running median four transits (at least half a day) long; parts per million."""
    T, Y = [], []
    for f in files:
        t, y = read(f, kind)
        if len(t) < 100:
            continue
        o = np.argsort(t); t, y = t[o], y[o] / np.median(y); dt = np.median(np.diff(t))
        if kind.startswith("TESS"):  # 10-minute bins
            _, i = np.unique(np.floor(t * 144).astype(int), return_inverse=True)
            c = np.bincount(i); t, y = np.bincount(i, t) / c, np.bincount(i, y) / c
            t, y, dt = t[c >= 3], y[c >= 3], 1 / 144
        width = int(max(4 * dur, .5) / dt) | 1
        part, z = np.cumsum(np.r_[0, np.diff(t) > .3]), np.full(len(y), np.nan)
        for s in np.unique(part):
            m = part == s
            if m.sum() >= width:
                z[m] = y[m] / median_filter(y[m], width, mode="nearest")
        noise = 1.4826 * np.nanmedian(np.abs(z - np.nanmedian(z)))
        ok = np.isfinite(z) & (z - 1 < 4 * noise)
        T.append(t[ok]); Y.append((z[ok] - 1) * 1e6)
    return np.concatenate(T), np.concatenate(Y)


def depth(t, y, T0, P, dur):
    """Mean dimming within 0.4 durations of the transit centre against the flux 0.7 to 2 durations away, averaged over the transits."""
    x = (t - T0 + P / 2) % P - P / 2
    inside, beside, n = np.abs(x) < .4 * dur, (np.abs(x) > .7 * dur) & (np.abs(x) < 2 * dur), np.round((t - T0) / P)
    v, w = [], []
    for k in np.unique(n[inside]):
        a, b = inside & (n == k), beside & (n == k)
        if a.sum() >= 1 and b.sum() >= 3:
            v.append(y[b].mean() - y[a].mean()); w.append(max(y[b].std() * np.sqrt(1 / a.sum() + 1 / b.sum()), 1) ** -2)
    v, w = np.array(v), np.array(w)
    m, s = np.sum(v * w) / w.sum(), w.sum() ** -.5
    if len(v) > 3:
        s = max(s, np.sqrt(np.sum(w * (v - m) ** 2) / w.sum() / (len(v) - 1)))
    return m, s, len(v)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for r in csv.DictReader(open(os.path.join(HERE, "light_curve_checks.csv"), encoding="utf-8")):
        files = sorted(glob.glob(os.path.join(sys.argv[1], r["planet"].replace(" ", "_"), "*.fits")))
        if not files or (len(sys.argv) > 2 and r["planet"] not in sys.argv[2:]):
            continue
        P, dur = float(r["period_used_d"]), float(r["duration_used_h"]) / 24
        t, y = light_curve(files, r["light_curve"], dur)
        a, b = depth(t, y, float(r["listed_T0"]), P, dur), depth(t, y, float(r["corrected_T0"]), P, dur)
        print(f"{r['planet']:18s} at the listed time {a[0]:7.0f} +- {a[1]:4.0f} ppm, at the corrected time {b[0]:7.0f} +- {b[1]:4.0f} ppm ({b[2]} transits)")
