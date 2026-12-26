"""Draws the figure from the tables in this folder (needs numpy, matplotlib, Pillow). Usage: python3 make_figure.py OUT.webp"""
import csv, io, json, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); INK, MUT, GRID, AX = '#191919', '#55554f', '#e6e5de', '#b9b8ae'
KMT, GAIA, OGLE, VVV, TESS, ATLAS = '#257de0', '#c2418a', '#f47230', '#00a283', '#257de0', '#f47230'
plt.rcParams.update({'font.size': 24, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': AX, 'xtick.color': MUT, 'ytick.color': MUT, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.facecolor': '#ffffff', 'axes.linewidth': 1.5, 'xtick.major.size': 6, 'ytick.major.size': 6})
def num(v):
    try: return float(v)
    except ValueError: return v
def tab(n): return [{k: num(v) for k, v in r.items()} for r in csv.DictReader(open(os.path.join(D, n), encoding='utf-8'))]
col = lambda r, *k: [np.array([x[i] for x in r], float) for i in k]
fig = plt.figure(figsize=(10, 18.8), dpi=100)
def panel(b, title, sub=None):
    a = fig.add_axes(b); a.grid(color=GRID, lw=1.2); a.set_axisbelow(True); fig.text(.02, b[1] + b[3] + (.029 if sub else .011), title, fontsize=27, weight='bold', va='baseline')
    if sub: fig.text(.02, b[1] + b[3] + .011, sub, fontsize=22, color=MUT, va='baseline')
    return a

# 1. KMT-2017-BLG-1653 in 2017: KMTNet, Gaia and the best single lens
a = panel([.115, .71, .865, .235], 'KMT-2017-BLG-1653, July to September 2017', 'the best single gravitational lens misses its outburst')
L = json.load(open(os.path.join(D, 'ml_lens_test.json')))['KMT-2017-BLG-1653, 2017']; A = lambda u: (u * u + 2) / (u * np.sqrt(u * u + 4)); K = tab('ml_kmt1653_kmtnet_2017.csv')
t, m, f, e = col([x for x in K if x['telescope_field'] == 'C01' and isinstance(x['i_mag_median'], float)], 'hjd_minus_2450000', 'i_mag_median', 'difference_flux', 'error')
u = lambda t: np.hypot(L['u0'], (t - L['t0']) / L['tE_days']); q = (t > 7800) & (t < 7930); v = f - np.median(f[q]); k1, k0 = np.polyfit(v, 10 ** (.4 * (28 - m)), 1); w = 1 / (e ** 2 + (.02 * np.clip(v, 0, None)) ** 2); g = A(u(t)) - 1; M, V = (w * g).sum() / w.sum(), (w * v).sum() / w.sum()
k = min(1.2 * 10 ** (.4 * (28 - np.median(m[q]))), (w * (g - M) * (v - V)).sum() / (w * (g - M) ** 2).sum()); x = np.linspace(7925, 8048, 600); a.plot(x, 28 - 2.5 * np.log10(k0 + k1 * (k * (A(u(x)) - 1) + V - k * M)), '-', color='#8d8c84', lw=4, zorder=1)
for s in ('C01', 'S01'): t, m = col([x for x in K if x['telescope_field'] == s and isinstance(x['i_mag_median'], float)], 'hjd_minus_2450000', 'i_mag_median'); a.plot(t, m, 'o', color=KMT, ms=9, mec='white', mew=.8, zorder=3)
t, m = col(tab('ml_kmt1653_gaia_dr4.csv'), 'jd_tcb_minus_2450000', 'g_mag'); a.plot(t, m, 'D', color=GAIA, ms=15, mec='white', mew=1.2, zorder=4)
a.set_xlim(7930, 8046); a.set_ylim(20.6, 16.1); a.set_yticks([17, 18, 19, 20]); a.set_xticks([7935.5, 7966.5, 7997.5, 8027.5]); a.set_xticklabels(['1 July', '1 Aug', '1 Sept', '1 Oct']); a.set_ylabel('magnitude')
a.text(7996, 16.75, 'KMTNet (I)', fontsize=24); a.text(7975, 18.98, 'Gaia (G)', fontsize=24, ha='left'); a.annotate('best single\nlens', (8016.5, 18.85), (8019, 17.72), fontsize=23, color=MUT, arrowprops=dict(arrowstyle='-', color='#8d8c84', lw=2))

