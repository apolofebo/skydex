"""Why the star looked so light, in one short loop: the dust slides from the published place to where the star's own glow
says it is, then the soft light that only one camera sees is left out. The mass curve follows.

usage: python animate.py DATA_DIR OUT_DIR
DATA_DIR/animation.json: measured glow, predicted glow for a series of positions of the sliding dust, mass curves (posterior densities)
DATA_DIR/numbers.json: telescope comparison and reference masses
Mass curves were fitted at each of the nine dust positions shown; only the two steps that drop the disputed light are blended.
"""
import io, json, sys
import numpy as np
from PIL import Image
from telescopes import panel
from style import mpl, fig_to_image, BG, INK, DIM, RULE, BLUE, ORANGE, AQUA, GREY

data, out = sys.argv[1], sys.argv[2]
A, N = json.load(open(f'{data}/animation.json')), json.load(open(f'{data}/numbers.json'))
plt = mpl(); rng = np.random.default_rng(3)
S = np.array(A['s']); C = np.array(A['curves']); rad = np.array(A['radius']); grid = np.array(A['mass_grid'])
steps = A['mass_steps']; sm = np.array([q['s'] for q in steps]); dm = np.array([q['density'] for q in steps]); mm = np.array([q['m'] for q in steps]); fin = A['mass_final']
# dust grains: each keeps its rank while the sheet spreads out
ends = np.array(A['dust_end']); share = ends[:, 1] / ends[:, 1].sum(); n = 130
near = rng.normal(0.88, 0.006, n); far = np.clip(np.sort(rng.choice(ends[:, 0], n, p=share)) + rng.normal(0, 0.035, n), 0.03, 0.97); y = rng.uniform(-0.92, 0.92, n)
near = np.sort(near); far = np.sort(far); rays = [i for i in range(6, n, 12) if abs(y[i]) > 0.18]


def draw(s, title, sub, dens, mass, left='glow', cut=0.0, poster=False):
    fig = plt.figure(figsize=(9, 6.6), dpi=100)
    fig.text(0.04, 0.945, title, fontsize=19, fontweight=600, color=INK, va='center'); fig.text(0.04, 0.898, sub, fontsize=12.5, color=DIM, va='center')
    # the sight line
    a = fig.add_axes([0.04, 0.60, 0.92, 0.25]); a.set_xlim(-0.045, 1.045); a.set_ylim(-1.12, 1.12); a.axis('off')
    x = near + s * (far - near)
    for i in rays: a.plot([1, x[i], 0], [0, y[i], 0], color=ORANGE, lw=0.8, alpha=0.38, zorder=1)
    a.plot([0, 1], [0, 0], color=INK, lw=1.3, alpha=0.75, zorder=2); a.scatter(x, y, s=10, color='#cbaa7c', alpha=1, lw=0, zorder=3)
    for k, al in ((900, 0.10), (420, 0.18), (150, 0.55), (60, 1.0)): a.scatter([1], [0], s=k, color='#cfe4ff', alpha=al, lw=0, zorder=4)
    a.scatter([0], [0], s=120, marker='s', color=INK, zorder=4)
    a.text(0, -0.42, 'telescope', ha='center', fontsize=11.5, color=DIM); a.text(1, -0.62, 'star', ha='center', fontsize=11.5, color=DIM); a.text(x.mean() if s < 0.05 else 0.56, -1.12, 'dust', ha='center', fontsize=11.5, color=DIM) if s < 0.05 or s > 0.95 else None
    # left panel
    b = fig.add_axes([0.085, 0.095, 0.385, 0.40])
    if left == 'glow':
        b.set_title('Glow of scattered light around the star', loc='left', fontsize=13, color=INK, pad=8)
        for (lab, p), col, mk in zip(A['measured'].items(), (BLUE, AQUA), ('o', 's')):
            p = np.array(p); b.errorbar(p[:, 0], p[:, 1], p[:, 2], fmt=mk, ms=6, color=col, mec=BG, mew=1, elinewidth=1.2, label=lab, zorder=3)
        if poster: b.plot(rad, C[0], color=GREY, lw=1.6, ls=(0, (5, 3)), label='dust as in 2022', zorder=2)
        b.plot(rad, [np.interp(s, S, C[:, j]) for j in range(len(rad))], color=ORANGE, lw=2.2, label='predicted' if not poster else 'dust along the way', zorder=4)
        b.set(xscale='log', yscale='log', xlim=(5, 420), ylim=(4e-4, 1), xlabel='distance from the star (arcsec)'); b.set_xticks([5, 10, 30, 100, 300], ['5', '10', '30', '100', '300']); b.set_yticks([1e-3, 1e-2, 1e-1, 1], ['0.001', '0.01', '0.1', '1']); b.minorticks_off(); b.legend(loc='lower left', fontsize=11.5, labelcolor=DIM, handlelength=1.6, borderaxespad=0.1)
    else:
        b.set_title('Light seen, compared with one model', loc='left', fontsize=13, color=INK, pad=8); panel(b, N['telescopes'], names={'XMM-Newton pn': 'pn', 'XMM-Newton MOS': 'MOS'})
        h, l = b.get_legend_handles_labels(); b.legend(h[::-1], l[::-1], loc='upper right', fontsize=11.5, labelcolor=DIM, handlelength=1.2, borderaxespad=0.1)
        b.text(0.79, 0.735, 'pn light left out' if cut > 0.5 else 'pn sees more', fontsize=12, color=INK)
    b.grid(True, axis='y'); b.tick_params(length=0)
    # mass
    c = fig.add_axes([0.575, 0.095, 0.385, 0.40]); c.set_title('Mass of the star', loc='left', fontsize=13, color=INK, pad=8); c.set(xlim=(0.3, 1.9), ylim=(0, 4.3), xlabel='mass (Suns)'); c.set_yticks([]); c.spines['left'].set_visible(False); c.tick_params(length=0); c.set_xticks([0.4, 0.8, 1.2, 1.6])
    c.plot(grid, dm[0], color=GREY, lw=1.4); c.text(grid[dm[0].argmax()], dm[0].max() + 0.12, '2022 recipe', fontsize=11, color=DIM, ha='center', va='bottom') if s > 0.3 or poster else None
    c.fill_between(grid, dens, color=ORANGE, alpha=0.28, lw=0); c.plot(grid, dens, color=ORANGE, lw=2.2)
    m0 = N['reference']['lightest precise mass']; c.plot([m0, m0], [0, 3.62], color=DIM, lw=1.3, ls=(0, (6, 4)), zorder=1); c.text(m0, 3.68, f'lightest neutron star weighed precisely, {m0:.2f}', fontsize=11, color=DIM, ha='center', va='bottom')
    fig.text(0.96, 0.522, f'{mass:.1f} Suns' if title in (T0, T3) else f'{mass:.2f} Suns', fontsize=25, fontweight=600, color=INK, ha='right', va='center')
    im = fig_to_image(fig); plt.close(fig); return im


