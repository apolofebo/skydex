"""Measures the fades from lightcurves.csv and stars.csv (standard library only, a second).
Writes fades.csv, same_fade.csv, pulses.csv, bands.csv and others.csv. verify.py imports the same functions and compares."""
import csv, math, os
from statistics import median

H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(H, f), encoding='utf-8')))
year = lambda mjd: 2000 + (mjd - 51544.5) / 365.25
STARS = rd('stars.csv')
LC = {}
for r in rd('lightcurves.csv'):
    LC.setdefault((r['star'], r['survey'], r['band']), []).append((float(r['mjd']), float(r['mag'])))
for v in LC.values():
    v.sort()

# star, second telescope, filter, bright date (MJD), faint date (MJD): the same fade as in Gaia
PAIRS = [('J0112', 'SkyMapper', 'i', 56993, 58359), ('J0112', 'NEOWISE', 'W1', None, 58241),
         ('J0553', 'SkyMapper', 'r', 57011, 58780), ('J0553', 'SkyMapper', 'i', 57011, 58780),
         ('J1741', 'SkyMapper', 'i', 58206, 58673), ('C2479', 'SkyMapper', 'r', 56881, 57855),
         ('C2479', 'SkyMapper', 'g', 56881, 57855), ('J0054', 'SkyMapper', 'i', 56937, 58684),
         ('J0054', 'NEOWISE', 'W1', None, 58611), ('J0823', 'SkyMapper', 'z', 57388, 57815),
         ('J0823', 'ZTF', 'r', 58881, 58218), ('J0823', 'NEOWISE', 'W1', None, 58213),
         ('J1816', 'SkyMapper', 'i', 56871, 58239), ('J1816', 'SkyMapper', 'g', 57978, 58275),
         ('CGCS4435', 'ZTF', 'r', 58767, 58198), ('J0633', 'ZTF', 'r', 58361, 58769)]
# star, survey, filter, first and last year, period (days), order of the slow curve taken out
PULSES = [('J0823', 'ZTF', 'r', 2018, 2026, 203, 6), ('J1816', 'Gaia', 'G', 2014, 2021, 316, 4),
          ('J1816', 'ZTF', 'g', 2018, 2026, 316, 4), ('J0054', 'Gaia', 'G', 2014, 2021, 309, 4),
          ('J0553', 'OGLE-III', 'I', 2001, 2010, 832, 3), ('J0112', 'OGLE-III', 'I', 2001, 2010, 832, 3)]


def pct(v, p):
    v = sorted(v); x = (len(v) - 1) * p / 100; i = int(x)
    return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (x - i)


def at(c, t):
    """straight line between the two nearest visits; the end value outside"""
    if t <= c[0][0]: return c[0][1]
    for (a, x), (b, y) in zip(c, c[1:]):
        if a <= t <= b: return x + (y - x) * (t - a) / (b - a)
    return c[-1][1]


def fade(s):
    u = (float(s['usual_from']), float(s['usual_to'])); f = (float(s['fade_from']), float(s['fade_to'])); k = s['star']
    g = LC[k, 'Gaia', 'G']; us = [m for t, m in g if u[0] <= year(t) <= u[1]]; fa = [(m, t) for t, m in g if f[0] <= year(t) <= f[1]]
    N = median(us); deep, when = max(fa); steep = 0
    for i, (a, x) in enumerate(g):
        for b, y in g[i + 1:]:
            if 20 < b - a < 100 and b <= when + .5 and year(a) >= f[0] - .1: steep = max(steep, (y - x) / (b - a) * 30)
    o = {'star': k, 'usual_g': round(N, 2), 'usual_swing': round(pct(us, 95) - pct(us, 5), 2), 'visits_usual': len(us), 'fade_mag': round(deep - N, 2), 'deepest': round(year(when), 2), 'fastest_drop_per_30d': round(steep, 2)}
    for b in ('BP', 'RP'):
        c = LC[k, 'Gaia', b]; n = median(m for t, m in c if u[0] <= year(t) <= u[1])
        lo = [m - n for t, m in c if f[0] <= year(t) <= f[1] and at(g, t) - N > .5 * (deep - N) and at(g, t) < 19.5]
        o['fade_' + b.lower() + '_median'] = round(median(lo), 2) if lo else ''
    return o


def night(k, sv, b, t):
    v = [m for x, m in LC[k, sv, b] if abs(x - t) < 1.01]
    return median(v)


def pair(p):
    k, sv, b, t0, t1 = p; s = next(x for x in STARS if x['star'] == k); g = LC[k, 'Gaia', 'G']
    if sv == 'NEOWISE':
        c = LC[k, sv, b]; n = [m for t, m in c if float(s['usual_from']) - .7 <= year(t) <= float(s['usual_to'])]; m1, t1 = min(((abs(t - t1), m, t) for t, m in c))[1:]
        base = median(n); gb = median(m for t, m in g if float(s['usual_from']) <= year(t) <= float(s['usual_to'])); d0 = 'usual level'
    else:
        base = night(k, sv, b, t0); m1 = night(k, sv, b, t1); gb = at(g, t0); d0 = f'{year(t0):.2f}'
    return {'star': k, 'telescope': sv, 'filter': b, 'bright': d0, 'faint': f'{year(t1):.2f}', 'fade_mag': round(m1 - base, 2), 'gaia_same_dates': round(at(g, t1) - gb, 2)}


