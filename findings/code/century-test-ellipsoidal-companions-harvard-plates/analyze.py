"""Looks for the double wave of 51 candidates on Harvard plates and repeats the controls. Needs Python 3 and numpy; no network; about one minute. Usage: python analyze.py"""
import csv
from pathlib import Path
import numpy as np
H = Path(__file__).parent; read = lambda f: list(csv.DictReader(open(H / f, encoding='utf-8')))
S = {r['star']: r for r in read('stars.csv')}; P, M = {}, {}
for r in read('plates_a.csv') + read('plates_b.csv'): P.setdefault(r['star'], []).append((float(r['jd']) - 2430000, float(r['dmag'])))
for r in read('modern.csv'): M.setdefault((r['star'], r['source']), []).append((float(r['jd']) - 2430000, float(r['dmag'])))
P = {k: np.array(v).T for k, v in P.items()}; M = {k: np.array(v).T for k, v in M.items()}; year = lambda t: 2000 + (t + 2430000 - 2451545) / 365.25
def fit(t, y, f, c=0.):                                       # sine fit: amplitude and phase of minimum light, error, gain
    w = 2 * np.pi * (f * t - .5 * c * t * t); X = np.c_[np.cos(w), np.sin(w), np.ones(len(t))]; q = np.linalg.solve(X.T @ X, X.T @ y); r = ((y - X @ q) ** 2).sum(); return q[0] + 1j * q[1], np.sqrt(2 * r) / len(t), ((y ** 2).sum() - r) / (r / (len(t) - 3)) / 2
def search(t, y, period):                                     # frequencies within 0.04 % of twice the orbital frequency
    f, T = 2 / period, np.ptp(t); F = np.arange(f * (1 - 4e-4) - 1.5 / T, f * (1 + 4e-4) + 1.5 / T, .2 / T)
    if len(F) > 1500: F = np.arange(f - 150 / T, f + 150 / T, .2 / T)
    Z = [fit(t, y, x) for x in F]; i = int(np.argmax([z[2] for z in Z])); return abs(Z[i][0]), 2 / F[i], 1 - (1 - np.exp(-Z[i][2])) ** max(len(F) / 2.5, 1)
print('Star, Gaia id, plates, half amplitude (mag), best period (d), false-alarm probability'); found = []
for k, r in S.items():
    a, p, q = search(*P[k], float(r['period_d']))
    if q < 1e-3:
        found.append(k); t, y = P[k]; g = np.angle(fit(t, y, 2 / p)[0]); e = np.quantile(t, [0, 1 / 3, 2 / 3, 1]); s = []
        for u, v in zip(e, e[1:]): m = (t >= u) & (t <= v); z, d, _ = fit(t[m], y[m], 2 / p); s.append(f'{year(u):.0f}-{year(v):.0f} {np.degrees(np.angle(z * np.exp(-1j * g))):+.0f}+-{np.degrees(d / abs(z)):.0f}')
        print(k, r['gaia_id'], len(t), f'{a:.3f} {p:.6f} {q:.1e}', r['group'], '| phase by era (deg):', ', '.join(s))
print(len(found), 'of', len(S), 'stars found; plates', sum(len(v[0]) for v in P.values()))
C = [float(r['false_alarm_probability']) for r in read('comparison_stars.csv')]; print('Comparison stars below 0.001:', sum(c < 1e-3 for c in C), 'of', len(C))
rng = np.random.default_rng(1); Q = [float(r['period_d']) for r in S.values() if float(r['period_d']) > 1]; W = []
for k, r in S.items():
    for p in rng.choice(Q, 12, replace=False):
        if all(abs(p * f / float(r['period_d']) - 1) > .01 for f in (.5, 1, 2)): W.append(search(*P[k], p)[2])
print('Wrong periods below 0.001:', sum(w < 1e-3 for w in W), 'of', len(W))
k = next(k for k, r in S.items() if r['gaia_id'] == '5326021891021427840'); D = [P[k], M[k, 'Gaia']]; turn = np.exp(-1j * np.radians(np.arange(0, 360, 5)))
def joint(p, c):                                              # one common phase, separate amplitudes; c = dP/dt
    Z = np.array([(lambda q: q[0] / q[1])(fit(t, y, 2 / p, 2 * c / p ** 2)) for t, y in D]); return .5 * (np.maximum((Z[:, None] * turn).real, 0) ** 2).sum(0).max()
c0 = np.linspace(-4e-11, 4e-11, 41); p0 = .33833808 + np.linspace(-6e-7, 6e-7, 49); G = np.array([[joint(p, c) for p in p0] for c in c0]); g = G.max(1); ok = c0[g > g.max() - 2] * 365.25; p = p0[G[20].argmax()]
print(f'ASAS J091029-4855.5: period {p:.8f} d, 1899-2016; period change between {ok.min():.1e} and {ok.max():.1e} d per year (95 %)')
z, e, _ = fit(P[k][0] - (2457849.40384523 - 2430000), P[k][1], 2 / p); print(f'   minimum light on the plates minus conjunction of the velocity orbit: {np.degrees(np.angle(z)) / 2:+.0f} +- {np.degrees(e / abs(z)) / 2:.0f} deg of the orbit')
