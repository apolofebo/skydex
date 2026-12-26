"""Pulsation, speed and brightness of Gaia DR4 513892394595822464, and variability classes of 161 listed fast stars. Needs Python 3 and numpy; no network. Usage: python analyze.py"""
import csv
from collections import Counter
from pathlib import Path
import numpy as np
H = Path(__file__).parent; read = lambda f: list(csv.DictReader(open(H / f, encoding='utf-8'))); D = {}
for r in read('ztf.csv') + read('ztf_neighbours.csv'): D.setdefault(r['object'], {}).setdefault((r['series'], r['band']), []).append((float(r['mjd']), float(r['mag']), float(r['err'])))
def curve(o, band=None):                                      # median of each series removed, outliers cut
    T = []
    for (s, b), v in D[o].items():
        a = np.array(v)
        if band in (None, b): m = np.median(a[:, 1]); s = 1.4826 * np.median(abs(a[:, 1] - m)); a = a[abs(a[:, 1] - m) < max(6 * s, .1)]; T.append(np.c_[a[:, 0], a[:, 1] - np.median(a[:, 1]), 1 / np.maximum(a[:, 2], .012) ** 2])
    return np.concatenate(T).T
def fit(t, y, w, f): X = np.c_[np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t), np.ones(len(t))]; s = w ** .5; q = np.linalg.lstsq(X * s[:, None], y * s, rcond=None)[0]; return np.hypot(q[0], q[1]), y - X @ q
def peaks(t, y, w, n, top=24):                                # strongest frequencies from 3 to 24 per day; whole numbers per day are masked
    df = .1 / np.ptp(t); m = 1 << int(np.ceil(np.log2(4 * top / df))); i = np.floor((t - t[0]) * m * df).astype(int) % m; k = np.arange(int(3 / df), int(top / df)); F = k * df; out = []
    for _ in range(n):
        g = np.zeros(m); np.add.at(g, i, w * y); P = np.abs(np.fft.rfft(g)[k]) * 2 / w.sum(); q = P.copy(); q[abs(F - np.round(F)) < .02] = 0; f0 = F[q.argmax()]; fine = np.linspace(f0 - df, f0 + df, 81); f = fine[np.argmax([fit(t, y, w, x)[0] for x in fine])]; a, y = fit(t, y, w, f); out.append((f, a, q.max() / np.median(P)))
    return out
for b in (None, 'g', 'r'):
    t, y, w = curve('star', b); print('ZTF', b or 'g+r', len(t), 'points:', ', '.join(f'{f:.5f}/d = {24 / f:.4f} h, {1000 * a:.1f} mmag, S/N {s:.1f}' for f, a, s in peaks(t, y, w, 2)))
f = peaks(*curve('star'), 1)[0][0]; print(f'Gaia DR4 frequency 10.449517/d, difference {f - 10.449517:+.5f}/d')
nb = [o for o in D if o != 'star']; print(len(nb), 'neighbour stars: largest amplitude at this frequency', f'{1000 * max(fit(*curve(o), f)[0] for o in nb):.1f} mmag; highest S/N of any peak {max(peaks(*curve(o), 1)[0][2] for o in nb):.1f}')
g = np.random.default_rng(3); n = 200000; a, b = np.radians(35.572465), np.radians(62.756159); T = np.array([[-.0548755604, -.8734370902, -.4838350155], [.4941094279, -.44482963, .7469822445], [-.867666149, -.1980763734, .4559837762]]); p = np.array([-np.sin(a), np.cos(a), 0]); q = np.array([-np.sin(b) * np.cos(a), -np.sin(b) * np.sin(a), np.cos(b)]); r = np.array([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)])
for name, par in (('corrected parallax 0.488 mas', .48774), ('uncorrected parallax 0.427 mas', .42731)):
    P = g.normal(par, .00757, n); k = 4.74047 / P; V = T @ (np.outer(r, g.normal(58.13, 1.55, n)) + np.outer(p, -17.1461 * k) + np.outer(q, 26.684 * k)) + np.array([[12.9], [245.6], [7.78]]); X = T @ np.outer(r, 1 / P) + np.array([[-8.178], [0], [.02]]); R = np.hypot(X[0], X[1]); vR = (X[0] * V[0] + X[1] * V[1]) / R; vp = (X[1] * V[0] - X[0] * V[1]) / R; v = np.sqrt((V ** 2).sum(0)); print(f'{name}: distance {np.median(1 / P):.2f} kpc, speed {v.mean():.0f} +- {v.std():.0f} km/s, along rotation {vp.mean():.0f}, outward {vR.mean():.0f}, vertical {V[2].mean():.0f}, relative to 230 km/s rotation {np.sqrt(vR ** 2 + (vp - 230) ** 2 + V[2] ** 2).mean():.0f}')
A = 1.89 * .6744; print(f'Absolute G magnitude about {13.2607 - A - 5 * np.log10(100 / .48774):.1f} after {A:.1f} mag of extinction; fundamental-mode relation gives M_V {-2.94 * np.log10(1 / f) - 1.34:.1f}')
S = read('listed_stars.csv'); print(len(S), 'listed stars, Gaia DR4 classes:', dict(Counter(x['dr4_variable_class'] or 'no class' for x in S)), dict(Counter(x['dr4_variable_flag'] for x in S)))
