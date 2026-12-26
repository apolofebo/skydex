"""Draws the figure from the tables in this folder (numpy, matplotlib, Pillow). The output name is the first argument."""
import csv, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.gridspec import GridSpec
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
BLUE, ORANGE, AQUA, INK, SOFT, GREY = '#257de0', '#f47230', '#00a888', '#191919', '#555555', '#9a9a9a'; TAU = 2*np.pi
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#888888', 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK, 'axes.titlesize': 12.5, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})
E = {r['exposure']: r for r in rd('exposures.csv')}
def spec(f):
    o = {}
    for r in rd(f): o.setdefault(r['exposure'], []).append((float(r['wavelength_angstrom']), float(r['flux']), float(r['error'])))
    return {k: np.array(v).T for k, v in o.items()}
def mix(S, keys, lo, hi, step=6):
    """mean of several exposures on a common grid, in steps of 6 Angstrom"""
    g = np.arange(lo, hi, step); n = np.zeros(len(g)); d = n.copy()
    for k in keys: w, f, e = S[k]; q = ((w-lo)/step).astype(int); u = (w >= lo) & (q < len(g)); np.add.at(n, q[u], (f/e**2)[u]); np.add.at(d, q[u], (1/e**2)[u])
    return g+step/2, n/np.where(d > 0, d, np.nan)
def table(files, key):
    o = {}
    for r in [r for f in files for r in rd(f)]: o.setdefault(r['star'], {}).setdefault(r[key], []).append((float(r['bjd_tdb_minus_2400000.5']), float(r['flux_microjansky']), float(r['error'])))
    return {s: {b: np.array(v).T for b, v in q.items()} for s, q in o.items()}
Z, GA = table(['ztf_points_two_stars.csv', 'ztf_points_pairs.csv'], 'filter'), table(['gaia_points.csv'], 'band')
def fold(P, period, n, zero=59000.):
    t, y, e = P; p = (t-zero)*24/period % 1; q = (p*n).astype(int); m = [np.average(y[q == j], weights=1/e[q == j]**2) if (q == j).sum() > 1 else np.nan for j in range(n)]; s = [np.std(y[q == j])/np.sqrt((q == j).sum()) if (q == j).sum() > 1 else np.nan for j in range(n)]; return (np.arange(n)+.5)/n, np.array(m), np.array(s)
def crest(P, period, zero=59000.): t, y, e = P; a = TAU*(t-zero)*24/period; w = 1/e**2; y = y-np.average(y, weights=w); return np.arctan2((w*y*np.sin(a)).sum(), (w*y*np.cos(a)).sum())/TAU % 1
twice = lambda a: np.concatenate([a, a]); turn = lambda x: np.concatenate([x, x+1])
fig = plt.figure(figsize=(10, 15.2), dpi=200); gs = GridSpec(4, 12, figure=fig, height_ratios=[1.62, 1, .92, .92], hspace=.42, wspace=3.4, left=.07, right=.985, top=.968, bottom=.042)

S = spec('spectra_j1630.csv'); ax = fig.add_subplot(gs[0, :8]); ax.set_title('SDSS J1630+2724: lines come and go in 14.85 hours')
for a, b in ((6110, 6260), (6440, 6580), (6830, 6970)): ax.axvspan(a, b, color='#eef0f2', lw=0)
rows = [(['1630-1', '1630-2', '1630-3'], 'SDSS, 2 July 2003', '0.90', BLUE), (['1630-4', '1630-5'], 'BOSS, 7 July 2011', '0.97', BLUE), (['1630-9', '1630-10'], 'BOSS, 9 July 2011', '0.19', BLUE), (['1630-12'], 'SDSS-V, June 2023', '0.44', BLUE), (['1630-6', '1630-7', '1630-8'], 'BOSS, 8 July 2011', '0.58', BLUE), (['1630-11'], 'DESI, March 2022', '0.79', ORANGE)]
for i, (k, n, p, c) in enumerate(rows):
    w, f = mix(S, k, 5960, 7160); u = np.isfinite(f); side = u & (((w < 6100) | ((w > 6275) & (w < 6420)) | ((w > 6620) & (w < 6815)) | (w > 7000))); q = np.polyval(np.polyfit((w[side]-6550)/500, f[side], 2), (w-6550)/500); y = f/q-1-.42*i; ax.plot(w, y, color=c, lw=1.5, drawstyle='steps-mid'); ax.plot([5960, 7160], [-.42*i]*2, color='#cccccc', lw=.7, zorder=0)
    ax.text(7178, -.42*i+.075, n, fontsize=11, va='center'); ax.text(7178, -.42*i-.045, 'turn '+p, fontsize=11, va='center', color=SOFT)
