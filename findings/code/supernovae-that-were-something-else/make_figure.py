#!/usr/bin/env python3
"""Draws the figure from the tables in this folder (numpy, pandas, matplotlib).
The second panel needs the public Palomar spectrum of SN 2022wqo, which is not in this folder: take it from WISeREP (object 22023) and
save it as sn2022wqo_palomar_2022.csv with the columns wavelength_a, flux, err."""
import os, sys, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); R = lambda f: pd.read_csv(os.path.join(H, f)); yr = lambda m: 2000 + (np.asarray(m, float) - 51544.5) / 365.25
plt.rcParams.update({'font.size': 10.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlesize': 11.5, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})
RED, BLUE, GREEN, GREY, ORANGE = '#b3322b', '#1f5fa8', '#1b7f5c', '#6b7280', '#c9771a'
fig, ax = plt.subplots(3, 2, figsize=(10, 11))
# 1 infrared light of the three galaxies
a = ax[0, 0]; V, S, L = R('neowise_visits.csv'), R('spherex_exposures.csv'), R('host_level.csv').set_index('object'); S = S[S.wavelength_um > 4]
med = S.groupby('object').flux_mjy.median(); ctl = [o for o in L.index if o.startswith('control')]; k = np.array([med[o] / L.wise46_before_2021_mjy[o] for o in ctl])
for o, p, c in (('SN 2022wqo', 59865.5, RED), ('SN 2022gzi', 59721.3, BLUE), ('SN 2022saz', 59870.4, ORANGE)):
    v = V[V.object == o]; b = v.f46_mjy[v.mjd < p - 100].mean(); a.errorbar(yr(v.mjd), v.f46_mjy - b, v.e46_mjy, fmt='o-', ms=4, lw=1, color=c, label=o)
    s = S[S.object == o]; w = L.wise46_before_2021_mjy[o]; e = np.hypot(np.sqrt((s.err_mjy ** 2).sum()) / len(s), k.std(ddof=1) * w); a.errorbar(yr(s.mjd.median()), med[o] - k.mean() * w, e, fmt='s', ms=8, mfc='white', mew=1.8, color=c)
a.axhline(0, color=GREY, lw=.7); a.set_xlim(2013.6, 2027.2); a.set_ylim(-.25, 3.5); a.set_ylabel('added light at 4.6 µm (mJy)'); a.legend(frameon=False, loc='upper left', fontsize=10); a.text(2026.9, 2.75, 'squares:\nSPHEREx', ha='right', fontsize=9.5, color=GREY); a.text(2014, .16, 'dots: NEOWISE', fontsize=9.5, color=GREY); a.set_title('Three galaxies light up in the infrared')
# 2 iron lines of SN 2022wqo
a = ax[0, 1]; W = R('sn2022wqo_palomar_2022.csv'); r = W.wavelength_a / 1.0935
for i, (n, l) in enumerate((('[Fe XIV]', 5302.9), ('[Fe X]', 6374.5), ('[Fe XI]', 7891.8), ('[O III]', 5006.8))):
    v = (r - l) / l * 299792; m = abs(v) < 3200; c = np.median(W.flux[m & (abs(v) > 1500)]); b = np.floor(v[m] / 130); q = pd.DataFrame(dict(v=v[m], f=W.flux[m] / c)).groupby(b).mean()
    a.step(q.v, q.f + (3 - i) * 1.15, where='mid', color=(RED, RED, RED, GREY)[i], lw=1.3); a.text(-3150, 1 + (3 - i) * 1.15 + (.18 if i < 3 else .55), n, color=(RED, RED, RED, GREY)[i], fontsize=10.5)
a.axvline(0, color=GREY, lw=.7, ls=':'); a.set_xlim(-3200, 3200); a.set_yticks([]); a.set_ylabel('brightness (shifted)'); a.set_xlabel('velocity in the galaxy (km/s)'); a.set_title('SN 2022wqo: iron lit by hard radiation')
# 3 host of SN 2022gzi before
a = ax[1, 0]; G = R('sn2022gzi_host_desi_2021.csv'); r = G.wavelength_a / 1.08957; f = G['flux_1e-17']; b = np.floor(r / 1.5); q = pd.DataFrame(dict(r=r, f=f)).groupby(b).mean(); x = q.r.where(q.r < 6000, q.r - 1520)
for m in (q.r < 5020, (q.r > 6000) & (x > 5022)): a.step(x[m], q.f[m], where='mid', color=BLUE, lw=1.1)
for l, t, h in ((4862.7, 'Hβ', 10.6), (5003, '[O III]', 17.2), (6564.6 - 1520, 'Hα', 22.2), (6585.3 - 1520, '[N II]', 16.2)): a.text(l, h, t, ha='center' if t != '[N II]' else 'left', fontsize=10.5)
a.set_xlim(4830, 5100); a.set_ylim(0, 25); a.set_xticks([4850, 4900, 4950, 5000, 6550 - 1520, 6600 - 1520]); a.set_xticklabels(['4850', '4900', '4950', '5000', '6550', '6600']); a.axvline(5021, color=GREY, lw=.8, ls=':'); a.set_xlabel('wavelength in the galaxy (Å)'); a.set_ylabel('flux (10$^{-17}$ erg/s/cm²/Å)'); a.set_title('SN 2022gzi: active nine months before')
# 4 UGC 3660
a = ax[1, 1]; U = R('ugc3660_light.csv')
for t, f, c, m, n in (('PTF', 'R', ORANGE, 'D', 'PTF R'), ('Gaia', 'G', GREY, 's', 'Gaia G'), ('ZTF', 'r', RED, 'o', 'ZTF r'), ('ZTF', 'g', GREEN, 'o', 'ZTF g')):
    q = U[(U.telescope == t) & (U['filter'] == f)]; a.plot(yr(q.mjd), q.extra_light_ujy, m, ms=4, color=c, mfc='none' if t == 'Gaia' else c, label=n)
a.axhline(0, color=GREY, lw=.7); a.set_xlim(2012.3, 2026.6); a.set_ylim(-280, 2350); a.set_ylabel('added light of the nucleus (µJy)'); a.legend(frameon=False, fontsize=9.5, loc='upper left'); a.text(2018.75, 2110, 'SN 2018lkg', ha='center', fontsize=10.5); a.text(2024.7, 760, 'AT 2025zqk', ha='center', fontsize=10.5); a.set_title('UGC 3660: a nucleus that keeps flaring')
# 5 January 2020
a = ax[2, 0]; T = R('ugc3660_tess_january_2020.csv'); d = T.mjd - 58848; a.errorbar(d, T.change_e_per_s, T.err, fmt='.', ms=5, lw=.8, color=BLUE, label='TESS'); a.set_ylabel('TESS change (electrons/s)', color=BLUE); a.set_xlabel('day of January 2020'); a.set_ylim(-8, 48); a.set_xlim(-7, 31)
e = a.twinx(); e.spines['right'].set_visible(True); q = U[(U.telescope == 'ZTF') & (U['filter'] == 'g') & U.mjd.between(58849, 58878)]; e.errorbar(q.mjd - 58848, q.extra_light_ujy, q.err_ujy, fmt='o', ms=8, color=GREEN); e.set_ylim(250, 950); e.set_ylabel('ZTF g added light (µJy)', color=GREEN); a.set_title('UGC 3660: ZTF and TESS see one rise')
# 6 AT 2016isf
a = ax[2, 1]; O = R('at2016isf_light.csv'); g = O[O.telescope == 'Gaia']; a.plot(yr(g.mjd), g.mag, 'o', ms=3.5, color=GREY, label='Gaia'); q = O[O.telescope == 'ASAS-SN']; a.plot(yr(q.mjd), q.mag, '^', ms=9, color=ORANGE, label='ASAS-SN')
q = O[(O.telescope == 'SkyMapper') & (O['filter'] == 'g')]; a.plot(yr(q.mjd), q.mag, 'D', ms=6, color=GREEN, label='SkyMapper'); t = R('at2016isf_tess.csv')
for s, lo, hi in ((5, 1444.5, 1449), (31, 2163.5, 2168)): q = t[(t.sector == s) & t.btjd.between(lo, hi) & (t.flux_e_per_s > 3)]; a.plot(yr(q.btjd + 56999.5), 20.44 - 2.5 * np.log10(q.flux_e_per_s), '-', lw=2.5, color=BLUE, label='TESS' if s == 5 else None)
z = g[g.mag < 18]; a.plot(yr(z.mjd), z.mag, 'o', ms=9, color=GREY); a.invert_yaxis(); a.set_ylim(20.6, 15.9); a.set_xlim(2014, 2023.6); a.set_ylabel('magnitude'); a.legend(frameon=False, fontsize=9.5, loc='center left', bbox_to_anchor=(0, .45)); a.set_title('AT 2016isf: four outbursts of one star')
fig.tight_layout(h_pad=1.6, w_pad=1.4); out = sys.argv[1] if len(sys.argv) > 1 else 'figure.png'; fig.savefig(out, dpi=100 if out.endswith('small.png') else 160)
