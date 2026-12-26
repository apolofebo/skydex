#!/usr/bin/env python3
"""Refit of the 168 eclipse times of HD 245040 with the outer orbit of Gaia DR4 held fixed. The fit has four free numbers:
reference time, eclipse period, offset of the secondary eclipses, and A = M(giant) / M(eclipsing pair)."""
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
P, K, e, w, T = 857.4602437859792, 20.393444262272197, 0.290324220389626, np.radians(322.63133360944994), 936.875 - 307.6638883573395   # Gaia DR4


def giant(t):
    """Distance of the giant along the line of sight, from the barycentre, in light-days; t in BJD - 2457000."""
    M = 2 * np.pi * (np.asarray(t) - T) / P
    E = M.copy()
    for _ in range(60):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    return K / 299792.458 * P * (1 - e**2)**1.5 / (2 * np.pi) / (1 + e * np.cos(nu)) * np.sin(nu + w)


rows = list(csv.DictReader(open(HERE / 'eclipse_times.csv')))
t, s = (np.array([float(x[k]) for x in rows]) for k in ('t_btjd', 'err_d'))
sec, sector = np.array([x['kind'] == 'sec' for x in rows]), np.array([x['sector'] for x in rows])
n = np.array([int(x['cycle']) for x in rows]) + 0.5 * sec


def fit(m, s, *cols):
    X = np.column_stack([np.ones(m.sum()), n[m], sec[m], *(c[m] for c in cols)]) / s[m, None]
    p, *_ = np.linalg.lstsq(X, t[m] / s[m], rcond=None)
    return p, float(np.sum((t[m] / s[m] - X @ p)**2)), np.sqrt(np.linalg.inv(X.T @ X)[-1, -1])


for k in np.unique(sector):          # errors inflated by the scatter within each sector alone: no orbit is assumed
    m = sector == k
    s[m] *= max(1, np.sqrt(fit(m, s)[1] / (m.sum() - 3)))
every = np.ones(len(t), bool)
(_, lin, _), (_, quad, _), (p, orb, sA) = fit(every, s), fit(every, s, (n / 1000)**2), fit(every, s, -giant(t))
print(f'constant period: chi2 = {lin:.0f}; steady period change: {quad:.0f}; Gaia orbit: {orb:.0f} (168 times)')
print(f'A = {p[3]:.3f} +- {sA:.3f}; eclipse period {p[1]:.8f} d')
assert abs(p[3] - 0.845) < 0.005 and orb < 170 < lin

oc, half = (t - p[0] - p[1] * n - p[2] * sec) * 1440, np.floor((t - 1468) / 13)      # one mean per half-sector
mean = lambda m: [round(float(np.average(v[m], weights=s[m]**-2)), 2) for v in (t, oc)] + [round(float(1440 / np.sqrt(np.sum(s[m]**-2))), 2)]  # noqa: E731
g = np.arange(1400, 4851, 25.)
json.dump({'measured': [mean(half == k) for k in np.unique(half)],
           'gaia_orbit': [[float(i), round(float(j), 2)] for i, j in zip(g, -p[3] * giant(g) * 1440)]}, open(HERE / 'plot_points.json', 'w'))