ax.text(6545, .265, 'H-alpha, split in three groups by the magnetic field', ha='center', fontsize=11.5, color=SOFT); ax.set(xlim=(5960, 7590), ylim=(-2.5, .36), yticks=[], xlabel='Wavelength (Å)'); ax.set_xticks([6000, 6200, 6400, 6600, 6800, 7000]); ax.set_ylabel('Brightness against a smooth curve, shifted')

import verify_tools as V
ax = fig.add_subplot(gs[0, 8:]); ax.set_title('H-alpha strength (Å)'); M = V.j1630(S, E)
for inst, c, m, lab in (('SDSS', BLUE, 's', 'SDSS 2003'), ('BOSS', BLUE, 'o', 'BOSS 2011'), ('SDSS-V (BOSS)', BLUE, '^', 'SDSS-V 2023'), ('DESI', ORANGE, 'D', 'DESI 2022')):
    k = [x for x in M if E[x]['instrument'] == inst]; p, y, e = np.array([M[x] for x in k]).T; ax.errorbar(turn(p), twice(y), twice(e), fmt=m, color=c, ms=8, mec='white', mew=.8, elinewidth=1.4, label=lab)
ax.axhline(0, color='#bbbbbb', lw=.8, zorder=0); ax.set(xlim=(0, 2), ylim=(-19, 104), xlabel='Turn'); ax.legend(frameon=False, fontsize=11, loc='upper center', ncol=1, handletextpad=.2, borderaxespad=0, labelspacing=.25)

S = spec('spectra_cso572.csv'); ax = fig.add_subplot(gs[1, :6]); ax.set_title('CSO 572: two line patterns')
for i, (k, n, c) in enumerate(((['572-1', '572-2', '572-3', '572-4'], 'BOSS 2011', BLUE), (['572-5'], 'DESI 2021', ORANGE))):
    w, f = mix(S, k, 5920, 7580, 8); q = np.polyval(np.polyfit((w-6700)/800, f, 1), (w-6700)/800); ax.plot(w, f/q-1-.42*i, color=c, lw=1.5, drawstyle='steps-mid'); ax.text(5935, .165-.42*i, n, fontsize=11.5)
ax.axvline(7083, color=GREY, lw=.9, ls=':', zorder=0); ax.text(7070, .245, '7083 Å', fontsize=11, ha='right', color=SOFT); ax.set(xlim=(5920, 7580), ylim=(-.75, .32), yticks=[], xlabel='Wavelength (Å)', ylabel='Brightness, shifted')

ax = fig.add_subplot(gs[1, 6:]); ax.set_title('WD J1838−4113: 38.6 min'); P = 2314.0885/3600; x, m, s = fold(GA['WD J1838-4113']['G'], P, 10, 58000.); mu = np.average(GA['WD J1838-4113']['G'][1]); ax.errorbar(turn(x), twice(100*(m/mu-1)), twice(100*s/mu), fmt='o', color=AQUA, ms=7, mec='white', mew=.8, label='Gaia')
F = rd('tess_j1838_folded.csv'); ph = np.array(sorted({float(r['phase']) for r in F})); y = np.array([np.average([float(r['brightness_electrons_per_second']) for r in F if float(r['phase']) == p], weights=[1/float(r['error'])**2 for r in F if float(r['phase']) == p]) for p in ph]); ye = np.array([sum(1/float(r['error'])**2 for r in F if float(r['phase']) == p)**-.5 for p in ph]); k = 4.8/(2*np.hypot((y*np.cos(TAU*ph)).mean(), (y*np.sin(TAU*ph)).mean()))
ax.errorbar(turn(ph), twice(y*k), twice(ye*k), fmt='s', color=INK, ms=5, mfc='white', mew=1.3, elinewidth=1.1, label='TESS, scaled'); ax.text(.03, .86, '%', transform=ax.transAxes, fontsize=11, color=SOFT); ax.set(xlim=(0, 2), ylim=(-7.5, 10.5), xlabel='Turn', xticks=[0, .5, 1, 1.5, 2]); ax.legend(frameon=False, fontsize=11, ncol=2, loc='upper center', handletextpad=.1, columnspacing=1, borderaxespad=0)

