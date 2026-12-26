#!/usr/bin/env python3
"""Numbers of the second round, from the small tables here (numpy only).

usage: python3 reproduce_second_round.py      writes results_second_round.json
"""
import csv, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); P = lambda f: os.path.join(HERE, f); OUT = {}


def show(key, value):
    OUT[key] = value; print(f'{key}: {value}')


print('--- 1. mass with everything free (equal mix of two atmosphere models)')
S = list(csv.DictReader(open(P('samples/everything_free.csv'))))
for run in ('main', 'at_2.5_kpc'):
    m, r, d = np.array([[float(s[k]) for k in ('mass_suns', 'radius_km', 'distance_kpc')] for s in S if s['run'] == run]).T
    for name, v in (('mass, Suns', m), ('radius, km', r), ('distance, kpc', d)): show(f'{run}: {name} (2.5, 16, 50, 84, 97.5%)', np.percentile(v, [2.5, 16, 50, 84, 97.5]).round(2).tolist())
    show(f'{run}: chance below 1.0 and below 1.17 Suns', [round(float((m < 1).mean()), 2), round(float((m < 1.17).mean()), 2)])

print('--- 2. how much better 1.4 Suns fits than 0.77 (does not depend on the edges of the priors)')
T = list(csv.DictReader(open(P('tables/mass_profile.csv'))))
for run in ('main', 'at_2.5_kpc'):
    for a in ('carbatm', 'nsx'):
        q = {float(t['mass_suns']): float(t['rise_in_minus_2_ln_P']) for t in T if t['run'] == run and t['atmosphere'] == a}
        show(f'{run}, {a}: likelihood of 1.4 over 0.77 Suns', round(float(np.exp((q[0.77] - q[1.4]) / 2)), 1))

print('--- 3. stars that vanish behind the dust cloud (Gaia DR4, parallax over error above 6)')
x, y, d, reg = np.loadtxt(P('pictures/data/stars.csv'), delimiter=',', skiprows=1).T
for name, r, area in (('north-west', (14, 19, 20), 129.25), ('east', (3, 4, 12, 16, 17, 18), 199.75)):
    for lo, hi in ((1.5, 1.8), (2.1, 3.0)):
        n = int((np.isin(reg, r) & (d > lo) & (d < hi)).sum()); show(f'{name}, {lo} to {hi} kpc: stars, per square arcmin', [n, round(n / area, 3)])

print('--- 4. the calibration lamp on the pn camera (observation 0102641701)')
E, n, p, q = np.loadtxt(P('pictures/data/lamp.csv'), delimiter=',', skiprows=1).T; k = (E > 1.27) & (E < 1.40)
show('photons at 1.27 to 1.40 keV: seen, public response file, with tail', [int(n[k].sum()), int(p[k].sum()), int(q[k].sum())])
stat = lambda m: round(float(2 * (m - n + n * np.log(n / m)).sum())); show(f'misfit over {len(E)} bins: public file, with tail', [stat(p), stat(q)])
json.dump(OUT, open(P('results_second_round.json'), 'w'), indent=1)
