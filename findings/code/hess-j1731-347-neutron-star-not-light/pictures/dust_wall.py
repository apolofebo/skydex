"""Animation: stars in thin slices of distance. North-west of the remnant they run out behind a dust cloud at about 2 kiloparsecs.

usage: python dust_wall.py DATA_DIR OUT_DIR
stars.csv: Gaia DR4 stars with parallax over error above 6 (offset corrected); darkness.csv: total dust (A_V, from the VVV infrared survey), 0.5 arcmin cells; regions.json: the regions of Doroshenko et al. (2017)
"""
import io, json, sys
import numpy as np
from style import mpl, fig_to_image, BG, INK, DIM, RULE, BLUE, ORANGE

data, out = sys.argv[1], sys.argv[2]; plt = mpl()
x, y, d, reg = np.loadtxt(f'{data}/stars.csv', delimiter=',', skiprows=1).T; A = np.loadtxt(f'{data}/darkness.csv', delimiter=','); P = {int(k): np.array(v) for k, v in json.load(open(f'{data}/regions.json')).items()}
WEST, EAST, AW, AE = (14, 19, 20), (3, 4, 12, 16, 17, 18), 129.25, 199.75        # regions and their areas in square arcmin
g = np.arange(-20, 20.01, .5); A = np.where((A < 0) | (np.hypot(*np.meshgrid(g, g)) > 19.4), np.nan, A)
c = np.arange(1.1, 3.01, 0.05); H = 0.15
dens = lambda r, a: np.array([(np.isin(reg, r) & (abs(d - q) < H)).sum() for q in c]) / a / (2 * H) * 0.1
w, e = dens(WEST, AW), dens(EAST, AE); sw, se = np.sqrt(w * AW * 2 * H / .1) / AW / (2 * H) * .1, np.sqrt(e * AE * 2 * H / .1) / AE / (2 * H) * .1


def draw(q):
    fig = plt.figure(figsize=(9, 5.5), dpi=100); a = fig.add_axes([0.02, 0.03, 0.50, 0.80]); b = fig.add_axes([0.60, 0.13, 0.375, 0.56])
    fig.text(0.02, 0.945, 'A dust cloud at about 2 kiloparsecs hides the stars behind it', fontsize=18, fontweight=600, va='center')
    fig.text(0.02, 0.885, "The remnant's X-rays are dimmed by that cloud, so it cannot lie clearly in front of it", fontsize=12.5, color=DIM, va='center')
    a.imshow(A, origin='lower', extent=(-20.25, 20.25, -20.25, 20.25), cmap=matplotlib.colors.LinearSegmentedColormap.from_list('d', ['#211e14', '#5d4a2c', '#b08a52']), vmin=7, vmax=26, interpolation='bilinear')
    for k, p in P.items():
        if abs(p).max() > 21: continue
        p = np.vstack([p, p[:1]]); a.plot(p[:, 0], p[:, 1], color=ORANGE if k in WEST else BLUE if k in EAST else '#6b675a', lw=1.6 if k in WEST + EAST else .8, zorder=2 + (k in EAST) + 2 * (k in WEST))
    m = abs(d - q) < H; a.scatter(x[m], y[m], s=13, color=INK, lw=0, zorder=6); a.set(xlim=(20, -20), ylim=(-20, 20)); a.axis('off')
    a.text(19.5, 18.3, f'stars at {q:.1f} kiloparsecs', fontsize=14, fontweight=600); a.text(-19.7, -19.5, 'brown: more dust', fontsize=11.5, color=DIM, ha='right'); a.text(19.5, -19.5, '40 arcmin wide', fontsize=11.5, color=DIM)
    for v, s, col, t in ((e, se, BLUE, 'east'), (w, sw, ORANGE, 'north-west')): b.fill_between(c, v - s, v + s, color=col, alpha=.22, lw=0); b.plot(c, v, color=col, lw=2.2, label=t)
    b.axvspan(1.80, 2.11, color=INK, alpha=.09, lw=0); b.text(1.955, b.get_ylim()[1] * 1.01, 'cloud', fontsize=11.5, color=DIM, ha='center', va='bottom')
    b.axvline(q, color=INK, lw=1.2, ls=(0, (4, 3))); b.set(xlim=(1.1, 3.0), xlabel='distance (kiloparsecs)'); b.set_ylim(0, None); b.grid(True, axis='y'); b.tick_params(length=0)
    fig.text(0.60, 0.785, 'Stars per square arcminute, per 0.1 kpc', fontsize=12.5); b.legend(loc='upper right', fontsize=12, labelcolor=DIM, handlelength=1.4, borderaxespad=0.1)
    im = fig_to_image(fig); plt.close(fig); return im


import matplotlib
q = np.arange(1.2, 2.81, 0.2); fr = [draw(2.4)] + [draw(v) for v in q]; ms = [1800] + [600] * (len(q) - 1) + [1700]
for s in (80, 70, 60, 50, 40, 30):
    B = io.BytesIO(); fr[0].save(B, 'WEBP', save_all=True, append_images=fr[1:], duration=ms, loop=0, quality=s, method=4, minimize_size=True)
    if B.tell() <= 148_000: break
open(f'{out}/dust-wall.webp', 'wb').write(B.getvalue()); print('dust-wall.webp', fr[0].size, len(fr), 'frames', f'q{s} {B.tell() / 1000:.0f} kB')
