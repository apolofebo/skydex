"""Draws the figure from the tables beside this file. Needs numpy, matplotlib, pillow. Run: python3 make_figure.py OUT.webp"""
import csv, io, json, math, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding='utf-8'))); L = json.load(open(os.path.join(H, 'limits.json')))
INK, MUTED, GRID = '#1a1a19', '#5f5e56', '#dddcd5'; BLUE, ORANGE, GREEN, VIOLET = '#2a78d6', '#eb6834', '#1baf7a', '#4a3aa7'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 13, 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': INK, 'ytick.color': INK, 'axes.edgecolor': MUTED, 'figure.facecolor': 'white'})
fig = plt.figure(figsize=(6.6, 9.6)); eps = math.radians(23.439)

# ---- sky map
ax = fig.add_axes([0.075, 0.62, 0.905, 0.31], projection='mollweide'); X = lambda ra: -((np.asarray(ra, float) + 180) % 360 - 180) * np.pi / 180
def to_ecl(v): return np.stack([v[..., 0], v[..., 1] * math.cos(eps) + v[..., 2] * math.sin(eps), -v[..., 1] * math.sin(eps) + v[..., 2] * math.cos(eps)], -1)
def vec(a, d): a, d = np.radians(a), np.radians(d); return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], -1)
ra, de = np.meshgrid(np.linspace(-180, 180, 1441), np.linspace(-90, 90, 721)); S = to_ecl(vec(ra, de)); depth = np.zeros(ra.shape)
for r in rd('sector_outlines.csv'):
    n = to_ecl(vec(float(r['ra_deg']), float(r['dec_deg']))); e = np.array([-n[1], n[0], 0]) / math.hypot(n[0], n[1]); u = np.cross(n, e); t = math.radians(float(r['turn_deg'])); A, B = u * math.cos(t) + e * math.sin(t), -u * math.sin(t) + e * math.cos(t)
    depth += (np.abs(np.degrees(np.arcsin(np.clip(S @ B, -1, 1)))) < 12) & (np.abs(np.degrees(np.arctan2(S @ A, S @ n))) < 48)
from matplotlib.colors import ListedColormap, BoundaryNorm
cm = ListedColormap(['#ffffff', '#e6eef8', '#cfe0f4', '#b4cfee', '#9abde6']); ax.pcolormesh(-np.radians(ra), np.radians(de), depth, cmap=cm, norm=BoundaryNorm([-.5, .5, 1.5, 3.5, 7.5, 99], 5), shading='nearest', rasterized=True, zorder=0)
ax.grid(color=GRID, lw=.7); ax.set_xticklabels([]); ax.set_yticks(np.radians([-60, -30, 0, 30, 60])); ax.set_yticklabels(['−60°', '−30°', '0°', '+30°', '+60°'], fontsize=11, color=MUTED); ax.spines['geo'].set_edgecolor(MUTED)
F = {}
for r in rd('followed_up.csv'): F.setdefault(r['event'], r)
G = [('artefact', ('artefact', 'moving object'), dict(marker='.', s=26, c='#8d8b80', lw=0)), ('variable star', ('variable star', 'stellar flare'), dict(marker='s', s=24, c=GREEN, ec='white', lw=.6)), ('active galaxy', ('active galaxy',), dict(marker='D', s=40, c=VIOLET, ec='white', lw=.7)),
     ('dwarf nova', ('dwarf nova',), dict(marker='^', s=74, c=ORANGE, ec='white', lw=.8)), ('supernova', ('supernova',), dict(marker='o', s=62, c=BLUE, ec='white', lw=.8)), ('open', ('open',), dict(marker='*', s=170, c='#ffffff', ec=INK, lw=1.5))]
cnt = {}
for z, (k, kinds, st) in enumerate(G):
    q = [r for r in F.values() if r['kind'] in kinds]; cnt[k] = len(q); ax.scatter(X([float(r['ra_deg']) for r in q]), np.radians([float(r['dec_deg']) for r in q]), zorder=5 + z, clip_on=False, **st)