F = []
def add(ms, *a, **k): F.append((draw(*a, **k), ms))
dens = lambda s: np.array([np.interp(s, sm, dm[:, j]) for j in range(len(grid))])
last, cut = dens(1.0), np.array(fin['density']); T0, T1, T2, T3 = 'Why the lightest neutron star looked so light', '1. Put the dust where the glow allows it', '2. Leave out the soft light only one camera sees', 'Both corrected: about 1.4 Suns at this distance'
S0, S1, S2 = 'It would make a brighter glow than the telescopes see, and a very light star', 'Same X-ray data, same distance: 2.5 kiloparsecs, 8,000 light-years', "Below 1.2 keV XMM-Newton's pn camera sees more than its MOS cameras, Chandra and Suzaku"
b0 = N['masses']['all_free']; S3 = f'With camera errors and the distance free as well: {b0[0]:.2f} Suns, 68% range {b0[1]:.2f} to {b0[2]:.2f}'; S4 = f'Same X-ray data, 2.5 kiloparsecs away. With everything free: {b0[0]:.2f} ({b0[1]:.2f} to {b0[2]:.2f})'
add(2400, 1.0, T0, S4, cut, fin['m'], poster=True)
add(2200, 0.0, 'In 2022: all the dust in one sheet near the star', S0, dm[0], mm[0])
for s in sm[1:]: add(150, float(s), T1, S1, dens(s), float(np.interp(s, sm, mm)))
F[-1] = (F[-1][0], 1500)
add(2600, 1.0, T2, S2, last, float(mm[-1]), left='camera')
for q in (0.35, 0.7): add(150, 1.0, T2, S2, last * (1 - q) + cut * q, float(mm[-1] * (1 - q) + fin['m'] * q), left='camera', cut=q)
add(3600, 1.0, T3, S3, cut, fin['m'], left='camera', cut=1.0)
ims, ms = [f[0] for f in F], [f[1] for f in F]


def palette(shades):
    """the colours of the drawing, each in a few steps towards the background (for smooth edges)"""
    rgb = lambda h: np.array([int(h[k:k + 2], 16) for k in (1, 3, 5)], float); bg = rgb(BG); col = [bg]
    for h, st in ((INK, shades), (DIM, shades), (ORANGE, shades), (BLUE, shades[-2:]), (AQUA, shades[-2:]), ('#cbaa7c', shades[-2:]), ('#cfe4ff', (0.2, 1.0))): col += [bg + (rgb(h) - bg) * q for q in st]
    col += [bg + (rgb(ORANGE) - bg) * 0.28, bg + (rgb(INK) - bg) * 0.05, bg + (rgb(INK) - bg) * 0.11, rgb('#2b281e')]
    p = Image.new('P', (1, 1)); flat = [int(round(v)) for c in col for v in c]; p.putpalette((flat + flat[:3] * 256)[:768]); return p, len(col)


def encode(shades):
    """flat graphics: one small palette and lossless compression keep the edges sharp and the file small"""
    p, n = palette(shades); fr = [im.quantize(palette=p, dither=Image.Dither.NONE).convert('RGB') for im in ims]; b = io.BytesIO()
    fr[0].save(b, 'WEBP', save_all=True, append_images=fr[1:], duration=ms, loop=0, lossless=True, quality=40, method=3, minimize_size=True); return b.getvalue(), n


for shades in ((0.2, 0.4, 0.6, 0.8, 1.0), (0.25, 0.5, 0.75, 1.0), (0.35, 0.7, 1.0), (0.5, 1.0)):
    best, colours = encode(shades)
    if len(best) <= 148_000: break
open(f'{out}/why.webp', 'wb').write(best); print('why.webp', ims[0].size, len(ims), 'frames', f'{sum(ms) / 1000:.1f} s {colours} colours {len(best) / 1000:.0f} kB')
