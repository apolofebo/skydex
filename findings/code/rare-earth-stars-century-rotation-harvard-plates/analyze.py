"""Rotation of rare-earth rich stars and the brightness of HD 101065 on Harvard plates. Needs Python 3 and numpy; no network. Usage: python analyze.py"""
import csv
from pathlib import Path
import numpy as np
H = Path(__file__).parent; read = lambda f: list(csv.DictReader(open(H / f, encoding='utf-8')))
S = {r['star']: r for r in read('stars.csv')}; P = {}; year = lambda jd: 2000 + (jd - 2451545) / 365.25; mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))
for r in read('plates_a.csv') + read('plates_b.csv'): P.setdefault(r['star'], []).append((float(r['jd']), float(r['dmag'])))
P = {k: np.array(v).T for k, v in P.items()}
def fit(t, y, f): w = 2 * np.pi * f * (t - 2430000); X = np.c_[np.cos(w), np.sin(w), np.ones(len(t))]; q = np.linalg.solve(X.T @ X, X.T @ y); r = ((y - X @ q) ** 2).sum(); return q[0] + 1j * q[1], np.sqrt(2 * r) / len(t), ((y ** 2).sum() - r) / (r / (len(t) - 3)) / 2
def scan(t, y, F): H = np.array([fit(t, y, f)[2] for f in F]); i = int(H.argmax()); return F[i], H[i], 1 - (1 - np.exp(-H[i])) ** max(len(F) / 2.5, 1)
def blind(t, y):                                              # all periods from 0.5 to 200 days; days, months and their combinations are masked
    df = .2 / np.ptp(t); f = np.arange(1 / 200, 2, df); n = 1 << int(np.ceil(np.log2(8 / df))); i = np.floor((t - t[0]) * n * df).astype(int); a = np.zeros(n); np.add.at(a, i, y); k = np.arange(len(f)) + int(round(f[0] / df)); A = np.fft.rfft(a)[k]; F = k * df; z = np.abs(A) ** 2 / (y ** 2).sum()
    z[np.min([np.abs(F - x) for x in (1, 1 / 29.53, 1.00274, 1 - 1 / 29.53, 1 + 1 / 29.53)], 0) < .004] = 0; j = int(z.argmax()); return 1 / F[j], z[j], 1 - (1 - np.exp(-z[j])) ** (len(f) / 2)
hits = []
print('Blind search, false-alarm probability below 0.01:')
for k, (t, y) in P.items():
    p, z, q = blind(t, y)
    if q < .01: hits.append((k, p)); print('  ', S[k]['name'], f'{p:.4f} d, {q:.1e}')
print('   neighbour stars:', [(r['star'], r['best_period_d']) for r in read('neighbour_stars.csv') if float(r['false_alarm_probability']) < .01], 'of', len(read('neighbour_stars.csv')))
print('Search within 1.5 % of a published period, below 0.01:')
for k, r in S.items():
    if r['published_period_d']:
        p = float(r['published_period_d']); t, y = P[k]; f, z, q = scan(t, y, np.arange(.985 / p, 1.015 / p, .2 / np.ptp(t)))
        if q < .01: print('  ', r['name'], f'published {p} d, plates {1 / f:.4f} d, {q:.1e}'); hits += [] if k in [h[0] for h in hits] else [(k, 1 / f)]
T = {}
for r in read('tess.csv'): T.setdefault(r['star'], {}).setdefault(r['sector'], []).append((float(r['btjd']), float(r['mmag'])))
for k, p in hits:
    t, y = P[k]; F = np.arange(1 / p - 1.5 / np.ptp(t), 1 / p + 1.5 / np.ptp(t), .01 / np.ptp(t)); G = np.array([fit(t, y, f)[2] for f in F]); f = F[G.argmax()]; b = F[G > G.max() - .5]; g = np.angle(fit(t, y, f)[0]); e = np.quantile(t, [0, 1 / 3, 2 / 3, 1]); s = []
    for u, v in zip(e, e[1:]): m = (t >= u) & (t <= v); z, d, _ = fit(t[m], y[m], f); s.append(f'{year(u):.0f}-{year(v):.0f} {np.degrees(np.angle(z * np.exp(-1j * g))):+.0f}+-{np.degrees(d / abs(z)):.0f}')
    print(S[k]['name'], len(t), 'plates,', f'period {1 / f:.5f} +- {np.ptp(b) / 2 / f / f:.5f} d, half amplitude {abs(fit(t, y, f)[0]):.3f} mag, phase by era (deg):', ', '.join(s))
    if k in T:
        O = [np.array(v).T for v in T[k].values()]
        def share(x):
            a = b = 0; A = []
            for u, v in O: w = 2 * np.pi * x * (u - u.mean()); X = np.c_[np.cos(w), np.sin(w), np.cos(2 * w), np.sin(2 * w), np.ones(len(u)), u - u.mean()]; c = np.linalg.lstsq(X, v, rcond=None)[0]; a += ((v - X @ c) ** 2).sum(); b += ((v - v.mean()) ** 2).sum(); A.append(np.hypot(c[0], c[1]))
            return 1 - a / b, A
        F = np.arange(1 / 14, 1.25, .0005); q = np.array([share(x)[0] for x in F]); print('   TESS sectors', list(T[k]), f'best period {1 / F[q.argmax()]:.2f} d; the plate period explains {100 * share(f)[0]:.0f} % of the variation, twice the plate period', f'{100 * share(f / 2)[0]:.0f} %; half amplitude {np.mean(share(F[q.argmax()])[1]):.1f} mmag; plates at twice the period: {abs(fit(t, y, f / 2)[0]):.3f} mag')
D = read('hd101065.csv'); t = np.array([float(r['year']) for r in D]); y = np.array([float(r['dmag']) for r in D]); s = np.array([r['series'] for r in D]); Z = np.array([(s == q) * 1. for q in np.unique(s)]).T; N = np.array([[float(v) for k, v in r.items() if k != 'star'] for r in read('hd101065_neighbours.csv')]); out = []
for i, p in enumerate(range(0, 180, 15)):
    X = np.c_[np.cos(2 * np.pi * (t - 1940) / 188 - np.radians(p)), Z]; g = np.ones(len(t), bool)
    for _ in range(4): c = np.linalg.lstsq(X[g], y[g], rcond=None)[0]; r = y - X @ c; g = np.abs(r) < 4 * mad(r[g])
    out.append(abs(c[0]) + 1.96 * max(N[:, i].std(), mad(N[:, i])))
print(f'HD 101065: {len(t)} plates, {t.min():.0f}-{t.max():.0f}; limit on the half amplitude of a 188-year cycle for phases 0, 15 ... 165 deg:', np.round(out, 2).tolist())
