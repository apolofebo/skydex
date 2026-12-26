"""Draws the figure from the tables in this folder (needs numpy, astropy, matplotlib, Pillow). Usage: python3 make_figure.py OUT.webp"""
import csv
import os
import sys
import tempfile
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from PIL import Image
import track

D = os.path.dirname(os.path.abspath(__file__))
INK, MUT, VLA, LOF, PATH = '#191919', '#5f5f5b', '#257de0', '#f47230', '#8a8980'
plt.rcParams.update({'font.size': 13, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': '#b9b8ae', 'xtick.color': MUT, 'ytick.color': MUT, 'figure.facecolor': '#ffffff'})


def tab(n):
    return list(csv.DictReader(open(os.path.join(D, n))))


def grid(rows, key):
    e, n = np.array([float(r['east_arcsec']) for r in rows]), np.array([float(r['north_arcsec']) for r in rows])
    ue, un = np.unique(e), np.unique(n)
    z = np.empty((len(un), len(ue)))
    z[np.searchsorted(un, n), np.searchsorted(ue, e)] = [float(r[key]) for r in rows]
    h = (ue[1] - ue[0]) / 2
    return z[:, ::-1], (ue[-1] + h, ue[0] - h, un[0] - h, un[-1] + h)          # east to the left


def show(a, z, ext, lim, cmap='gray_r', lo=None):
    a.imshow(z, origin='lower', extent=ext, cmap=cmap, vmin=-lim if lo is None else lo, vmax=lim, interpolation='nearest')
    a.set_xticks([]); a.set_yticks([])


def mark(a, x, y, r1, r2, color):                  # open cross: the place of the dwarf, the image stays visible
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a.plot([x + dx * r1, x + dx * r2], [y + dy * r1, y + dy * r2], '-', color=color, lw=2.2, solid_capstyle='butt')


def bar(a, ext, L):
    x0 = ext[0] - .06 * (ext[0] - ext[1]); y = ext[2] + .07 * (ext[3] - ext[2])
    a.plot([x0, x0 - L], [y, y], '-', color=INK, lw=2.5, solid_capstyle='butt')
    a.text(x0 - L / 2, y + .025 * (ext[3] - ext[2]), '%d arcsec' % L, ha='center', va='bottom', fontsize=12)


V, S, F = tab('vla_epochs.csv'), tab('vla_stack.csv'), tab('vla_dates.csv')
L = {r['quantity']: float(r['value']) for r in tab('vla_tests.csv')}
fig = plt.figure(figsize=(12.4, 8.95), dpi=125)
top = fig.add_gridspec(1, 3, left=.012, right=.988, top=.955, bottom=.475, wspace=.05, width_ratios=[1, 1, 1.02])
low = fig.add_gridspec(1, 4, left=.012, right=.988, top=.36, bottom=.012, wspace=.05)

a = fig.add_subplot(top[0]); z, ext = grid(tab('lofar_stack.csv'), 'V_mJy_per_beam'); show(a, -z, ext, .36, 'gray_r', -.2)
mark(a, 0, 0, 5, 11, LOF); bar(a, ext, 20); a.set_title('LOFAR, 144 MHz: circular polarisation', fontsize=13.5, weight='bold', loc='left')
a = fig.add_subplot(top[1]); z, ext = grid(S, 'mJy_per_beam'); show(a, z, ext, .36, 'gray_r', -.2)
mark(a, 0, 0, 2.5, 5.5, VLA); bar(a, ext, 10); a.set_title('VLA, 3 GHz: four dates added', fontsize=13.5, weight='bold', loc='left')

a = fig.add_subplot(top[2]); t = np.linspace(2009.8, 2026.4, 400); p = np.array([track.offset(x) for x in t])
a.plot(p[:, 0], p[:, 1], '-', color=PATH, lw=1.6)
for y in (2010, 2015, 2020, 2025):
    e, n = track.offset(y); a.plot(e, n, 'o', ms=4.5, color=PATH); a.text(e - .28, n + (-.05 if y > 2010 else .1), str(y), fontsize=12, color=MUT, va='top')
for r in V:
    if float(r['flux_mJy']) < 3 * float(r['error_mJy']): continue
    e, n = track.offset(float(r['year'])); x, y = e + float(r['peak_minus_dwarf_east_arcsec']), n + float(r['peak_minus_dwarf_north_arcsec'])
    s = np.hypot(.5 * 2.6 * float(r['error_mJy']) / float(r['nearest_peak_mJy']), .25)
    a.plot([x, e], [y, n], ':', color=VLA, lw=1.3); a.plot(e, n, 'x', ms=7, mew=1.8, color=VLA)
    a.errorbar(x, y, xerr=s, yerr=s, fmt='o', ms=8, mec='white', mew=.8, color=VLA, elinewidth=1.4); a.text(x + s + .1, y, 'VLA ' + r['date'][:4], fontsize=12.5, color=VLA, ha='right', va='center', weight='bold')
e, n = track.offset(2023.2); x, y = e + L['lofar_minus_dwarf_east_arcsec'], n + L['lofar_minus_dwarf_north_arcsec']
a.errorbar(x, y, xerr=L['lofar_error_east_arcsec'], yerr=L['lofar_error_north_arcsec'], fmt='s', ms=8, mec='white', mew=.8, color=LOF, elinewidth=1.4); a.text(x - .62, y + .02, 'LOFAR 2023', fontsize=12.5, color=LOF, va='center', weight='bold')
a.set_xlim(5.0, -2.4); a.set_ylim(-2.9, 4.3); a.set_aspect('equal'); a.set_xticks([]); a.set_yticks([]); bar(a, (5.0, -2.4, -2.9, 4.3), 1)
a.text(-2.25, 3.75, 'x: expected place', color=VLA, ha='right', fontsize=12, va='top'); a.set_title('Radio positions on the path of the pair', fontsize=13.5, weight='bold', loc='left')

for i, r in enumerate(V):
    a = fig.add_subplot(low[i]); z, ext = grid(F, 'mJy_' + r['date'][:4]); show(a, z, ext, .75, 'gray_r', -.42)
    e, n = track.offset(float(r['year'])); e0, n0 = track.offset(2021.7); mark(a, e - e0, n - n0, 2.1, 4.6, VLA)
    f, s = float(r['flux_mJy']), float(r['error_mJy']); a.set_title('%s' % r['date'][:4], fontsize=13.5, weight='bold', loc='left')
    a.set_title(('%.2f ± %.2f mJy' % (f, s)) if f > 3 * s else 'not seen', fontsize=13, loc='right', color=INK if f > 3 * s else MUT)
    if i == 0: bar(a, ext, 5)
fig.text(.012, .418, 'VLA, 3 GHz, date by date: the same patch of sky; the cross marks the expected place of the pair', fontsize=13.5, weight='bold')
fig.savefig(sys.argv[1] + '.png'); Image.open(sys.argv[1] + '.png').convert('RGB').save(sys.argv[1], quality=88, method=6); os.replace(sys.argv[1] + '.png', os.path.join(os.environ.get('FIG_PNG_DIR', tempfile.gettempdir()), 'figure_check.png'))
