#!/usr/bin/env python3
"""Draws the entry's figure from light_curve.csv and late_outburst.csv (needs numpy and matplotlib).  python3 make_figure.py out.png"""
import csv, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

H = Path(__file__).resolve().parent; R = list(csv.DictReader(open(H/'light_curve.csv')))
t, y = (np.array([float(r[k]) for r in R]) for k in ('t_btjd', 'flux_e_per_s')); mag = lambda f: 20.44-2.5*np.log10(f)
P, T0 = 81.629/1440, 2190.5; DAY = 2190.5   # BTJD 2190.5 = 2020 December 7.0
INK, GREY, BLUE, ORANGE = '#191919', '#5f5f5f', '#0072b2', '#d55e00'
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['DejaVu Sans'], 'font.size': 16, 'axes.edgecolor': '#9a9a9a', 'axes.linewidth': 1,
                     'xtick.color': INK, 'ytick.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'text.color': INK, 'axes.labelcolor': INK})
fig, (a, b, c) = plt.subplots(3, 1, figsize=(8.6, 13.2), dpi=115, facecolor='white'); fig.subplots_adjust(left=.125, right=.975, top=.965, bottom=.058, hspace=.42)
for x in (a, b, c): x.grid(color='#ececec', lw=1); x.set_axisbelow(True)

# 1 outburst: averages of 82 minutes (one pulse)
e = np.arange(2189.55, 2200.25, P); m = [(u+P/2, y[(t >= u) & (t < u+P)]) for u in e]; m = [(u, v.mean(), v.std()/len(v)**.5) for u, v in m if len(v) > 5 and v.mean() > 1]
u, v, s = map(np.array, zip(*m)); a.plot(u-DAY+7, mag(v), 'o', ms=5.5, color=BLUE, mec='white', mew=.5)
a.plot([14.199], [18.4], 's', ms=14, color=ORANGE, mec='white', mew=1.5); a.annotate('MASTER: 18.4', (14.199, 18.4), (13.2, 20.3), ha='center', color=INK, arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.5))
a.text(9.6, 16.4, 'TESS, one dot per pulse', color=INK, va='center'); a.plot(9.0, 16.4, 'o', ms=8, color=BLUE)
a.axhline(22.45, color=GREY, ls=(0, (5, 4)), lw=1.8); a.text(5.95, 22.25, 'quiet star, 2013 to 2018 (DECam, g): 22.45', color=GREY, va='bottom')
late = [(float(r['t_mid_btjd'])-DAY+7, (float(r['flux_line_e_per_s'])+float(r['flux_curve_e_per_s']))/2) for r in csv.DictReader(open(H/'late_outburst.csv')) if float(r['t_mid_btjd']) < 2208.6]
a.plot([x for x, f in late], [mag(f) for x, f in late], 'o', ms=8, color='white', mec=BLUE, mew=1.8); a.text(17.3, 17.75, 'TESS, next series,\nhalf-day averages', color=INK, va='center'); a.text(24.1, 21.4, 'faded out', color=INK, va='center')
a.set_ylim(23.2, 15.8); a.set_xlim(5.4, 28); a.set_xticks(range(6, 28, 3)); a.set_xlabel('December 2020 (day, UT)'); a.set_ylabel('magnitude'); a.set_title('The outburst: about 6 magnitudes up', loc='left', fontweight='bold', fontsize=18)

# 2 zoom at the peak
k = (t > 2190.3) & (t < 2191.02); h = (t[k]-2190.3)*24; b.plot(h, y[k], '-', color=BLUE, lw=1.6, alpha=.55); b.plot(h, y[k], 'o', ms=6.5, color=BLUE, mec='white', mew=.7)
b.set_xlim(-.2, 17.4); b.set_ylim(0, 68); b.set_xticks(range(0, 18, 2)); b.set_xlabel('hours, from 6 December 2020, 19:12 UT'); b.set_ylabel('TESS light (electrons/s)'); b.set_title('Near the peak: a pulse every 82 minutes', loc='left', fontweight='bold', fontsize=18)
b.annotate('', (12, 4.5), (12+P*24, 4.5), arrowprops=dict(arrowstyle='<->', color=INK, lw=1.5)); b.text(12+P*24+.2, 4.5, '82 minutes', va='center')

# 3 folded: trend from a cubic, 14 steps per pulse
k = (t >= 2190.2) & (t < 2191.4); tt, yy = t[k], y[k]; w = 2*np.pi*(tt-T0)/P; H3 = np.column_stack([g(j*w) for j in (1, 2, 3) for g in (np.cos, np.sin)]); S = np.vander((tt-2190.8)/.6, 6); tr = S @ np.linalg.lstsq(S, yy, rcond=None)[0]
for _ in range(3): X = np.column_stack([S, H3*tr[:, None]]); q = np.linalg.lstsq(X, yy, rcond=None)[0]; tr = S @ q[:6]
ph = np.linspace(0, 1, 1000); f = lambda p: 1+np.column_stack([g(2*np.pi*j*p) for j in (1, 2, 3) for g in (np.cos, np.sin)])@q[6:]; low = ph[f(ph).argmin()]
x = ((tt-T0)/P-low+.5) % 1-.5; n = 14; ed = np.linspace(-.5, .5, n+1); z = yy/tr; bx = (ed[1:]+ed[:-1])/2; by = np.array([z[(x >= p) & (x < r)].mean() for p, r in zip(ed, ed[1:])]); be = np.array([z[(x >= p) & (x < r)].std(ddof=1)/((x >= p) & (x < r)).sum()**.5 for p, r in zip(ed, ed[1:])])
g = np.linspace(-.5, 1.5, 800); c.plot(g, f(g+low), color=BLUE, lw=2.2, alpha=.5)
for o in (0, 1): c.errorbar(bx+o, by, be, fmt='o', ms=8, color=BLUE, mec='white', mew=.8, elinewidth=1.8)
c.set_xlim(-.52, 1.52); c.set_xticks([-.5, 0, .5, 1, 1.5]); c.set_ylim(.5, 1.5); c.set_xlabel('pulses (one = 81.63 minutes, two shown)'); c.set_ylabel('light (average = 1)'); c.set_title('21 pulses at the peak, laid on top of each other', loc='left', fontweight='bold', fontsize=18)
fig.align_ylabels(); fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'figure.png'); print('peak to trough of the curve (mag)', round(2.5*np.log10(f(ph).max()/f(ph).min()), 3))