W = {'artefact': 'artefact or comet', 'variable star': 'variable star', 'active galaxy': 'active galaxy', 'dwarf nova': 'dwarf nova', 'supernova': 'supernova', 'open': 'stays open'}
h = [Line2D([], [], ls='', marker=dict(G_[2])['marker'], ms=max(7, math.sqrt(G_[2]['s'])) if G_[2]['marker'] != '.' else 9, mfc=G_[2]['c'], mec=G_[2].get('ec', G_[2]['c']) if G_[0] == 'open' else G_[2]['c'], mew=1.4 if G_[0] == 'open' else 0) for G_ in G[::-1]]
fig.legend(h, [f'{W[g[0]]} ({cnt[g[0]]})' for g in G[::-1]], loc='upper center', bbox_to_anchor=(.5, .612), ncol=2, frameon=False, fontsize=13, handletextpad=.3, columnspacing=1.2, labelspacing=.55)
fig.text(.02, .98, 'What flashed in 69 TESS sectors: no kilonova', fontsize=16.5, fontweight='bold', va='center'); fig.text(.02, .952, '293 events followed up; blue: sky searched, darker where more often', fontsize=12, color=MUTED, va='center')

# ---- limits
bx = fig.add_axes([0.15, 0.065, 0.80, 0.355]); bx.set_yscale('log'); w = .46
for k, c, off in (('galaxy', BLUE, -.02), ('hostless', ORANGE, .02)):
    for b in ('15.5-16.5', '16.5-17.5', '17.5-18.5'):
        q = L['per_area'][f'{k} {b}']; a = float(b[:4]) + (.02 if k == 'galaxy' else .52)
        if not q['found_share']['number']: continue
        v = q['limit_per_deg2_yr']['90']; o = q['limit_per_deg2_yr_without_open']['90']; bx.add_patch(Rectangle((a, v['f_hi']), w, v['f_lo'] - v['f_hi'], fc=c, alpha=.20, lw=0)); bx.plot([a, a + w], [v['f']] * 2, color=c, lw=3.2, solid_capstyle='butt', zorder=4)
        bx.annotate('', (a + w / 2, v['f'] * .66), (a + w / 2, v['f']), arrowprops=dict(arrowstyle='-|>', color=c, lw=1.8, shrinkA=0, shrinkB=0), zorder=4)
        if q['N']: bx.plot([a, a + w], [o['f']] * 2, color=c, lw=2, ls=(0, (2.2, 1.4)), zorder=4); bx.text(a + w / 2, max(v['f_lo'], q['with_weakly_backed']['limit_per_deg2_yr']['90']['f']) * 1.12, f"{q['N']} open", ha='center', va='bottom', fontsize=12)
        if q['with_weakly_backed']['N'] > q['N']: bx.plot([a, a + w], [q['with_weakly_backed']['limit_per_deg2_yr']['90']['f']] * 2, color=c, lw=2.4, ls=(0, (1, 1)), zorder=5)
bx.text(18.25, 7.5e-4, 'too few\ntests', ha='center', va='center', fontsize=11.5, color=MUTED)
bx.set_xlim(15.5, 18.5); bx.set_ylim(2.8e-4, 5e-1); bx.set_xticks([15.5, 16.5, 17.5, 18.5]); bx.tick_params(which='both', length=4, color=MUTED); bx.set_yticks([.001, .01, .1]); bx.set_yticklabels(['0.001', '0.01', '0.1']); bx.grid(axis='y', color=GRID, lw=.8); bx.set_axisbelow(True)
for x in (16.5, 17.5): bx.axvline(x, color=GRID, lw=.8, zorder=0)
for s in ('top', 'right'): bx.spines[s].set_visible(False)
bx.set_xlabel('peak TESS magnitude (fainter →)', fontsize=12.5); bx.set_ylabel('flashes per square degree and year', fontsize=12.5)
fig.text(.02, .475, 'Upper limits on flashes like a kilonova', fontsize=16.5, fontweight='bold', va='center'); fig.text(.02, .447, '90% limits; shaded: range of the found share', fontsize=12, color=MUTED, va='center')
bx.legend([Line2D([], [], color=BLUE, lw=3.2), Line2D([], [], color=ORANGE, lw=3.2), Line2D([], [], color=MUTED, lw=2.4, ls=(0, (1, 1))), Line2D([], [], color=MUTED, lw=2, ls=(0, (2.2, 1.4)))], ['near a galaxy', 'elsewhere', 'weakly backed events counted too', 'no event counted'], loc='upper left', frameon=False, fontsize=12, bbox_to_anchor=(-.01, 1.02), labelspacing=.3, handlelength=1.6)
b = io.BytesIO(); fig.savefig(b, dpi=150); b.seek(0); im = Image.open(b).convert('RGB'); im.save(sys.argv[1], 'WEBP', quality=80, method=6); print(im.size, os.path.getsize(sys.argv[1]), cnt)
