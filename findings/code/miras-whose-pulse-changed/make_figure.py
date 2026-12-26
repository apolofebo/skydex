"""Draws the figure from the tables of this folder (needs numpy, matplotlib, Pillow). Run verify.py first: it writes periods.csv. Usage: python3 make_figure.py OUT.webp"""
import csv, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)) + '/'; INK, MUT, GRID = '#191919', '#5f5f5b', '#e6e5de'
COL = {'OGLE': '#257de0', 'Gaia': '#f47230', 'ASAS-SN': '#00a283', 'Harvard': '#4a3aa7'}; MARK = {'OGLE': 'o', 'Gaia': 's', 'ASAS-SN': 'D', 'Harvard': '^'}; NAME = {'Harvard': 'Harvard plates'}
plt.rcParams.update({'font.size': 13.5, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': '#b9b8ae', 'xtick.color': MUT, 'ytick.color': MUT, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.facecolor': 'white'})
R = lambda f: list(csv.DictReader(open(D + f)))
year = lambda t: 2000 + (t + 2450000 - 2451545) / 365.25; jd = lambda y: (y - 2000) * 365.25 + 1545
L = R('light_blg225280.csv'); P = {r['key']: r for r in R('periods.csv')}
def light(inst, band, a, b):
    q = np.array([(float(r['jd_minus_2450000']), float(r['value'])) for r in L if r['instrument'] == inst and r['band'] == band]); return q[(q[:, 0] >= jd(a)) & (q[:, 0] < jd(b))]
def wave(q, period, harm=2):
    X = lambda t: np.column_stack([np.ones_like(t)] + [g(2 * np.pi * h * t / period) for h in range(1, harm + 1) for g in (np.cos, np.sin)]); c = np.linalg.lstsq(X(q[:, 0]), q[:, 1], rcond=None)[0]; return lambda t: X(np.asarray(t, float)) @ c
fig = plt.figure(figsize=(12.4, 11.2), dpi=125)
left = fig.add_gridspec(3, 1, left=.062, right=.475, top=.885, bottom=.062, hspace=.34); right = fig.add_gridspec(4, 1, left=.585, right=.975, top=.885, bottom=.062, hspace=.42)
fig.text(.012, .967, 'OGLE-BLG-LPV-225280: pulses crowd together', fontsize=15.5, weight='bold'); fig.text(.53, .967, 'Time from pulse to pulse, in days', fontsize=15.5, weight='bold')
SPAN = 1010; g0 = light('Gaia', 'G', 2014, 2017.1); o0 = light('OGLE', 'I', 2014.5, 2017); shift = np.median([v - o0[np.argmin(abs(o0[:, 0] - t)), 1] for t, v in g0 if abs(o0[:, 0] - t).min() < 3])
for i, (key, a, b, sets) in enumerate((('a1', 2001.9, 2005, ('OGLE',)), ('a4', 2014.2, 2017.1, ('OGLE', 'Gaia')), ('a6', 2017.1, 2020.2, ('Gaia',)))):
    ax = fig.add_subplot(left[i]); per = float(P[key]['period_days']); S = [(n, light(n, 'I' if n == 'OGLE' else 'G', a, b)) for n in sets]; S = [(n, np.column_stack([q[:, 0], q[:, 1] - (shift if n == 'Gaia' else 0)])) for n, q in S]
    A = np.vstack([q for _, q in S]); w = wave(A, per); f = np.linspace(A[:, 0].min() - 5, A[:, 0].min() + per, 2000); top = f[np.argmin(w(f))]; t = np.linspace(-60, SPAN, 1500); ax.plot(t, w(t + top), color='#b9b8ae', lw=1.6, zorder=1)
    for k in range(0, int(SPAN / per) + 1): ax.axvline(k * per, color=GRID, lw=1.6, zorder=0); ax.text(k * per, 11.18, str(k + 1), ha='center', va='center', fontsize=13, weight='bold')
    for n, q in S: ax.plot(q[:, 0] - top, q[:, 1], MARK[n], ms=6.5 if n == 'Gaia' else 4, mec='white', mew=.6 if n == 'Gaia' else .2, color=COL[n], zorder=3 if n == 'Gaia' else 2)
    ax.set_xlim(-60, SPAN); ax.set_ylim(14.6, 11.0); ax.set_yticks([12, 13, 14]); ax.set_title('%.0f to %.0f: %.0f days' % (round(year(A[:, 0].min()) - .5), round(year(A[:, 0].max()) - .5), per), loc='left', fontsize=14, weight='bold', pad=6)
    if i == 1: ax.set_ylabel('magnitude (OGLE I; Gaia G shifted)', labelpad=8)
    if i == 2: ax.set_xlabel('days since a maximum')
for i, (c, name, x0, x1, ticks, ylim) in enumerate((('a', 'OGLE-BLG-LPV-225280', 1994, 2028, range(1995, 2030, 5), (165, 275)), ('d', 'V0646 CrA', 1885, 2030, range(1900, 2030, 20), (290, 410)), ('c', 'OGLE-LMC-LPV-66916', 1994, 2028, range(1995, 2030, 5), (295, 385)), ('b', 'LMC V1325', 1994, 2028, range(1995, 2030, 5), (405, 505)))):
    ax = fig.add_subplot(right[i]); ax.grid(axis='y', color=GRID, lw=.8); ax.set_axisbelow(True); ax.set_title(name, loc='left', fontsize=14, weight='bold', pad=6)
    for r in (r for r in P.values() if r['key'][0] == c):
        n = r['instrument']; m, p, e = float(r['mean_year']), float(r['period_days']), float(r['error_days']); soft = r['key'] in ('a9', 'a10')
        ax.plot([float(r['first_year']), float(r['last_year'])], [p, p], color=COL[n], lw=1.6, alpha=.55, zorder=2); ax.errorbar(m, p, e, fmt=MARK[n], ms=8, color=COL[n], mec=COL[n] if soft else 'white', mfc='white' if soft else COL[n], mew=1.6 if soft else .8, elinewidth=1.6, zorder=3)
    ax.set_xlim(x0, x1); ax.set_xticks(list(ticks)); ax.set_ylim(*ylim)
    if c == 'a': ax.axhline(182.6, color=MUT, lw=1, ls=':'); ax.text(1994.6, 185, 'half a year', fontsize=11.5, color=MUT, va='bottom')
for n in COL: fig.axes[3].plot([], [], MARK[n], ms=8, color=COL[n], label=NAME.get(n, n))
h, l = fig.axes[3].get_legend_handles_labels(); fig.legend(h, l, loc='upper left', bbox_to_anchor=(.52, .957), ncol=4, fontsize=12.5, frameon=False, handletextpad=.05, columnspacing=1.0)
fig.text(.012, .938, 'numbers count the maxima; all three stretches have the same length', fontsize=12.5, color=MUT, va='center')
out = sys.argv[1]; fig.savefig(out[:-5] + '.png'); Image.open(out[:-5] + '.png').convert('RGB').save(out, quality=84, method=6)
