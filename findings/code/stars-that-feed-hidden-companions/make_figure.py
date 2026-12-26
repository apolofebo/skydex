"""Draws the figure of the entry from the tables of this folder.   python3 make_figure.py OUTPUT.webp   (numpy, matplotlib, Pillow)"""
import csv, os, sys, math
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D = os.path.dirname(os.path.abspath(__file__)) + '/'; R = lambda f: list(csv.DictReader(open(D + f)))
BLUE, ORANGE, GREY, INK, SOFT = '#257de0', '#f47230', '#a9a9a9', '#191919', '#666666'
plt.rcParams.update({'font.size': 13, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#999999', 'axes.linewidth': .8, 'text.color': INK, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(3, 2, figsize=(12.5, 14.6)); P, T0 = 0.3475113, 2460459.9123; ph = lambda b: ((b - T0) / P + .5) % 1 - .5
def head(a, t, s): a.text(0, 1.115, t, transform=a.transAxes, fontsize=14.5, fontweight='bold'); a.text(0, 1.035, s, transform=a.transAxes, fontsize=12.5, color=SOFT)

a = ax[0, 0]; t = [(float(q['bjd']), float(q['flux_over_sector_median'])) for q in R('j1742_tess.csv') if q['sector'] == '53']; b = np.array([x for x, _ in t]); f = np.array([y for _, y in t])
q, h = b < 2459747.3, (b > 2459757.3) & (b < 2459758.7); a.axvspan(-.05, .05, color='#efefef', lw=0)
a.plot(ph(b[q]), f[q], 'o', ms=4, color=BLUE, mec='white', mew=.4); a.plot(ph(b[h]), f[h], 'o', ms=4, color=ORANGE, mec='white', mew=.4)
a.text(.27, 1.262, 'top of an outburst', ha='center'); a.text(-.25, .925, 'quiet days', ha='center'); a.text(0, 1.225, 'eclipse:\nall extra light\ndisappears', ha='center', va='center', fontsize=12); a.annotate('', (0, .912), (0, 1.165), arrowprops=dict(arrowstyle='->', color=SOFT))
a.set_ylim(.81, 1.30); a.set_xlim(-.5, .5); a.set_xlabel('orbit of 8.34 hours (0 = ordinary star in front)'); a.set_ylabel('brightness'); head(a, 'SWIFT J1742.9+1842 in visible light', 'TESS, June and July 2022')

a = ax[0, 1]; X = R('j1742_swift.csv'); a.axvspan(-.05, .05, color='#efefef', lw=0)
for q in X:
    n, g, s = int(q['photons']), float(q['background']), float(q['seconds']); faint = q['date'] == '2011-01-13'
    a.errorbar(float(q['phase']), (n - g) / s, math.sqrt(n + 1) / s, fmt='o', ms=8, color=GREY if faint else BLUE, mec='white', mew=.8, elinewidth=1.4)
a.axhline(0, color='#cccccc', lw=.8, zorder=0); a.text(0, .245, 'eclipse', ha='center', fontsize=12); a.text(.17, .012, 'a faint day', color=INK, fontsize=12, va='center')
a.set_xlim(-.5, .5); a.set_ylim(-.01, .27); a.set_xlabel('orbit of 8.34 hours (0 = ordinary star in front)'); a.set_ylabel('X-ray photons per second'); head(a, 'The same star in X-rays', 'Swift, five visits, October 2010 to January 2011')

a = ax[1, 0]; U = R('cklyn_giants_galex.csv'); me = '920715064117897216'; x = [float(q['bp_rp']) for q in U]; y = [float(q['fuv_mag']) - float(q['rp_mag']) for q in U]; k = [q['gaia_dr4_id'] for q in U].index(me)
a.plot([v for i, v in enumerate(x) if i != k], [v for i, v in enumerate(y) if i != k], 'o', ms=6, color=GREY, mec='white', mew=.6); a.plot(x[k], y[k], 'o', ms=13, color=ORANGE, mec='white', mew=1.2)
a.text(x[k] + .1, y[k], 'CK Lyn', va='center', fontweight='bold'); a.text(3.75, 10.9, '388 other giants', color=INK, ha='left'); a.invert_yaxis(); a.set_xlabel('colour in Gaia, BP − RP (mag): redder to the right'); a.set_ylabel('far ultraviolet − red light (mag)'); head(a, 'CK Lyn shines in the far ultraviolet', 'GALEX and Gaia; stars higher up are bluer')

a = ax[1, 1]; V = [(float(q['bjd']), float(q['km_s']), float(q['error'])) for q in R('gaia_velocity.csv') if q['star'] == 'CKLyn']; t, v, e = map(np.array, zip(*V)); PC = 398.7; w = 1 / np.hypot(e, .25)
A = lambda u: np.c_[np.ones(len(u)), np.cos(2 * np.pi * u / PC), np.sin(2 * np.pi * u / PC)]; t = t - 2457000; c = np.linalg.lstsq(A(t) * w[:, None], v * w, rcond=None)[0]; z = math.atan2(c[2], c[1]) / 2 / math.pi * PC - PC / 4; g = np.linspace(0, 1, 200)
a.plot(g, A(g * PC + z) @ c, color=GREY, lw=2); a.errorbar(((t - z) / PC) % 1, v, np.hypot(e, .25), fmt='o', ms=8, color=BLUE, mec='white', mew=.8, elinewidth=1.4); a.set_xlim(0, 1); a.set_xlabel('orbit of 398.7 days'); a.set_ylabel('speed along our line of sight (km/s)'); head(a, 'CK Lyn swings around a hidden companion', 'Gaia DR4, 50 visits')

a = ax[2, 0]; S = [q for q in R('j1447_uvot_u.csv') if q['u_mag']]
for q in S:
    i = q['gaia_id'] == '5879166120570299776'; e = 1.086 * float(q['error']) / float(q['u_counts_per_s']); y = float(q['u_mag']) - float(q['bp_mag']); a.errorbar(float(q['bp_rp']), y, e, fmt='o', ms=13 if i else 8, color=ORANGE if i else GREY, mec='white', mew=1, elinewidth=1.4)
    if i: a.text(float(q['bp_rp']) - .07, y, 'SWIFT J1447.0-5814', va='center', ha='right', fontweight='bold')
a.text(2.4, 3.2, f'{len(S) - 1} other red stars', va='center'); a.invert_yaxis(); a.set_xlabel('colour in Gaia, BP − RP (mag): redder to the right'); a.set_ylabel('near ultraviolet (u) − blue light (mag)'); head(a, 'A hot light on the red giant SWIFT J1447.0-5814', 'Swift, 22 December 2010; stars higher up are bluer')

a = ax[2, 1]; Z = [q for q in R('xray_photons.csv') if q['star'] == 'J1615' and q['kev_from'] == '2']; vis = [('Swift\n2006', 'Swift', '2006'), ('XMM\nAug 2006', 'pn', '2006'), ('Swift\nJan 2007', 'Swift', '2007'), ('XMM\nFeb 2007', 'pn', '2007'), ('Swift\n2009', 'Swift', '2009'), ('Swift\n2012', 'Swift', '2012'), ('Swift\n2025', 'Swift', '2025')]; val = {}
for lab, tel, yr in vis:
    s = [q for q in Z if tel in q['telescope'] and q['date'].startswith(yr)]; n, g, sec = [sum(float(q[k]) for q in s) for k in ('photons', 'background', 'seconds')]; val[lab] = (tel, (n - g) / sec, math.sqrt(n + .75) + 1 if n < 5 else math.sqrt(n), math.sqrt(max(n, 0)), sec)
top = {'Swift': val['Swift\n2009'][1], 'pn': val['XMM\nFeb 2007'][1]}; a.axhline(0, color='#cccccc', lw=.8, zorder=0)
for i, (lab, tel, yr) in enumerate(vis):
    _, r, up, dn, sec = val[lab]; a.errorbar(i, r / top[tel], [[dn / sec / top[tel]], [up / sec / top[tel]]], fmt='o' if tel == 'pn' else 's', ms=10, color=ORANGE if tel == 'pn' else BLUE, mec='white', mew=1, elinewidth=1.6)
a.set_xticks(range(7)); a.set_xticklabels([v[0] for v in vis], fontsize=11); a.set_ylabel('energetic X-rays (best visit = 1)'); a.set_ylim(-.25, 1.55); head(a, 'J161506.5-515100 comes and goes', 'XMM-Newton (circles) and Swift (squares), 2 to 10 keV')
for a in ax.flat: a.grid(axis='y', color='#ededed', lw=.8); a.set_axisbelow(True)
fig.subplots_adjust(left=.075, right=.985, top=.95, bottom=.055, hspace=.42, wspace=.2)
out = sys.argv[1]; png = out.rsplit('.', 1)[0] + '.png'; fig.savefig(png, dpi=130, facecolor='white')
from PIL import Image; Image.open(png).convert('RGB').save(out, quality=88, method=6); print(out, os.path.getsize(out))
