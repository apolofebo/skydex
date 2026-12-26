"""Recomputes the numbers of this entry from the attached tables. Needs Python 3 and numpy; no network. Usage: python analyze.py"""
import csv, math
from pathlib import Path
import numpy as np
H = Path(__file__).parent
year = lambda jd: 2000 + (jd - 2451545) / 365.25
R = [r for r in csv.DictReader(open(H / 'plates.csv', encoding='utf-8'))]
good = [r for r in R if r['good'] == '1' and r['series'] != 'dsr']
stars = sorted({r['star'] for r in R})
offset = {}                                   # median of every star in every plate series
for s in stars:
    for k in {r['series'] for r in good if r['star'] == s}:
        m = [float(r['mag']) for r in good if r['star'] == s and r['series'] == k]
        if len(m) >= 25: offset[s, k] = np.median(m)
def curve(s): return np.array(sorted((year(float(r['jd'])), float(r['mag']) - offset[s, r['series']]) for r in good if r['star'] == s and (s, r['series']) in offset))
T = curve('target'); N = {s: curve(s) for s in stars if s != 'target'}
print(f'Good blue plates of the star: {len(T)}, {T[0, 0]:.1f} to {T[-1, 0]:.1f}; comparison stars: {len(N)}')
FADES = {'first': (1931.1, 1933.16), 'second': (1981.9, 1984.17)}
inside = lambda t: np.any([(t > a) & (t < b) for a, b in FADES.values()], axis=0)
q = T[~inside(T[:, 0]), 1]; print(f'Outside the fadings: scatter {1.4826 * np.median(np.abs(q - np.median(q))):.2f} mag')
for n, (a, b) in FADES.items():
    m = T[(T[:, 0] > a) & (T[:, 0] < b)]; c = [np.median(v[(v[:, 0] > a) & (v[:, 0] < b), 1]) for v in N.values() if ((v[:, 0] > a) & (v[:, 0] < b)).sum() >= 5]
    before = T[(T[:, 0] < a) & (T[:, 1] < .4)][-1, 0]; after = T[(T[:, 0] > b) & (T[:, 1] < .4)][0, 0]
    print(f'{n}: {len(m)} plates, median depth {np.median(m[:, 1]):.2f} mag (16-84 %: {np.percentile(m[:, 1], 16):.2f} to {np.percentile(m[:, 1], 84):.2f}); {len(c)} comparison stars {min(c):+.2f} to {max(c):+.2f}')
    print(f'   last normal plate before {before:.2f}, first faint {m[0, 0]:.2f}, last faint {m[-1, 0]:.2f}, first normal {after:.2f}; length {m[-1, 0] - m[0, 0]:.2f} to {after - before:.2f} yr')
    FADES[n] = (before, m[0, 0], m[-1, 0], after)
f, s = FADES['first'], FADES['second']; lo, hi = s[2] - f[3], s[3] - f[2]; print(f'Interval between the ends: {lo:.2f} to {hi:.2f} yr; between the starts: {s[0] - f[1]:.2f} to {s[1] - f[0]:.2f} yr')
print(f'Next fading if periodic: start {max(f[0] + 2 * lo, s[0] + lo):.1f} to {min(f[1] + 2 * hi, s[1] + hi):.1f}, end {s[2] + lo:.1f} to {s[3] + hi:.1f}')
P = (lo + hi) / 2; end = (f[2] + f[3]) / 2; excluded, open_ = [], []
for n in range(2, 26):                        # would shorter periods P/n have shown further fadings?
    k = [end + j * P / n for j in range(-60, 60)]; k = [e for e in k if min(abs(e - end), abs(e - end - P)) > 1.5]
    v = [T[(T[:, 0] > e - 1.8) & (T[:, 0] < e - .15), 1] for e in k]; bad = sum(len(x) >= 5 and np.median(x) < .3 for x in v); (excluded if bad else open_).append(n)
print('Shorter periods P/n excluded for n =', excluded, 'not excluded:', open_)
for D in (np.median(T[(T[:, 0] > 1931.1) & (T[:, 0] < 1933.16), 1]), np.median(T[(T[:, 0] > 1981.9) & (T[:, 0] < 1984.17), 1])): print(f'Depth {D:.2f} mag: {100 * (1 - 10 ** (-.4 * D)):.0f} % of the blue light missing, blue magnitude of the missing light {12.18 - 2.5 * math.log10(1 - 10 ** (-.4 * D)):.1f}')
for M in (20, 30, 40):
    a = (M * P * P) ** (1 / 3); v = 2 * math.pi * a * 215.03 / P; print(f'Total mass {M} Suns: separation {a:.0f} au; circular central eclipse of {f[2] - f[1]:.1f} to {f[3] - f[0]:.1f} yr needs a radius of {v * (f[2] - f[1]) / 2:.0f} to {v * (f[3] - f[0]) / 2:.0f} Suns')
red = {s: [(year(float(r['jd'])), float(r['mag'])) for r in R if r['star'] == s and r['series'] == 'dsr'] for s in stars}
d = lambda v: np.median([m for t, m in v if 1981.9 < t < 1984.17]) - np.median([m for t, m in v if t < 1975])
print(f"Red plates (all flagged as poor): star {d(red['target']):+.2f} mag in 1982-84 against 1970-71 (n = {sum(1981.9 < t < 1984.17 for t, _ in red['target'])} and {sum(t < 1975 for t, _ in red['target'])}), comparison stars", ', '.join(f'{d(v):+.2f}' for s, v in red.items() if s != 'target' and sum(1981.9 < t < 1984.17 for t, _ in v) >= 5))
