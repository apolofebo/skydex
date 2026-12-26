"""Draws the figure from the tables here (needs numpy, matplotlib, Pillow).   usage: python3 make_figure.py figure.webp"""
import csv, os, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
P, T0, REST = 0.10959361, 2700.0074, 4.75     # orbit (days), deeper minimum, quiet light of the star in TESS (e-/s)
INK, SEC, GRID, BLUE, ORANGE, GREEN = '#191919', '#666666', '#e7e7e7', '#257de0', '#f47230', '#1f9e6e'
plt.rcParams.update({'font.size': 25, 'font.family': 'DejaVu Sans', 'axes.edgecolor': SEC, 'axes.labelcolor': SEC, 'xtick.color': SEC, 'ytick.color': SEC,
                     'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': 1.2})
def fold(t, y, e, n):
    ph = ((t - T0) / P) % 1; k = (ph * n + .5).astype(int) % n; x, m, s = [], [], []
    for i in range(n):
        q = k == i; w = 1 / e[q] ** 2; mean = (y[q] * w).sum() / w.sum(); x.append(i / n); m.append(mean); s.append(max(w.sum() ** -.5, y[q].std() / q.sum() ** .5))
    x, m, s = map(np.array, (x, m, s)); xx = np.concatenate([x - 1, x, x + 1]); k = (xx > -.27) & (xx < 1.27); return xx[k], 100 * np.tile(m, 3)[k], 100 * np.tile(s, 3)[k]
a = lambda rows, c: np.array([float(r[c]) for r in rows])
fig = plt.figure(figsize=(10, 13.4), dpi=100); top = fig.add_axes([.135, .555, .845, .375]); low = fig.add_axes([.135, .085, .845, .345])
Q = rd('tess_folded.csv'); x = a(Q, 'orbit_phase'); x = np.concatenate([x - 1, x, x + 1]); k = (x > -.27) & (x < 1.27); x = x[k]; m, s = [100 / REST * np.tile(a(Q, c), 3)[k] for c in ('light_minus_mean_e_per_s', 'err')]
for v in (0, .5, 1): top.axvline(v, color=GRID, lw=2, zorder=0)
top.axhline(0, color=GRID, lw=2, zorder=0); top.plot(x, m, '-', color=BLUE, lw=2, zorder=2); top.errorbar(x, m, s, fmt='o', ms=9, color=BLUE, elinewidth=2, zorder=3, mec='white')
G = [r for r in rd('gaia_epochs.csv') if r['star'] == 'star' and r['band'] == 'G']; f = a(G, 'flux_e_per_s'); x, m, s = fold(a(G, 'bjd_tdb_minus_2457000'), f / np.median(f) - 1, np.hypot(a(G, 'err') / np.median(f), .05), 10)
top.errorbar(x, m, s, fmt='s', ms=12, color=ORANGE, elinewidth=2.5, zorder=4, mec='white')
A = rd('atlas.csv'); t, mj, fx, er = a(A, 'bjd_tdb_minus_2457000'), a(A, 'mjd_mid_utc'), a(A, 'flux_g20'), a(A, 'err'); fl = np.array([r['filter'] for r in A]); calm = ((mj < 59920) | (mj > 59970)) & (er < .9) & (a(A, 'fwhm_arcsec') < 8)
rest = {c: np.median(fx[calm & (fl == c)]) for c in 'oc'}; r0 = np.array([rest[c] for c in fl]); z, ez = fx / r0 - 1, np.hypot(er / r0, .1); k = calm & (abs(z) < 4 * ez); x, m, s = fold(t[k], z[k], ez[k], 10)
top.errorbar(x, m, s, fmt='^', ms=14, color=GREEN, elinewidth=2.5, zorder=5, mec='white')
top.set_xlim(-.27, 1.27); top.set_ylim(-24, 33); top.set_xticks([0, .5, 1]); top.set_xticklabels(['0', '½', '1 orbit\n(2.63 hours)']); top.set_ylabel('Change in brightness (%)')
top.set_title('Three telescopes, one clock', loc='left', fontsize=29, weight='bold', pad=14)
for i, (n, c, mk) in enumerate((('TESS', BLUE, 'o'), ('Gaia', ORANGE, 's'), ('ATLAS', GREEN, '^'))): top.plot([-.2 + .5 * i], [28.5], mk, color=c, ms=14); top.text(-.16 + .5 * i, 28.5, n, va='center', weight='bold')
B = [r for r in rd('tess_outbursts.csv') if r['sector'] == '97']; tb = a(B, 'bjd_tdb_minus_2457000') - 3941.0; up = 1 + a(B, 'light_above_rest_e_per_s') / REST; k = tb < 5.1
low.plot(tb[k], up[k], '-', color=BLUE, lw=5, zorder=3)
N = {}
for i in np.where((mj > 59916) & (mj < 59954))[0]: N.setdefault((int(mj[i] + .3), fl[i]), []).append((mj[i], fx[i] / r0[i], er[i] / r0[i]))
v = np.array(sorted([(np.mean([q[0] for q in w]), np.median([q[1] for q in w]), min(q[2] for q in w), key[1] == 'c') for key, w in N.items()])); d = v[:, 0] - 59921.6
low.plot(d, v[:, 1], '-', color=GREEN, lw=1.5, alpha=.5, zorder=2); 
for c, face in ((0, GREEN), (1, 'white')): k = v[:, 3] == c; low.errorbar(d[k], v[k, 1], v[k, 2], fmt='^', ms=14, color=GREEN, elinewidth=2.5, zorder=4, mfc=face, mec=GREEN, mew=2.5)
low.plot([19.3], [27], '^', ms=14, color=GREEN, mec=GREEN, mew=2.5); low.text(20.3, 27, 'orange filter', color=SEC, va='center'); low.plot([19.3], [19], '^', ms=14, mfc='white', mec=GREEN, mew=2.5); low.text(20.3, 19, 'cyan filter', color=SEC, va='center')
low.axhline(1, color=SEC, lw=1.5, ls=(0, (4, 4)), zorder=1); low.set_yscale('log'); low.set_yticks([1, 3, 10, 30]); low.set_yticklabels(['1', '3', '10', '30']); low.minorticks_off(); low.set_ylim(.7, 60); low.set_xlim(-6, 32); low.set_xticks([0, 7, 14, 21, 28])
low.set_ylabel('Times brighter than at rest'); low.set_xlabel('Days since the rise'); low.set_title('Two of its outbursts', loc='left', fontsize=29, weight='bold', pad=14)
low.text(31.8, 42, 'ATLAS, Dec 2022', weight='bold', va='center', ha='right'); low.text(5.4, 2.9, 'TESS,\nSep 2025', weight='bold', va='center'); low.text(21.6, 9.2, 'flares again', color=SEC, va='center')
fig.canvas.draw(); Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3]).save(sys.argv[1], quality=86, method=6)
