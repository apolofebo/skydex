"""Draws the figure from the tables here (needs numpy, matplotlib, Pillow).
Picture of the field: 45 arcsec cutout, https://www.legacysurvey.org/viewer/jpeg-cutout?ra=271.40189&dec=62.08626&layer=ls-dr9&pixscale=0.262&size=172
usage: python3 make_figure.py ls.jpg figure.webp"""
import csv, os, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
INK, SEC, GRID, BLUE, ORANGE = '#191919', '#666666', '#e7e7e7', '#257de0', '#f47230'
plt.rcParams.update({'font.size': 25, 'font.family': 'DejaVu Sans', 'axes.edgecolor': SEC, 'axes.labelcolor': SEC, 'xtick.color': SEC,
                     'ytick.color': SEC, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': 1.2})
L = rd('tess_3h.csv'); t = np.array([float(r['bjd_tdb_minus_2457000']) for r in L]); f = np.array([float(r['flux_e_per_s']) for r in L]); e = np.array([float(r['err']) for r in L])
peak = f.max(); print('peak e/s', peak)
UJY = 17.6                                   # microjansky per TESS e-/s for a blue disc, rough
day = lambda x: x - 3341.5                   # BTJD 3341.5 = 2024-02-01.0
fig = plt.figure(figsize=(10, 13.4), dpi=100)
a = fig.add_axes([.135, .56, .845, .385])
a.axhline(0, color=SEC, lw=1); a.errorbar(day(t), 100 * f / peak, 100 * e / peak, fmt='o', ms=5.5, color=BLUE, elinewidth=1.2, zorder=3)
A = {}
for r in rd('atlas.csv'):
    m = float(r['mjd_mid_utc'])
    if m < 60372: A.setdefault(int(m), []).append((m, float(r['flux_microjy']), float(r['err'])))
for k, v in A.items():
    v = np.array(v); w = 1 / v[:, 2]**2; y = (v[:, 1] * w).sum() / w.sum() / UJY; s = w.sum()**-.5 / UJY
    a.errorbar(v[:, 0].mean() - 60341, 100 * y / peak, 100 * s / peak, fmt='s', ms=9, color=ORANGE, elinewidth=3, zorder=5)
a.set_xlim(-2, 32.3); a.set_ylim(-9, 108); a.set_xticks([0, 7, 14, 21, 28]); a.set_xticklabels(['1 Feb', '8 Feb', '15 Feb', '22 Feb', '29 Feb']); a.set_ylabel('Brightness (% of peak)')
a.text(8.9, 78, 'TESS', color=INK, weight='bold'); a.plot([8.2], [81], 'o', ms=9, color=BLUE); a.text(8.9, 67, 'ATLAS', color=INK, weight='bold'); a.plot([8.2], [70], 's', ms=11, color=ORANGE)
a.set_title('The outburst of February 2024', loc='left', fontsize=28, weight='bold', pad=14)
im = np.asarray(Image.open(sys.argv[1]).crop((36, 36, 136, 136)).resize((400, 400), Image.BICUBIC)).astype(float); im = np.clip((im - 18) * 1.9, 0, 255).astype('uint8'); n = 100   # inner 26 arcsec, contrast raised
b = fig.add_axes([.61, .662, .372, .278]); b.imshow(im, extent=(-.5, 99.5, 99.5, -.5)); c = (n - 1) / 2; b.set_xticks([]); b.set_yticks([])
b.add_patch(plt.Circle((c, c), 9, fill=False, ec='white', lw=3)); b.text(c, c - 15, 'the star, quiet', color='white', ha='center', fontsize=23, weight='bold')
b.plot([5, 5 + 5 / .262], [n - 6] * 2, color='white', lw=4); b.text(5, n - 9, '5 arcsec', color='white', fontsize=21)
[s.set_visible(False) for s in b.spines.values()]
F = rd('folded.csv')
for x0, d, ti, sub, tk in ((.135, '4-8 Feb', '4 to 8 February', 'dip and humps', None), (.615, '20-26 Feb', '20 to 26 February', 'the dip alone', None)):
    g = fig.add_axes([x0, .085, .365, .345]); q = [r for r in F if r['dates'] == d]; c_ = lambda k: np.array([float(r[k]) for r in q])
    x = c_('minutes_from_mid_eclipse'); g.fill_between(x, 100 * c_('empty_places_5pct') / peak, 100 * c_('empty_places_95pct') / peak, color='#d4d4d4', lw=0)
    g.axhline(0, color=SEC, lw=1); y = 100 * c_('change_e_per_s') / peak; g.plot(x, y, '-', color=BLUE, lw=2); g.errorbar(x, y, 100 * c_('err') / peak, fmt='o', ms=8, color=BLUE, elinewidth=2)
    g.set_xlim(-43, 43); g.set_xticks([-30, 0, 30]); g.set_title(ti + '\n' + sub, loc='left', fontsize=25, weight='bold')
    if x0 < .3: g.set_ylabel('Change (% of peak)')
    k = 1.09 * y.min(); g.set_ylim(k, None)
    print(d, y.min(), y.max())
fig.text(.56, .038, 'Minutes from mid-eclipse', ha='center', color=SEC); fig.text(.56, .010, 'grey band: 24 empty places nearby', ha='center', fontsize=22, color=SEC)
fig.canvas.draw(); Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3]).save(sys.argv[2], quality=88, method=6)
