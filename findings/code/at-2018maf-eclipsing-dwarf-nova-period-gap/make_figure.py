"""Draws the figure from the tables here (needs numpy, matplotlib, Pillow).  usage: python3 make_figure.py figure.webp"""
import csv, os, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__))
def rd(n):
    L = list(csv.DictReader(open(os.path.join(H, n)))); return {k: np.array([r[k] for r in L]) for k in L[0]}
INK, SEC, BLUE, ORANGE, BAND = '#191919', '#5c5c5c', '#257de0', '#f47230', '#d4d4d4'
plt.rcParams.update({'font.size': 25, 'font.family': 'DejaVu Sans', 'axes.edgecolor': SEC, 'axes.labelcolor': SEC, 'xtick.color': SEC, 'ytick.color': SEC,
                     'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': 1.2})
S = rd('tess_s85.csv'); t, f, tr, m = [S[k].astype(float) for k in ('bjd_tdb_minus_2457000', 'flux_e_per_s', 'running_median_outside_eclipses', 'minutes_from_mid_eclipse')]; on = S['used_for_eclipses'] == '1'
b = np.floor(t * 8).astype(int); c = [(t[b == k].mean(), np.median(f[b == k]), 1.25 * f[b == k].std() / (b == k).sum() ** .5) for k in np.unique(b) if (b == k).sum() > 20]; T, F, Er = np.array(c).T; peak = F.max(); print('peak e/s', peak)
fig = plt.figure(figsize=(10, 14), dpi=100); day = lambda x: x - 3614.5           # BTJD 3614.5 = 31 October 2024, 0 h UT
a = fig.add_axes([.145, .655, .84, .29]); a.axhline(0, color=SEC, lw=1); a.errorbar(day(T), 100 * F / peak, 100 * Er / peak, fmt='o', ms=6, color=BLUE, elinewidth=1.2, zorder=3)
Z = rd('ztf.csv'); z = Z['mjd_utc'].astype(float); k = (z > 60606) & (z < 60621); x, y, e, up = Z['bjd_tdb_minus_2457000'].astype(float)[k], Z['change_microjy'].astype(float)[k], Z['err'].astype(float)[k], None
U = 21.5                                                                         # microjansky per TESS e-/s, one factor for all ZTF points
a.errorbar(day(x), 100 * y / U / peak, 100 * e / U / peak, fmt='s', ms=11, color=ORANGE, mec='white', mew=1.5, elinewidth=3, zorder=5)
a.set_xlim(-3.2, 7.6); a.set_ylim(-9, 116); a.set_xticks([-2, 1, 4, 7]); a.set_xticklabels(['29 Oct', '1 Nov', '4 Nov', '7 Nov']); a.set_yticks([0, 50, 100]); a.set_ylabel('% of peak')
a.plot([4.6], [92], 'o', ms=10, color=BLUE); a.text(5.0, 92, 'TESS', weight='bold', va='center'); a.plot([4.6], [76], 's', ms=12, color=ORANGE); a.text(5.0, 76, 'ZTF', weight='bold', va='center')
a.set_title('The outburst of 2024', loc='left', fontsize=28, weight='bold', pad=10)
def panel(y0, h): g = fig.add_axes([.145, y0, .84, h]); g.axhline(0, color=SEC, lw=1); g.axvline(0, color=SEC, lw=1, ls=':'); g.set_xlim(-90, 90); g.set_xticks([-60, -30, 0, 30, 60]); return g
r = f - tr; s = 1.4826 * np.median(abs(r[on] - np.median(r[on]))); r = np.clip(r, -5 * s, 4 * s); n = 48; w = 174.895 / n; i = np.floor((m + 87.4475) / w).astype(int); X = (np.arange(n) + .5) * w - 87.4475
M = np.array([r[on & (i == q)].mean() for q in range(n)]); Es = np.array([s / (on & (i == q)).sum() ** .5 for q in range(n)]); zero = np.median(M); M = M - zero
g = panel(.355, .205); g.plot(X, 100 * M / peak, '-', color=BLUE, lw=2); g.errorbar(X, 100 * M / peak, 100 * Es / peak, fmt='o', ms=7, color=BLUE, elinewidth=2); g.set_xticklabels([]); g.set_ylabel('% of peak'); g.set_yticks([-10, -5, 0, 5])
g.set_title('TESS, folded on the orbit: in outburst', loc='left', fontsize=26, weight='bold', pad=10)
Q = rd('tess_quiet_folded.csv'); x, y, e, lo, hi = [Q[k].astype(float) for k in ('minutes_from_mid_eclipse', 'change_e_per_s', 'err', 'eight_empty_places_lowest', 'eight_empty_places_highest')]
g = panel(.09, .205); g.fill_between(x, 100 * lo / peak, 100 * hi / peak, color=BAND, lw=0); g.plot(x, 100 * y / peak, '-', color=BLUE, lw=2); g.errorbar(x, 100 * y / peak, 100 * e / peak, fmt='o', ms=7, color=BLUE, elinewidth=2); g.set_ylabel('% of peak'); g.set_yticks([-1, -.5, 0, .5]); g.set_yticklabels(['\u22121', '\u22120.5', '0', '0.5'])
g.set_title('Same clock, quiet days of 2021 to 2024', loc='left', fontsize=26, weight='bold', pad=10); g.text(88, -1.13, 'grey: 8 empty places', fontsize=22, color=SEC, ha='right'); g.set_xlabel('Minutes from mid-eclipse', color=SEC)
fig.canvas.draw(); Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3]).save(sys.argv[1], quality=88, method=6)
