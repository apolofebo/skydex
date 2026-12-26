#!/usr/bin/env python3
"""What is left in the TESS light once the superhumps are taken away? Needs numpy, about a minute.
Reads j114358_tess_humps.csv and j114358_hump_times.csv. The humps (four harmonics on their own changing clock) are fitted in sliding
windows of 1.5 days and subtracted; then the strongest leftover sine waves are listed, with half swings in percent of the light."""
import csv
from pathlib import Path

import numpy as np

H = Path(__file__).resolve().parent
read = lambda n: list(csv.DictReader(open(H / n, encoding='utf-8')))
P0 = 0.0643


def basis(p, n):
    return np.array([np.ones(len(p))] + [g(2 * np.pi * k * p) for k in range(1, n + 1) for g in (np.cos, np.sin)]).T


def solve(A, w, y):
    return np.linalg.solve(A.T @ (A * w[:, None]), A.T @ (w * y))


for year in ('2023', '2026'):
    r = [x for x in read('j114358_tess_humps.csv') if x['outburst'] == year]
    t = np.array([float(x['bjd_minus_2457000']) for x in r])
    L = np.array([float(x['level_e_per_s']) for x in r])
    y = np.array([float(x['flux_e_per_s']) for x in r]) / L - 1
    w = L ** 2 / (L ** 2).sum()
    o = [x for x in read('j114358_hump_times.csv') if x['outburst'] == year]
    late = np.interp(t, [float(x['bjd_minus_2457000']) for x in o], [float(x['late_by_cycles']) for x in o])
    phase = (t - t[0]) / P0 - late
    res = np.empty(len(t))
    centres = np.arange(t[0], t[-1] + .5, .5)
    own = np.abs(t[:, None] - centres[None]).argmin(1)
    for j, c in enumerate(centres):
        k, q = np.abs(t - c) < .75, own == j
        if q.any():
            res[q] = y[q] - basis(phase[q], 4) @ solve(basis(phase[k], 4), w[k], y[k])
    f = np.arange(20, 72, .01)
    amp = np.empty(len(f))
    for i, x in enumerate(f):
        c = solve(basis(t * x, 1), w, res)
        amp[i] = 100 * np.hypot(c[1], c[2])
    print(year, 'typical leftover %.2f%%' % np.median(amp), end='; strongest:')
    a = amp.copy()
    for _ in range(3):
        i = a.argmax()
        print(' %.2f per day (%.2f%%)' % (f[i], a[i]), end='')
        a[np.abs(f - f[i]) < .12] = 0
    print()
