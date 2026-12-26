"""Recounts the fadings and recomputes the rates from the attached tables. Needs Python 3 and numpy; no network. Usage: python analyze.py"""
import csv, math
from pathlib import Path
import numpy as np
H = Path(__file__).parent; read = lambda f: list(csv.DictReader(open(H / f, encoding='utf-8')))
year = lambda jd: 2000 + (jd - 2451545) / 365.25; mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))
S = {r['star'][3:]: r for r in read('stars.csv')}; B = {}
for r in read('brightness_60d_a.csv') + read('brightness_60d_b.csv'): B.setdefault(r['star'], []).append([float(r[k]) for k in ('jd', 'dmag', 'err', 'plates', 'nights')])
def events(b, sign=1, limit=.5):              # same rule for fadings (sign 1) and brightenings (sign -1)
    b = np.array(b); t, y = b[:, 0], sign * b[:, 1]; r = y - np.array([np.median(y[np.abs(t - u) < 2190]) for u in t]); s = max(mad(r), .05)
    on = (r > limit) & (r > 3.5 * s) & (r > 4 * b[:, 2]); out = []; i = 0
    while i < len(b):
        if on[i]:
            j = i
            while j + 1 < len(b) and on[j + 1] and t[j + 1] - t[j] < 250: j += 1
            p, n = b[i:j + 1, 3].sum(), b[i:j + 1, 4].sum()
            if n >= 3 and (p >= 6 or (j > i and p >= 4)): out.append((year(t[i]), r[i:j + 1].max(), int(p)))
            i = j
        i += 1
    return out
F = {k: events(b) for k, b in B.items()}; U = {k: events(b, -1) for k, b in B.items()}; span = np.array([float(S[k]['span_yr']) for k in B])
print(f'{len(B)} supergiants, {span.sum():.0f} star-years between first and last plate')
for name, E in (('Fadings', F), ('Brightenings', U)):
    print(name, sum(map(len, E.values())), 'of at least 0.5 mag;', sum(e[1] >= .7 for v in E.values() for e in v), 'of at least 0.7 mag')
    for k, v in E.items():
        for e in v: print(f"   {S[k]['name']}: {e[0]:.1f}, {e[1]:.2f} mag, {e[2]} plates")
C = read('comparison_stars.csv'); print(f"Comparison stars: {len(C)}, {sum(float(c['observed_yr']) for c in C):.0f} observed years (supergiants {sum(len(np.unique(np.floor(np.array(b)[:, 0] / 182.6))) / 2 for b in B.values()):.0f}), fadings", [(c['star'], c['fadings']) for c in C if c['fadings']], 'brightenings', [(c['star'], c['brightenings']) for c in C if c['brightenings']])
cdf = lambda k, m: sum(math.exp(-m + i * math.log(m) - math.lgamma(i + 1)) for i in range(k + 1))
def solve(f, z):
    a, b = 1e-9, 60.
    for _ in range(80): m = (a + b) / 2; a, b = (m, b) if f(m) > z else (a, m)
    return m
limits = lambda n: (solve(lambda m: cdf(n - 1, m), .975) if n else 0., solve(lambda m: cdf(n, m), .025))
Y = {q[6:]: sum(float(S[k][q]) * float(S[k]['span_yr']) for k in B) for q in next(iter(S.values())) if q.startswith('found_')}
for q, y in Y.items(): print(f'Artificial fading {q}: {100 * y / span.sum():.0f} % found, {y:.0f} effective star-years')
for text, n in (('all of at least 0.7 mag except the eclipse candidate', 5), ('also without V397 Cen', 3), ('confirmed with several cameras', 1)):
    a, b = limits(n); y = Y['1.0mag_300d']; r = [100 * n / v for v in Y.values()]
    print(f'{text}: {n}, {100 * n / y:.2f} ({100 * a / y:.2f} to {100 * b / y:.2f}) per 100 star-years, one per {y / n:.0f} years ({y / b:.0f} to {y / a:.0f}); other depths and lengths {min(r):.2f} to {max(r):.2f}')