ax = fig.add_subplot(gs[2, :3]); w, f, e = np.array([[float(v) for v in r.values()] for r in rd('spectrum_j0452.csv')]).T; g = np.arange(3780, 6600, 20); q = ((w-3780)/20).astype(int); u = (w > 3780) & (q < len(g)); a = np.zeros(len(g)); b = a.copy(); np.add.at(a, q[u], (f/e**2)[u]); np.add.at(b, q[u], (1/e**2)[u]); ax.plot(g+10, a/b, color=BLUE, lw=1.5, drawstyle='steps-mid'); ax.set_title('J0452−0228'); ax.text(.98, .97, 'spectrum\n(SDSS-V)', transform=ax.transAxes, fontsize=11, color=SOFT, ha='right', va='top'); ax.set(xlabel='Wavelength (Å)', yticks=[], ylabel='Brightness', ylim=(0, None), xticks=[4000, 5000, 6000]); ax.text(4640, 5.2, '4292 Å', fontsize=11, color=SOFT)
name = dict(g='g', r='r', i='i')
for j, r in enumerate(rd('pairs.csv')):
    ax = fig.add_subplot(gs[2+(j+1)//4, 3*((j+1) % 4):3*((j+1) % 4)+3]); s = r['star']; P = float(r['period_hours']); up, dn = r['bright_colour'], r['compared_colour']; z = crest(Z[s][up], P)
    for b, c, mk, fc in ((dn, GREY, 's', 'white'), (up, AQUA, 'o', AQUA)):
        n = 10 if len(Z[s][b][0]) > 100 else 7; t, y, e = Z[s][b]; x, m, sd = fold((t-(z-.5)*P/24, y, e), P, n); mu = np.average(y, weights=1/e**2); ax.errorbar(turn(x), twice(m-mu), twice(sd), fmt=mk+'-', color=c, mfc=fc, mec=c if fc == 'white' else 'white', ms=5.5, mew=1 if fc == 'white' else .6, lw=1, elinewidth=1)
    lo, hi = ax.get_ylim(); ax.set(xlim=(0, 2), ylim=(lo, hi+.30*(hi-lo)), xticks=[0, 1, 2], xlabel='Orbit' if j > 2 else ''); ax.set_title(s.replace('-', '−')); ax.text(.03, .85, 'µJy', transform=ax.transAxes, fontsize=11, va='top', color=SOFT); ax.text(.03, .97, '%.2f h' % P, transform=ax.transAxes, fontsize=11, va='top', color=SOFT); ax.text(.97, .97, '● %s' % up, transform=ax.transAxes, fontsize=11.5, va='top', ha='right', color=AQUA, fontweight='bold'); ax.text(.76, .97, '□ %s' % dn, transform=ax.transAxes, fontsize=11.5, va='top', ha='right', color=SOFT)
fig.savefig(sys.argv[1]+'.png'); im = Image.open(sys.argv[1]+'.png').convert('RGB'); im = im.resize((1200, round(1200*im.size[1]/im.size[0])), Image.LANCZOS); im.save(sys.argv[1]+'.webp', quality=78, method=6); print(im.size, os.path.getsize(sys.argv[1]+'.webp')//1000, 'kB')