# 2. the same star from 1997 to 2021
a = panel([.115, .522, .865, .125], 'The same star since 1998: five outbursts')
year = lambda h: 2000 + (h - 1544.5) / 365.25
t, d, i = col(tab('ml_kmt1653_ogle2.csv'), 'hjd_minus_2450000', 'difference_flux', 'i_mag_with_reference_star'); q = (t < 1060) | (t > 1200); a.plot(year(t), np.median(i[q]) - i, 'o', color=OGLE, ms=7, mec='white', mew=.5)
t, m = col([x for x in tab('ml_kmt1653_vvv_ks.csv') if x['object'] == 'star'], 'mjd', 'ks_mag'); n = np.floor(t); U = np.unique(n); y = np.array([np.median(m[n == z]) for z in U]); q = ((t > 55990) & (t < 56105)) | ((t > 56360) & (t < 56870)) | (t > 57000); a.plot(year(U - 49999.5), np.median(m[q]) - y, 'o', color=VVV, ms=8, mec='white', mew=.5)
for n, c in (('ml_kmt1653_kmtnet_2017.csv', 7930), ('ml_kmt1653_kmtnet_2021.csv', 9440)): t, m = col([x for x in tab(n) if x['telescope_field'] == 'C01' and isinstance(x['i_mag_median'], float)], 'hjd_minus_2450000', 'i_mag_median'); a.plot(year(t), np.median(m[t < c]) - m, 'o', color=KMT, ms=7, mec='white', mew=.5)
a.set_xlim(1996.2, 2023.4); a.set_ylim(-.75, 4.1); a.set_yticks([0, 1, 2, 3]); a.set_xticks([2000, 2005, 2010, 2015, 2020]); a.set_ylabel('mag brighter', labelpad=14)
for x, y, s, ha in ((1998.8, 1.75, '1998\nOGLE-II (I)', 'center'), (2012.45, 1.0, '2012, 2014\nVVV (Ks)', 'center'), (2017.65, 3.1, '2017', 'center'), (2021.8, 2.45, '2021', 'center')): a.text(x, y, s, fontsize=21, ha=ha, va='bottom', linespacing=1.05)
a.text(2019.75, .75, 'KMTNet\n(I)', fontsize=21, ha='center', va='bottom', linespacing=1.05)

# 3. J200349.9-713648: TESS, then ATLAS
S = {s['star']: s for s in tab('wz_stars.csv')}; s = S['J200349.9-713648']; top = s['top_btjd']
a = panel([.115, .302, .865, .135], 'J200349.9-713648, June 2026', 'a likely WZ Sagittae star: TESS from the start, then ATLAS')
t, f, sky = col(tab('wz_tess_j200349.csv'), 'btjd', 'flux_e_s', 'sky_e_s_px'); q = (sky < 4000) & (t > s['start_btjd']); t, f = t[q], f[q]; b = np.floor(t * 12); P = np.array([(t[b == z].mean(), f[b == z].mean()) for z in np.unique(b) if (b == z).sum() > 1]); a.plot(P[:, 0] - top, 20.80 - 2.5 * np.log10(np.maximum(P[:, 1], .5)), 'o', color=TESS, ms=7, mew=0)
N = [x for x in tab('wz_atlas_nights.csv') if x['star'] == s['star'] and 0 < x['btjd'] - top < 100]; d = [x for x in N if isinstance(x['mag_ab'], float)]; x, y, e = col(d, 'btjd', 'mag_ab', 'mag_err'); q = x - top < 74; a.plot(x[q] - top, y[q], '-', color=ATLAS, lw=1.6, alpha=.6); a.errorbar(x - top, y, e, fmt='o', color=ATLAS, ms=11, mec='white', mew=1, elinewidth=2)
x, y = col([x for x in N if x not in d], 'btjd', 'limit_3sigma_mag'); a.plot(x - top, y, 'v', mfc='none', mec=ATLAS, ms=10, mew=1.8)
a.axhline(s['quiet_mag_ab'], color=MUT, lw=1.8, ls=':'); a.text(99, 22.5, 'quiet star', fontsize=22, color=MUT, ha='right'); a.set_xlim(-4, 100); a.set_ylim(23.6, 13.2); a.set_yticks([14, 16, 18, 20, 22]); a.set_xticks([0, 20, 40, 60, 80]); a.set_ylabel('magnitude'); a.set_xlabel('days since the top', labelpad=2)
a.text(3.5, 14.3, 'TESS', fontsize=24); a.text(16, 15.6, 'ATLAS', fontsize=24); a.text(99, 15.4, 'at least four rebrightenings', fontsize=22, color=MUT, ha='right')
for x, y, l in ((34.4, 17.34, '1'), (40.4, 17.16, '2'), (45.3, 18.01, '3'), (54.5, 17.22, '4')): a.text(x, y - .5, l, ha='center', fontsize=22, weight='bold')

