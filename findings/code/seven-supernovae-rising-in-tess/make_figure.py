"""Draws the figure from the tables in this folder (needs numpy, matplotlib, pillow). Usage: python3 make_figure.py OUT.webp
Second telescope in microjansky; TESS is multiplied by one factor per supernova so that both agree where they overlap."""
import csv, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

D = os.path.dirname(os.path.abspath(__file__))
def tab(n): return list(csv.DictReader(open(os.path.join(D, n))))
def col(r, *k): return [np.array([float(x[c]) for x in r]) for c in k]
def bins(t, f, e, w):                                     # means in steps of w days; error from the scatter in the step or the table's error
    k = np.floor(t / w); o = []
    for x in np.unique(k):
        m = k == x
        if m.sum() > 1: o.append((t[m].mean(), f[m].mean(), max(f[m].std() / m.sum() ** .5, np.median(e[m]) / m.sum() ** .5)))
    return np.array(o).T


UJY = 10 ** (-.4 * (25 - 23.9)); gaia = lambda g: 3228.75e6 * 10 ** (-.4 * g)
ink, soft = '#191919', '#5c5c5c'; TESS, ORANGE, CYAN, GAIA = '#257de0', '#f47230', '#00b894', '#333333'
plt.rcParams.update({'font.size': 17, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#bbbbbb', 'xtick.color': soft, 'ytick.color': soft, 'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(10, 15.2), layout='constrained'); G = fig.add_gridspec(5, 2, height_ratios=[.36, 1.35, 1, 1, 1]); key = fig.add_subplot(G[0, :]); key.axis('off')
A = [fig.add_subplot(G[1, :])] + [fig.add_subplot(G[i, j]) for i in (2, 3, 4) for j in (0, 1)]


def base(p, name, sub, lo, hi, report, x0, x1, y0, y1):
    p.axhline(0, color='#cccccc', lw=1.1, zorder=0); p.grid(axis='y', color='#ececec', lw=.9); p.set_axisbelow(True)
    if lo is not None: p.axvspan(lo, hi, color='#d9d9d9', lw=0, zorder=0); p.axvline(0, color=soft, lw=1.3, ls='--', zorder=1)
    if report is not None: p.axvline(report, color=ink, lw=1.6, ls=':', zorder=1)
    p.set_xlim(x0, x1); p.set_ylim(y0, y1); p.set_title(name, loc='left', fontsize=18, fontweight='bold', color=ink, pad=26); p.text(0, 1.025, sub, transform=p.transAxes, ha='left', va='bottom', fontsize=14.5, color=soft)


def tess(p, t, f, e, ms=7, tied=False): p.errorbar(t, f, e, fmt='o', ms=ms - .5 * tied, color=TESS, mfc='white' if tied else TESS, mec=TESS if tied else 'white', mew=1.4 if tied else .7, elinewidth=1.2, zorder=3)     # tied: level taken from ATLAS
def other(p, t, f, e, c, m, ms=10): p.errorbar(t, f, e, fmt=m, ms=ms, color=c, mec='white', mew=1, elinewidth=1.6, zorder=4)


def factor(t, f, x, y, e, w=.5):
    """One factor TESS -> microjansky from the nights with both."""
    m = np.array([[f[abs(t - a) < w].mean() if (abs(t - a) < w).any() else np.nan, b, c] for a, b, c in zip(x, y, e)]); m = m[np.isfinite(m[:, 0])]
    s = np.hypot(m[:, 2], .05 * m[:, 1]); return (m[:, 0] * m[:, 1] / s ** 2).sum() / (m[:, 0] ** 2 / s ** 2).sum()


# AT 2026vfv
p, T0 = A[0], 4240.8; t, f, e = col(tab('at2026vfv_tess.csv'), 'btjd', 'flux_e_s', 'err_e_s')
n = [x for x in tab('at2026vfv_atlas.csv') if int(x['images']) >= 2 and float(x['err_zp25']) < 70 and x['filter'] == 'o' and 4238 < float(x['btjd']) < 4279]; q, y, z = col(n, 'btjd', 'flux_zp25', 'err_zp25'); y, z = (y - 22.3) * UJY, z * UJY
k = factor(t, f, q, y, z); base(p, 'AT 2026vfv: two peaks', 'no known class; second telescope: ATLAS', 4240.4 - T0, 4240.95 - T0, 4241.326 - T0, -6, 37.4, -24, 192)
p.axvspan(1.3, 3.1, color='#fdebc8', lw=0, zorder=0); p.axvspan(17, 23, color='#fdebc8', lw=0, zorder=0); g = t < 4262; tess(p, t[g] - T0, f[g] * k, e[g] * k, 8); tess(p, t[~g] - T0, f[~g] * k, e[~g] * k, 8, True); other(p, q - T0, y, z, ORANGE, 's', 11)
p.text(3.5, 128, 'first peak', ha='left', va='bottom', color=ink, fontsize=16); p.text(20, 170, 'second peak', ha='center', va='bottom', color=ink, fontsize=16)

# SN 2026icy: level of each later stretch of TESS from ATLAS
p, T0 = A[1], 4131.6; r = tab('sn2026icy_tess.csv'); t, f, e, s = col(r, 'btjd', 'flux_e_s', 'err_e_s', 'stretch'); q, y, z = col([x for x in tab('sn2026icy_atlas.csv') if x['filter'] == 'o'], 'btjd', 'flux_microjansky', 'err_microjansky')
R = [(f[(s == g) & (abs(t - a) < .25)].mean(), g, b, np.hypot(c, .03 * b + 5)) for a, b, c in zip(q, y, z) for g in range(4) if ((s == g) & (abs(t - a) < .25)).sum() > 2]
X = np.array([[v] + [g == i for i in (1, 2, 3)] for v, g, _, _ in R], float); w = 1 / np.array([x[3] for x in R]); c = np.linalg.lstsq(X * w[:, None], np.array([x[2] for x in R]) * w, rcond=None)[0]
base(p, 'SN 2026icy', 'Type Ic; ATLAS', 4131.2 - T0, 4132 - T0, 4132.861 - T0, -3.2, 12, -60, 640); f = f * c[0] + np.r_[0, c[1:]][s.astype(int)]
for g in range(4): tess(p, *(lambda b: (b[0] - T0, b[1], b[2] * 1))(bins(t[s == g], f[s == g], e[s == g] * c[0], .25)), ms=6, tied=g > 0)
other(p, q - T0, y, z, ORANGE, 's'); p.text(3.4, 235, 'plateau', ha='center', va='bottom', color=ink, fontsize=16)

# AT 2026ymf
p, T0 = A[2], 4259.8; t, f, e = col(tab('at2026ymf_tess.csv'), 'btjd', 'flux_e_s', 'err_e_s'); n = [x for x in tab('at2026ymf_atlas.csv') if int(x['images']) >= 2 and float(x['err_zp25']) < 70 and 4254 < float(x['btjd']) < 4300]
o = [x for x in n if x['filter'] == 'o']; q, y, z = col(o, 'btjd', 'flux_zp25', 'err_zp25'); k = factor(t, f, q, y * UJY, z * UJY); base(p, 'AT 2026ymf', 'no known class; ATLAS', 4259.2 - T0, 4260.5 - T0, 4262.089 - T0, -5, 34, -25, 300)
g = t < 4262; tess(p, t[g] - T0, f[g] * k, e[g] * k, 6); tess(p, t[~g] - T0, f[~g] * k, e[~g] * k, 6, True); other(p, q - T0, y * UJY, z * UJY, ORANGE, 's'); q, y, z = col([x for x in n if x['filter'] == 'c'], 'btjd', 'flux_zp25', 'err_zp25'); other(p, q - T0, y * UJY, z * UJY, CYAN, 'D', 9)

# SN 2019fmb: 2 e-/s added for the light already there
p, T0 = A[3], 1721.75; r = [x for x in tab('sn2019fmb_tess.csv') if x['stray_light'] == '0']; t, f, e = col(r, 'btjd', 'flux_e_s', 'err_e_s'); f = f + 2; q, g = col(tab('sn2019fmb_gaia.csv'), 'btjd_tcb', 'G'); m = (q > 1700) & (q < 1760); q, y = q[m], gaia(g[m])
k = y[:2].mean() / f[abs(t - q[:2].mean()) < .5].mean(); base(p, 'SN 2019fmb', 'Type IIn; Gaia and ZTF', 1720 - T0, 1723.5 - T0, None, -12, 26, -45, 570); tess(p, t - T0, f * k, e * k, 6); other(p, q - T0, y, y * .01, GAIA, '^', 13)
q, y, z = col([x for x in tab('sn2019fmb_ztf.csv') if x['filter'] == 'g'], 'jd_utc_minus_2457000', 'flux_microjansky', 'err_microjansky'); m = q > 1710; other(p, q[m] - T0, y[m], z[m], CYAN, 'v', 12)

# AT 2018jgq
p, T0 = A[4], 1438.65; t, f, e = bins(*col(tab('at2018jgq_tess.csv'), 'btjd', 'flux_e_s', 'err_e_s'), .5); q, g = col(tab('at2018jgq_gaia.csv'), 'btjd_tcb', 'G'); y = gaia(g)
k = y[0] / f[abs(t - q[0]) < .5].mean(); base(p, 'AT 2018jgq', 'no known class; Gaia', 1438 - T0, 1439 - T0, 1454.17 - T0, -2.5, 43, -25, 305); tess(p, t - T0, f * k, e * k, 6); other(p, q - T0, y, y * .02, GAIA, '^', 13)

# AT 2020tgp: days since the top
p, T0 = A[5], 2115.; t, f, e = bins(*col(tab('at2020tgp_tess.csv'), 'btjd', 'flux_e_s', 'err_e_s'), 1.); q, g = col(tab('at2020tgp_gaia.csv'), 'btjd_tcb', 'G'); m = q < 2150; q, y = q[m], gaia(g[m])
k = y[:2].mean() / f[abs(t - q[:2].mean()) < 1].mean(); base(p, 'AT 2020tgp', 'no known class; Gaia', None, None, 2101.583 - T0, -30, 38, -65, 850); tess(p, t - T0, f * k, e * k, 6); other(p, q - T0, y, y * .02, GAIA, '^', 13)

# SN 2024ox
p, T0 = A[6], 3302.8; t, f, e = bins(*col(tab('sn2024ox_tess.csv'), 'btjd', 'flux_e_s', 'err_e_s'), .5); q, y, z = col(tab('sn2024ox_atlas.csv'), 'btjd', 'flux_microjansky', 'err_microjansky'); m = q > 3300; k = 94.4 / f[abs(t - 3310.149) < .5].mean()
base(p, 'SN 2024ox', 'Type Iax; ATLAS', 3300.6 - T0, 3304.95 - T0, 3316.054 - T0, -9, 43, -28, 310); tess(p, t - T0, f * k, e * k, 6); other(p, q[m] - T0, y[m], z[m], ORANGE, 's')

fig.supylabel('brightness (microjansky)', color=soft, fontsize=17)
for p in (A[0], A[1], A[2], A[3], A[4], A[6]): p.set_xlabel({A[0]: 'days since first light', A[3]: 'days since the steepening'}.get(p, 'days since the start'), color=soft, fontsize=15.5)
A[5].set_xlabel('days since the top', color=soft, fontsize=15.5)
mk = lambda c, m, s, l: Line2D([], [], color=c, marker=m, ms=s, mec='white', ls='none', label=l)
key.legend(handles=[mk(TESS, 'o', 11, 'TESS'), Line2D([], [], color=TESS, marker='o', ms=9.5, mfc='white', mew=1.8, ls='none', label='TESS, level from ATLAS'), mk(ORANGE, 's', 12, 'ATLAS orange'), mk(CYAN, 'D', 11, 'ATLAS cyan'), mk(GAIA, '^', 14, 'Gaia'), mk(CYAN, 'v', 13, 'ZTF green'), Line2D([], [], color=ink, lw=1.8, ls=':', label='first report'), Patch(color='#d9d9d9', label='start, possible range')], loc='center', ncol=3, frameon=False, fontsize=16, labelcolor=ink, handletextpad=.4, columnspacing=1.6)
png = sys.argv[1] + '.png'; fig.savefig(png, dpi=100, facecolor='white')
from PIL import Image
Image.open(png).convert('RGB').save(sys.argv[1], 'WEBP', quality=86, method=6)
