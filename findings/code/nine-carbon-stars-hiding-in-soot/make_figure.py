"""Draws figure.webp from lightcurves.csv and stars.csv (needs matplotlib and Pillow). python3 make_figure.py OUT.webp
Every curve is shown as magnitudes below the star's usual level. SkyMapper and ZTF are shifted, filter by filter,
so that they agree with Gaia on the dates on which Gaia saw the star near its brightest."""
import sys, io, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from statistics import median
import measure as M
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

T = {'J0112': 'J0112, Small Cloud', 'J0553': 'J0553, Large Cloud', 'J1741': 'J1741', 'C2479': 'C* 2479', 'CGCS4435': 'CGCS 4435', 'J0054': 'J0054, Small Cloud', 'J0823': 'J0823', 'J1816': 'J1816', 'J0633': 'J0633'}
C = {'Gaia': '#111111', 'SkyMapper': '#d95f02', 'ZTF': '#c2185b', 'NEOWISE': '#1f78b4'}
plt.rcParams.update({'font.size': 17, 'axes.spines.top': False, 'axes.spines.right': False})
f, ax = plt.subplots(5, 2, figsize=(10, 17.6), sharex=True); F = {r['star']: r for r in M.rd('fades.csv')}
for a, s in zip(ax.flat, M.STARS):
    k = s['star']; g = M.LC[k, 'Gaia', 'G']; N = float(F[k]['usual_g']); tmin, tmax = g[0][0] - 95, g[-1][0] + 10
    for sv, bands in (('ZTF', 'r' if (k, 'ZTF', 'r') in M.LC else 'g'), ('SkyMapper', 'riz' if k != 'C2479' else 'gr')):
        for b in bands:
            c = M.LC.get((k, sv, b))
            if not c: continue
            o = [(M.at(g, t) - N, m - M.at(g, t)) for t, m in c if tmin <= t <= tmax]
            z = median(q for x, q in o if x <= min(o)[0] + .35) + N if o else min(m for t, m in c)
            a.plot([M.year(t) for t, m in c], [m - z for t, m in c], '.' if sv == 'ZTF' else 's', color=C[sv], ms=(7 if k == 'J1816' else 4) if sv == 'ZTF' else 9, mfc=C[sv] if sv == 'ZTF' else 'none', mew=2 if sv != 'ZTF' else 0, zorder=2 if sv == 'ZTF' else 4)
    if k in ('J0112', 'J0553', 'J0054', 'J0823'):
        c = M.LC[k, 'NEOWISE', 'W1']; n = median(m for t, m in c if M.year(t) <= float(s['usual_to'])); a.plot([M.year(t) for t, m in c], [m - n for t, m in c], '^-', color=C['NEOWISE'], ms=8, lw=1.3, zorder=1)
    a.plot([M.year(t) for t, m in g], [m - N for t, m in g], 'o-', color=C['Gaia'], ms=5, lw=1.3, zorder=3)
    a.axhline(0, color='0.75', lw=1, zorder=0); lo, hi = a.get_ylim(); a.set_ylim(max(hi, 1.9) + .1, min(lo, -.7)); a.set_xlim(2014, 2026); a.set_xticks([2014, 2018, 2022, 2026]); a.set_title(T[k], fontsize=20, fontweight='bold', loc='left'); a.tick_params(labelsize=17)
f.supylabel('Magnitudes below the usual level', fontsize=20, x=.012)
L = [plt.Line2D([], [], color=C['Gaia'], marker='o', ms=8, label='Gaia'), plt.Line2D([], [], color=C['SkyMapper'], marker='s', mfc='none', mew=2, ls='', ms=10, label='SkyMapper'), plt.Line2D([], [], color=C['ZTF'], marker='o', ls='', ms=7, label='ZTF'), plt.Line2D([], [], color=C['NEOWISE'], marker='^', ms=9, label='NEOWISE (infrared)')]
e = ax.flat[9]; e.axis('off'); e.legend(handles=L, loc='center', fontsize=20, frameon=False); ax.flat[7].tick_params(labelbottom=True); f.tight_layout(rect=(.025, 0, 1, 1))
b = io.BytesIO(); f.savefig(b, dpi=100); from PIL import Image; im = Image.open(b).convert('RGB'); im.save(sys.argv[1], 'WEBP', quality=82, method=6); print(im.size, os.path.getsize(sys.argv[1]))
