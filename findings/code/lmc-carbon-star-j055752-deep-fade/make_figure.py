"""Draws figure.webp from the tables here (needs numpy, matplotlib, Pillow). python3 make_figure.py OUT.webp"""
import sys, io, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, measure as M
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

R = {r['what']: r['value'] for r in M.measure()}; Y = M.year; LC = M.LC
C = {'G': '#111111', 'I': '#7b3294', 'Ks': '#d7301f', 'W1': '#1f78b4', 'i': '#e08214'}
plt.rcParams.update({'font.size': 18, 'axes.spines.top': False, 'axes.spines.right': False})
f = plt.figure(figsize=(10, 17.4)); G = f.add_gridspec(3, 3, height_ratios=[1.35, .82, 1.12], hspace=.36, wspace=.06, left=.105, right=.985, top=.962, bottom=.055)
a = f.add_subplot(G[0, :]); us = float(R['Gaia G usual']); k0 = float(R['Ks usual, 2MASS and DENIS']); w0 = float(R['NEOWISE W1 usual']); i0 = float(R['OGLE-IV I from August 2011'])
c = LC['OGLE-IV', 'I']; a.plot([Y(t) for t, m in c], [m - i0 for t, m in c], '.', color=C['I'], ms=7); c = LC['NEOWISE', 'W1']; a.plot([Y(t) for t, m in c], [m - w0 for t, m in c], '^-', color=C['W1'], ms=9, lw=1.2)
a.plot(2010.5, float(R['AllWISE 2010 W1, below usual']), '^', color=C['W1'], ms=9); c = LC['VISTA', 'Ks']; a.plot([Y(t) for t, m in c if t > 58000], [m - k0 for t, m in c if t > 58000], 'D', color=C['Ks'], ms=8, mfc='none', mew=2)
c = LC['Gaia', 'G']; a.plot([Y(t) for t, m in c], [m - us for t, m in c], 'o-', color=C['G'], ms=6, lw=1.4)
a.annotate('', xy=(2018.12, 4.85), xytext=(2018.12, 4.1), arrowprops=dict(arrowstyle='-|>', color=C['i'], lw=3)); a.plot([2017.75, 2018.5], [4.1, 4.1], color=C['i'], lw=3)
a.axhline(0, color='0.75', lw=1, zorder=0); a.set_ylim(6, -.9); a.set_xlim(2009.6, 2024.8); a.set_xticks(range(2010, 2025, 2)); a.set_ylabel('Magnitudes below the usual level', fontsize=19); a.set_title('Two fades in eight years', loc='left', fontsize=22, fontweight='bold')
for x, y, s, k in ((2010.9, 2.3, 'OGLE-IV, red light', 'I'), (2012.7, 1.35, 'WISE and NEOWISE,\n3.4 µm', 'W1'), (2013.5, 5.3, 'Gaia, visible light', 'G'), (2018.75, 2.0, 'VISTA, 2.1 µm', 'Ks'), (2018.75, 4.25, 'SkyMapper: gone from the\nimage, below this line', 'i')): a.text(x, y, s, color=C[k], fontsize=18, va='center')
P = {}
for r in csv.reader(open(os.path.join(M.H, 'cutouts.csv'))):
    if r[0] != 'date': P.setdefault(r[0], []).append([int(v) for v in r[2].split()])
for n, (d, t) in enumerate((('2014-12-18', 'December 2014'), ('2018-02-14', '14 February 2018'), ('2019-09-12', 'September 2019'))):
    b = f.add_subplot(G[1, n]); b.imshow(np.array(P[d]), origin='lower', cmap='gray_r', vmin=-15, vmax=160, interpolation='nearest'); b.plot(35, 15, 'o', mfc='none', mec=C['i'], ms=42, mew=3); b.set_xticks([]); b.set_yticks([]); b.set_title(t, fontsize=18); [s.set_visible(True) for s in b.spines.values()]
    if n == 0: b.plot([5, 25], [5, 5], 'k', lw=4); b.text(15, 7.5, '10 arcsec', ha='center', fontsize=15)
f.text(.105, .5975, 'SkyMapper, near-infrared (i) images', fontsize=22, fontweight='bold')
a = f.add_subplot(G[2, :]); x = [M.SOOT[b] for b in ('G', 'J', 'Ks', 'W1', 'W2')]; y = [float(R[f'early March 2018, fade in {b}']) for b in ('G', 'J', 'Ks', 'W1', 'W2')]; u = np.linspace(.62, 5, 200); a.plot(u, y[1] * M.SOOT['J'] / u, '--', color='0.5', lw=2.5); a.plot(x, y, 'o', color=C['Ks'], ms=15)
for p, q, s, dx, dy in zip(x, y, ('Gaia', 'VISTA J', 'VISTA Ks', 'NEOWISE 3.4 µm', 'NEOWISE 4.6 µm'), (-.02, .1, .1, -.01, -.01), (-.62, .38, .38, -.62, -.55)): a.text(p + dx, q + dy, s, fontsize=18, va='center', ha='left' if dx > 0 else 'center' if p < 4 else 'right')
a.text(1.02, 6.05, 'fine soot in front of the star (scaled to J)', color='0.4', fontsize=18); a.set_xlim(.3, 5); a.set_xticks([1, 2, 3, 4, 5]); a.set_ylim(-.6, 7); a.set_xlabel('Wavelength (µm)', fontsize=19); a.set_ylabel('Fade (mag)', fontsize=19); a.set_title('Early March 2018: the redder, the shallower', loc='left', fontsize=22, fontweight='bold')
b = io.BytesIO(); f.savefig(b, dpi=100); from PIL import Image; im = Image.open(b).convert('RGB'); im.save(sys.argv[1], 'WEBP', quality=82, method=6); print(im.size, os.path.getsize(sys.argv[1]))