def solve(A, y):
    n = len(A[0]); M = [[sum(r[i] * r[j] for r in A) for j in range(n)] + [sum(r[i] * q for r, q in zip(A, y))] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda q: abs(M[q][i])); M[i], M[p] = M[p], M[i]
        for q in range(n):
            if q != i: h = M[q][i] / M[i][i]; M[q] = [a - h * c for a, c in zip(M[q], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def pulse(p):
    k, sv, b, y0, y1, P, o = p; c = [(t, m) for t, m in LC[k, sv, b] if y0 <= year(t) <= y1]; t = [q[0] for q in c]; m = [q[1] for q in c]; a, w = min(t), max(t) - min(t)
    base = [[math.cos(math.pi * j * (x - a) / w) for j in range(o + 1)] for x in t]; full = [r + [math.cos(2 * math.pi * x / P), math.sin(2 * math.pi * x / P)] for r, x in zip(base, t)]
    def rest(A): z = solve(A, m); return sum((q - sum(u * v for u, v in zip(r, z))) ** 2 for r, q in zip(A, m)), z
    r0, _ = rest(base); r1, z = rest(full)
    return {'star': k, 'survey': sv, 'filter': b, 'nights': len(c), 'period_d': P, 'full_swing_mag': round(2 * math.hypot(z[-2], z[-1]), 2), 'share_explained': round(1 - r1 / r0, 2)}


def bands():
    R = rd('spectra.csv'); out = []
    for s in [k for k in R[0] if k != 'nm']:
        v = [(float(r['nm']), float(r[s])) for r in R if r[s]]; f = lambda a, b: [y for x, y in v if a <= x <= b]
        d = lambda lo, mid, hi: round(1 - min(f(*mid)) / ((max(f(*lo)) + max(f(*hi))) / 2), 2)
        out.append({'star': s, 'c2_516nm': d((480, 495), (500, 520), (522, 536)), 'c2_563nm': d((522, 536), (538, 556), (558, 575)), 'cn_800nm': d((765, 782), (785, 815), (830, 860)), 'tio_765nm': d((740, 755), (757, 785), (800, 830))})
    return out


def others():
    w = LC['J0553', 'NEOWISE', 'W2']; u = [m for t, m in w if year(t) <= 2018.1]; b, tb = min((m, t) for t, m in w)
    o = [{'what': 'J0553 brightening at 4.6 microns (mag)', 'value': round(median(u) - b, 2), 'when': round(year(tb), 1)}]
    r = [(t, m) for t, m in LC['J1741', 'SkyMapper', 'r']]; m1, t1 = max((m, t) for t, m in r); base = median(m for t, m in r if 2017 <= year(t) <= 2018.6)
    o.append({'what': 'J1741 deepest SkyMapper r picture (mag)', 'value': round(m1 - base, 2), 'when': round(year(t1), 2)})
    g = LC['J1741', 'Gaia', 'G']; n = float(fade(next(s for s in STARS if s['star'] == 'J1741'))['usual_g']); m1, t1 = max((m, t) for t, m in g if year(t) < 2016); o.append({'what': 'J1741 earlier Gaia dip (mag)', 'value': round(m1 - n, 2), 'when': round(year(t1), 1)})
    g = LC['J0633', 'Gaia', 'G']; n = float(fade(next(s for s in STARS if s['star'] == 'J0633'))['usual_g']); m1, t1 = max((m, t) for t, m in g if year(t) < 2018); o.append({'what': 'J0633 earlier Gaia fade (mag)', 'value': round(m1 - n, 2), 'when': round(year(t1), 1)})
    for k, b, y0 in (('J1816', 'g', 2019), ('J0823', 'r', 2023), ('J0633', 'r', 2024)):
        c = LC[k, 'ZTF', b]; m1, t1 = max((m, t) for t, m in c if year(t) > y0); o.append({'what': f'{k} later ZTF {b} fade, below its brightest ZTF nights (mag)', 'value': round(m1 - pct([m for t, m in c], 3), 1), 'when': round(year(t1), 1)})
    v = LC['J0553', 'VISTA', 'Ks']; u = [m for t, m in v if year(t) < 2018]; o.append({'what': 'J0553 VISTA Ks, below usual (mag)', 'value': round(v[-1][1] - median(u), 1), 'when': round(year(v[-1][0]), 1)})
    for k in ('J0553', 'J0112'):
        c = [m for t, m in LC[k, 'OGLE-III', 'I']]; o.append({'what': f'{k} full range in OGLE-III I (mag)', 'value': round(max(c) - min(c), 2), 'when': '2001-2009'})
    return o


TABLES = {'others.csv': others, 'fades.csv': lambda: [fade(s) for s in STARS], 'same_fade.csv': lambda: [pair(p) for p in PAIRS], 'pulses.csv': lambda: [pulse(p) for p in PULSES], 'bands.csv': bands}
if __name__ == '__main__':
    for f, fn in TABLES.items():
        r = fn()
        with open(os.path.join(H, f), 'w', newline='', encoding='utf-8') as h:
            w = csv.DictWriter(h, list(r[0]), lineterminator='\n'); w.writeheader(); w.writerows(r)
        print(f, len(r))
