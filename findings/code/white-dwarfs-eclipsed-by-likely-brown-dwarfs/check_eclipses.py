#!/usr/bin/env python3
"""Three white dwarfs eclipsed by likely brown dwarfs: checks from the measured light (numpy, scipy, pandas).

1. Lists every single exposure that falls inside an eclipse of the published clock.
2. Fits a white dwarf disk covered by a dark disk for a range of companion radii.
3. Lists which companion types the white dwarf's colours allow.
The TESS points are folded, 1-minute bins; the full analysis fits the unfolded 200 s light curves.
"""
import json
import os
import numpy as np
import pandas as pd
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
RJ = 0.10045  # mean radius of Jupiter in solar radii
SYS = json.load(open(os.path.join(HERE, "systems.json")))
OBS = pd.read_csv(os.path.join(HERE, "measurements.csv"))
TESS = pd.read_csv(os.path.join(HERE, "tess_folded.csv"))
LIGHT = pd.read_csv(os.path.join(HERE, "companion_light.csv"))
# white dwarf mass and radius with errors, from its colours, distance and the Montreal cooling models
PRIOR = {"6749397344519292672": ((0.55, 0.06), (0.0140, 0.0009)),
         "6708812072537951232": ((0.56, 0.05), (0.0154, 0.0010)),
         "5621623354466444800": ((0.41, 0.04), (0.0195, 0.0008))}


def visible(z, p):
    """Visible fraction of a unit disk behind a dark disk of radius p at distance z."""
    z = np.asarray(z, float)
    f = np.ones_like(z)
    f[z <= abs(p - 1)] = 0.0 if p >= 1 else 1 - p * p
    m = (z > abs(p - 1)) & (z < 1 + p)
    y = z[m]
    a = np.arccos(np.clip((y * y + 1 - p * p) / (2 * y), -1, 1))
    b = np.arccos(np.clip((y * y + p * p - 1) / (2 * y * p), -1, 1))
    area = a + p * p * b - 0.5 * np.sqrt(np.clip((1 + p - y) * (y + 1 - p) * (y - 1 + p) * (y + 1 + p), 0, None))
    f[m] = 1 - area / np.pi
    return f


def model(minutes, exptime, period, r1, r2, sep, cosi):
    """Mean flux during each exposure (minutes from mid-eclipse, exposure in seconds)."""
    out = np.zeros(len(minutes))
    steps = 15
    for k in range(steps):
        ph = 2 * np.pi * (minutes / 1440 + exptime / 86400 * ((k + 0.5) / steps - 0.5)) / period
        z = sep * np.sqrt(np.sin(ph) ** 2 + (cosi * np.cos(ph)) ** 2) / r1
        f = visible(z, r2 / r1)
        f[np.cos(ph) < 0] = 1
        out += f / steps
    return out


for sid, s in SYS.items():
    P, T0 = s["period_d"], s["t0_bmjd_utc"]
    o = OBS[OBS.gaia_dr4.astype(str) == sid].copy()
    o["minutes"] = (((o.mjd_bary - T0) / P + 0.5) % 1 - 0.5) * P * 1440
    near = o[abs(o.minutes) < 10]
    print(f"\n=== Gaia DR4 {sid}   period {P * 24:.5f} h ===")
    print("Exposures within 2.2 minutes of mid-eclipse (flux 1 = normal):")
    print(near[abs(near.minutes) < 2.2].sort_values("minutes")[["source", "band", "mjd_bary", "exptime_s", "minutes", "flux", "err"]].round(3).to_string(index=False))

    # the red neighbour of the Vela star spoils its i and z frames, and companions may shine there
    n = near[~near.band.isin(["i", "z", "y", "Y"]) | (sid == "6749397344519292672")]
    t = TESS[TESS.gaia_dr4.astype(str) == sid]
    (m0, em), (r0, er) = PRIOR[sid]

    def chi2(q, r2):
        r1, m1, cosi, shift, scale = q
        if not (0.005 < r1 < 0.04 and 0.2 < m1 < 1.1 and 0 <= abs(cosi) < 0.4 and 0.8 < scale < 1.2):
            return 1e9
        sep = ((m1 + 0.05) * (P / 365.25) ** 2) ** (1 / 3) * 215.032
        ferr = np.hypot(n.err.values, 0.03)
        a = np.minimum(((n.flux.values - model(n.minutes.values - shift, n.exptime_s.values, P, r1, r2, sep, abs(cosi))) / ferr) ** 2, 25).sum()
        b = (((t.flux.values - scale * model(t.minutes.values - shift, np.full(len(t), 210.0), P, r1, r2, sep, abs(cosi)) - (1 - scale)) / t.err.values) ** 2).sum()
        return a + b + ((r1 - r0) / er) ** 2 + ((m1 - m0) / em) ** 2

    rows = []
    for rj in (0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.4, 1.6, 1.8):
        r2 = rj * RJ
        best = min((minimize(chi2, [r0, m0, c, 0.0, 1.0], args=(r2,), method="Nelder-Mead", options=dict(maxiter=900, initial_simplex=np.array([[r0, m0, c, 0, 1.0]] * 6) + np.vstack([np.zeros(5), np.diag([0.001, 0.03, 0.02, 0.1, 0.03])]))) for c in (0.005, 0.06, 0.12)), key=lambda v: v.fun)
        rows.append((rj, best.fun, np.degrees(np.arccos(abs(best.x[2])))))
    r = pd.DataFrame(rows, columns=["companion_radius_RJup", "chi2", "inclination_deg"])
    r["worse_by"] = r.chi2 - r.chi2.min()
    print(f"Companion radius against the light curve ({len(n)} single exposures + {len(t)} TESS bins):")
    print(r.round(1).to_string(index=False))
    c = LIGHT[LIGHT.gaia_dr4.astype(str) == sid]
    if len(c):
        base = c.chi2.min()
        print("Companion light, chi2 above the best type:", ", ".join(f"{a} {b - base:.1f}" for a, b in zip(c.companion_type, c.chi2) if a in ("none", "M6", "M8", "M9", "L0", "L2", "L4", "L6", "T0", "T8")))
