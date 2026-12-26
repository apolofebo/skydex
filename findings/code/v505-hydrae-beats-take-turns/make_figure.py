"""Draws the figure from months.csv, swings.csv and tess.csv.   python3 make_figure.py out.webp   (numpy, matplotlib, pillow)"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); INK, GREY = '#191919', '#5f6368'
BEATS = (('0.362', '#2a78d6', 's', 'first beat'), ('0.368', '#eb6834', 'o', 'second beat'), ('0.346', '#1baf7a', '^', 'third beat'))
plt.rcParams.update({'font.size': 16, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#9aa0a6', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY})
fig = plt.figure(figsize=(8, 11.2)); fig.text(.02, .972, 'Three beats, and the lead changes', fontsize=22, fontweight='bold'); fig.text(.02, .944, 'Strength of each beat in V505 Hydrae (full height of its wave)', fontsize=16, color=GREY)
L = fig.add_axes([0, .9, 1, .03]); L.axis('off'); L.set_xlim(0, 1); L.set_ylim(0, 1)
for x, (k, c, m, n) in zip((.035, .37, .705), BEATS): L.plot([x], [.5], m, color=c, ms=12); L.text(x + .025, .5, f'{k} days', fontsize=17, va='center')
M = rd('months.csv'); T = [r for r in rd('swings.csv') if r['telescope'].startswith('tess')]
for R, name, unit, y0, top, ticks in ((M, 'ZTF', 'mag', .632, .36, (0, .1, .2, .3)), (T, 'TESS', 'electrons per second', .352, 5.9, (0, 2, 4))):
    a = fig.add_axes([.105, y0, .87, .235]); a.set_axisbelow(True); a.grid(axis='y', color='#e8eaed', lw=1); x = np.array([float(r['mean_year']) for r in R])
    for k, c, m, n in BEATS:
        y, e = (np.array([float(r[f'{k}_{q}']) for r in R]) for q in ('swing', 'err')); gap = np.r_[0, np.where(np.diff(x) > .45)[0] + 1, len(x)] if name == 'ZTF' else (0, len(x))
        a.plot(x, y, '-', color=c, lw=1.2, alpha=.45, zorder=2); [a.plot(x[i:j], y[i:j], '-', color=c, lw=2.4, zorder=3) for i, j in zip(gap[:-1], gap[1:]) if name == 'ZTF']; a.errorbar(x, y, e, fmt=m, color=c, ms=10, mec='white', mew=1.3, elinewidth=1.6, zorder=4)
    a.set_xlim(2018.4, 2025.8); a.set_ylim(0, top); a.set_yticks(ticks); a.set_xticks(range(2019, 2026)); a.text(2025.75, top * .99, name, fontsize=20, fontweight='bold', ha='right', va='top'); a.text(2018.47, top * .985, unit, fontsize=14, color=GREY, va='top')
    if name == 'TESS': a.text(2019.2, 4.55, 'about level', fontsize=15, ha='center'); a.text(2022.1, 4.85, 'second leads', fontsize=15, ha='center'); a.text(2025.75, 4.18, 'third draws level', fontsize=15, ha='right')
fig.text(.02, .298, 'TESS: all waves near three per day', fontsize=18, fontweight='bold'); X = rd('tess.csv')
for j, (sec, lab) in enumerate((('8', 'Feb 2019'), ('34', 'Jan-Feb 2021'), ('61', 'Jan-Feb 2023'), ('88', 'Jan-Feb 2025'))):
    t, y = (np.array([float(q[k]) for q in X if q['sector'] == sec]) for k in ('time', 'flux')); y = y - y.mean(); F = np.arange(2.6, 3.0, .002); Z = np.c_[np.ones(len(t)), t - t.mean()]; A = [2 * np.hypot(*np.linalg.lstsq(np.c_[np.ones(len(t)), np.cos(2 * np.pi * f * (t - t.mean())), np.sin(2 * np.pi * f * (t - t.mean()))], y, rcond=None)[0][1:]) for f in F]
    b = fig.add_axes([.035 + .243 * j, .062, .215, .18]); b.set_ylim(0, 6.6); b.set_yticks([]); b.set_xlim(2.6, 3.0); b.set_xticks([2.7, 2.9]); b.set_title(lab, fontsize=16, pad=8)
    for (k, c, m, n), P in zip(BEATS, (.3616, .3679, .3458)): b.axvline(1 / P, color=c, lw=6, alpha=.32, ymax=.9); b.plot([1 / P], [6.3], m, color=c, ms=9, clip_on=False)
    b.plot(F, A, color=INK, lw=2.2)
fig.text(.5, .012, 'beats per day', ha='center', fontsize=16)
out = sys.argv[1]; png = os.path.splitext(out)[0] + '_preview.png'; fig.savefig(png, dpi=125); Image.open(png).convert('RGB').save(out, 'WEBP', quality=88); print(os.path.getsize(out))
