"""Draws the figure from the tables in this folder (needs numpy, scipy, matplotlib, Pillow). Usage: python3 make_figure.py OUT.webp"""
import os, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d
from refit_lines import vac, without_oi
from verify import tab, visits, mjy, D
INK, MUT, GRID, IR, RAD, OPT = '#191919', '#5f5f5b', '#e6e5de', '#f47230', '#257de0', '#00a283'
plt.rcParams.update({'font.size': 15, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': '#b9b8ae', 'xtick.color': MUT, 'ytick.color': MUT, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.facecolor': '#ffffff'})
yr = lambda d: float(d[:4]) + (float(d[5:7]) - 1) / 12 + float(d[8:]) / 365.25
fig = plt.figure(figsize=(13.4, 9.6), dpi=120); top = fig.add_gridspec(1, 3, left=.062, right=.99, top=.905, bottom=.545, wspace=.17); low = fig.add_gridspec(1, 3, left=.062, right=.99, top=.43, bottom=.085, wspace=.17)
# infrared light and radio waves against time, one scale
for i, (n, ttl, ym) in enumerate((('J0139', 'J0139: infrared, radio', 3.0), ('J2245', 'J2245: infrared, radio', 4.0), ('J1532', 'J1532: infrared', 2.75))):
    a = fig.add_subplot(top[i]); v = visits(n); a.grid(axis='y', color=GRID, lw=.8); a.set_axisbelow(True); x = [q[0] for q in v]; y = [mjy(q[2]) for q in v]; e = [mjy(q[2]) * q[3] * .921 for q in v]
    quiet = {'J0139': 2021.2, 'J2245': 2019.7, 'J1532': 2019.2}[n]; b = np.median([k for t, k in zip(x, y) if t < quiet]); a.axhline(b, color=MUT, lw=1.1, ls=':')
    a.plot(x, y, '-', color=IR, lw=1.4, alpha=.6); a.errorbar(x, y, e, fmt='o', ms=8, mec='white', mew=.8, color=IR, elinewidth=1.4)
    if n != 'J1532': r = [q for q in tab('radio.csv') if q['object'] == n]; a.errorbar([yr(q['date']) for q in r], [float(q['flux_3GHz_mJy']) for q in r], [float(q['err_mJy']) for q in r], fmt='D', ms=9, mec='white', mew=.8, color=RAD, elinewidth=1.8, zorder=5)
    if n == 'J2245': s = tab('spherex_j2245.csv'); f = np.array([float(q['galaxy_mJy']) for q in s]); a.errorbar([2000 + (np.median([float(q['mjd']) for q in s]) - 51544.5) / 365.25], [np.median(f)], [.04], fmt='s', ms=9, color=IR, mfc='white', mew=2); a.text(2026.7, 1.44, 'SPHEREx', ha='right', fontsize=13, color=MUT)
    for t, lab in {'J0139': ((2021.97, 'DESI'),), 'J1532': ((2017.41, 'MaNGA'), (2021.47, 'DESI')), 'J2245': ()}[n]: a.plot([t, t], [0, ym * .955], color=OPT, lw=1.8, zorder=1); a.text(t - .15, ym * .965, lab, color=INK, fontsize=13.5, ha='right', va='top')
    a.set_xlim(2013.6, 2026.9); a.set_ylim(-.28 if n != 'J1532' else 0, ym); a.set_xticks([2014, 2018, 2022, 2026]); a.set_title(ttl, loc='left', fontsize=16, weight='bold', pad=9)
    if i == 0: a.set_ylabel('flux density (mJy)'); a.text(2013.9, b + .13, 'earlier level', fontsize=13, color=MUT)
    if i == 1: a.text(2013.9, b + .13, 'earlier level', fontsize=13, color=MUT)
    if i == 2: a.text(2013.9, b - .2, 'earlier level', fontsize=13, color=MUT)
h = [plt.Line2D([], [], marker='o', color=IR, ls='', ms=9), plt.Line2D([], [], marker='D', color=RAD, ls='', ms=9), plt.Line2D([], [], color=OPT, lw=2)]
fig.legend(h, ['infrared, 4.6 µm (NEOWISE)', 'radio, 3 GHz (VLASS)', 'day of a spectrum'], loc='upper left', bbox_to_anchor=(.05, 1.003), ncol=3, frameon=False, fontsize=14.5, handletextpad=.4, columnspacing=1.8)
# iron lines before and after
def spec(n): r = tab('spectrum_' + n + '.csv'); return tuple(np.array([float(q[k]) for q in r]) for k in ('wavelength_vacuum_A', 'flux', 'err'))
def one(ax, w, f, z, lo, hi, x0, col, off, sm):
    r = w / (1 + z); k = (r > lo) & (r < hi); s = gaussian_filter1d(f, sm / np.median(np.diff(r)) / 2.355); c = np.median(f[k]); ax.plot(r[k] - x0, s[k] / c + off, color=col, lw=2)
LIN = ((6374.5, '[Fe X]'), (7891.8, '[Fe XI]')); r = tab('j1532_desi_and_manga.csv'); R = np.array([float(q['wavelength_vacuum_rest_A']) for q in r]); G = np.array([float(q['desi_flux']) for q in r]); M = np.array([float(q['manga_flux']) for q in r])
w, f, e = spec('j0139_desi'); f = without_oi(w, f, e, .1196)[0]
P = (('J0139: iron lines at the top', ((w, f, .1196, INK, 'DESI 2021'),), 4.), ('J1532: iron lines appear', ((R, M, 0, '#9a998f', 'MaNGA 2017'), (R, G, 0, INK, 'DESI 2021')), 3.), ('J0216: iron lines appear', ((*spec('j0216_sdss')[:2], .1609, '#9a998f', 'SDSS 2014'), (*spec('j0216_desi')[:2], .1609, INK, 'DESI 2022')), 6.))
for i, (ttl, S, sm) in enumerate(P):
    g = low[i].subgridspec(1, 2, wspace=.08); step = {0: 0, 1: .22, 2: .32}[i]; yl = {0: (.86, 1.45), 1: (.9, 1.5), 2: (.88, 1.66)}[i]
    for j, (l, nm) in enumerate(LIN):
        a = fig.add_subplot(g[j]); a.axvline(0, color='#b9b8ae', lw=1.4, ls='--', zorder=0)
        for q, (ww, ff, z, c, lab) in enumerate(S):
            one(a, ww, ff, z, vac(l) - 42, vac(l) + 42, vac(l), c, q * step, sm)
            if j == 0: a.text(-41, 1 + q * step + {0: .14, 1: .045, 2: .075}[i], lab.replace(' ', '\n'), fontsize=13, linespacing=.95, color=INK if q or len(S) == 1 else MUT)
        a.set_xlim(-42, 42); a.set_ylim(*yl); a.set_yticks([]); a.set_xticks([-30, 0, 30]); a.spines['left'].set_visible(j == 0); a.text(3 if j == 0 else 3, yl[1] - .005, nm, fontsize=14, va='top', ha='left')
        if j == 0: a.set_title(ttl, loc='left', fontsize=16, weight='bold', pad=9)
        if j == 0 and i == 0: a.set_ylabel('brightness (scaled)')
    fig.text(low[i].get_position(fig).x0 + low[i].get_position(fig).width / 2, .012, 'ångström from the line', ha='center', fontsize=15)
out = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'; fig.savefig(out.replace('.webp', '.png'))
from PIL import Image
Image.open(out.replace('.webp', '.png')).convert('RGB').save(out, quality=88)
