#!/usr/bin/env python3
"""Checks the eclipse clocks of 13 white dwarfs with the tables next to this file (numpy and pandas only).

1. Gaia's 5-second light: how long each star takes to fade, against a steady-light model.
2. Depth of the folded TESS light at the predicted eclipse time.
3. All Gaia visits: low ones must fall inside the predicted eclipse, normal ones outside its middle.
4. Dated DECam exposures (never used to find the periods): brightness at the predicted eclipse times.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ID = {"gaia_dr4": str}
systems = json.loads((HERE / "systems.json").read_text())
fades = pd.read_csv(HERE / "gaia_5s_fades.csv", dtype=ID)
visits = pd.read_csv(HERE / "gaia_visits.csv", dtype=ID)
tess = pd.read_csv(HERE / "tess_folded.csv", dtype=ID)
decam = pd.read_csv(HERE / "decam.csv", dtype=ID)


def covered(t, t0, h, lo):
    """Light while a straight edge crosses a uniform disc; |h| = half the crossing time, h < 0 for a return."""
    y = np.clip((t0 - t) / abs(h), -1, 1) * np.sign(h)
    return lo + (1 - lo) * (0.5 + (y * np.sqrt(1 - y * y) + np.arcsin(y)) / np.pi)


def fade(q):
    t = (q.bmjd_utc.values - q.bmjd_utc.mean()) * 86400
    e = np.hypot(q.err.values, 0.012)
    r = q.flux.values
    flat = (((r - np.average(r, weights=e**-2)) / e) ** 2).sum()
    best = min((((r - covered(t, a, s * h, lo)) / e) ** 2).sum() for a in np.arange(-60, 61, 3)
               for h in (7, 10, 14, 18, 22, 27, 33, 40, 50, 70) for s in (1, -1) for lo in np.arange(0, 0.65, 0.08))
    return flat, best


for s in systems:
    g, p, t0, half = s["gaia_dr4"], s["period_h"] / 24, s["t0_bmjd_utc"], s["half_duration_s"]
    h = s["half_crossing_s"]
    seconds = lambda t: ((np.asarray(t) - t0) / p + 0.5) % 1 * p * 86400 - p * 43200
    print(f"\nGaia DR4 {g}  period {s['period_h'] * 60:.4f} min  G {s['G']}")
    f = fades[fades.gaia_dr4 == g]
    f = f.sort_values("bmjd_utc")
    for _, q in f.groupby((f.bmjd_utc.diff() > 0.01).cumsum()):
        a, b = fade(q)
        print(f"  Gaia visit {q.bmjd_utc.mean():.3f}: light {q.flux.iloc[0]:.2f} to {q.flux.iloc[-1]:.2f} in "
              f"{(q.bmjd_utc.max() - q.bmjd_utc.min()) * 86400:.0f} s; chi2 steady {a:.0f}, fading {b:.0f}")
    q = tess[tess.gaia_dr4 == g]
    x, w = q.seconds_from_mid_eclipse.values, q.err.values**-2
    inside, outside = abs(x) < max(half, 85), abs(x) > half + h + 150
    d = np.average(q.depth_units[outside], weights=w[outside]) - np.average(q.depth_units[inside], weights=w[inside])
    print(f"  TESS: drop at the predicted time is {d * np.sqrt(w[inside].sum()):.1f} sigma")
    v = visits[visits.gaia_dr4 == g]
    d = abs(seconds(v.bmjd_utc))
    low = v.flux < 0.7
    print(f"  Gaia visits: {low.sum()} low, {(low & (d < half + h + 25)).sum()} of them in the predicted eclipse; "
          f"{((v.flux > 0.85) & (d < half - h - 25)).sum()} of {(v.flux > 0.85).sum()} normal ones in its middle")
    q = decam[decam.gaia_dr4 == g]
    if len(q):
        drop = q.mag - q.groupby("filter").mag.transform("median")
        x = seconds(q.start_bmjd_utc)
        for a, b, c, m in zip(q.exposure, q["filter"], x, drop):
            if -half - 60 < c < half - 30:
                print(f"  DECam {a} ({b}): shutter opened {c:+.0f} s from mid-eclipse, {m:+.2f} mag from normal")