# 4. J023100.5-791320: TESS and ATLAS in July 2025, superhumps
S = {s['star']: s for s in tab('dn_stars.csv')}; s = S['J023100.5-791320']; top = s['top_btjd']
a = panel([.115, .062, .5, .135], 'J023100.5-791320 (AT 2022ttr), July 2025', 'a dwarf nova with superhumps')
R = [x for x in tab('dn_tess_j023100.csv') if x['sector'] == 94]; t, f, e = col(R, 'btjd', 'flux_e_s', 'err_e_s'); b = np.floor(t * 8); P = []
for z in np.unique(b):
    q = b == z
    if q.sum() > 1: P.append((t[q].mean(), f[q].mean(), (e[q] ** -2).sum() ** -.5))
P = np.array(P); q = (P[:, 0] > top - 1) & (P[:, 0] < top + 12.2) & (P[:, 1] > 4 * P[:, 2]); P = P[q]; a.plot(P[:, 0] - top, 20.80 - 2.5 * np.log10(P[:, 1]), 'o', color=TESS, ms=7, mew=0)
N = [x for x in tab('dn_atlas_nights.csv') if x['star'] == s['star'] and -4 < x['btjd'] - top < 14.5]; d = [x for x in N if isinstance(x['mag_ab'], float)]; x, y, e = col(d, 'btjd', 'mag_ab', 'mag_err'); a.errorbar(x - top, y, e, fmt='o', color=ATLAS, ms=13, mec='white', mew=1, elinewidth=2)
x, y = col([x for x in N if x not in d and x['limit_3sigma_mag'] > 19], 'btjd', 'limit_3sigma_mag'); a.plot(x - top, y, 'v', mfc='none', mec=ATLAS, ms=11, mew=1.8)
a.set_xlim(-4, 14.5); a.set_ylim(21.1, 17.2); a.set_yticks([18, 19, 20, 21]); a.set_xticks([0, 5, 10]); a.set_ylabel('magnitude'); a.set_xlabel('days since the top', labelpad=2); a.text(3, 19.1, 'TESS', fontsize=24); a.text(-3.6, 17.62, 'ATLAS', fontsize=24)
def fold(a_, b_, P, bins=12):     # brightness over a smooth curve (straight line through three cycles), folded; the highest point is put at 0 and 1
    q = (t > a_) & (t < b_); T, F = t[q], f[q]; h = P / 24; s = np.array([np.polyval(np.polyfit(T[abs(T - z) < 1.5 * h] - z, F[abs(T - z) < 1.5 * h], 1), 0) for z in T]); r = 100 * (F / s - 1); p = (T - a_) / h
    j = np.floor(p % 1 * bins).astype(int); m = np.array([r[j == i].mean() for i in range(bins)]); E = np.array([r[j == i].std() / (j == i).sum() ** .5 for i in range(bins)]); i = -m.argmax(); return np.arange(2 * bins + 1) / bins, np.r_[np.roll(m, i), np.roll(m, i), m.max()], np.r_[np.roll(E, i), np.roll(E, i), E[m.argmax()]]
c = fig.add_axes([.745, .062, .235, .135]); c.grid(color=GRID, lw=1.2); c.set_axisbelow(True); x, y, e = fold(3862.4, 3864.6, 2.399); c.axhline(0, color=AX, lw=1.5); c.errorbar(x, y, e, fmt='-o', color=TESS, ms=9, mec='white', mew=1, lw=2.4, elinewidth=1.8); c.set_xlim(-.06, 2.06); c.set_xticks([0, 1, 2]); c.set_ylim(-17, 27); c.set_yticks([-10, 0, 10, 20]); c.set_ylabel('wave (%)', labelpad=0); c.set_xlabel('cycles', labelpad=2); c.text(1, 21.5, 'TESS: 2.40 h', fontsize=22, ha='center')
b = io.BytesIO(); fig.savefig(b, format='png'); Image.open(b).convert('RGB').save(sys.argv[1], quality=80, method=6)
