"""Recompute the numbers of skydex entry ztf-galactic-plane-dimming-candidates-hendrik (object ZTF 686213300121228, lead) and the light-curve figure.
Inputs (this directory): ztf_dr24_lightcurve.csv, gaia_dr4_epoch_photometry.csv, ztf_alerts_alerce.csv, ztf_bright_neighbour_686213300059611.csv
Usage: python3 analyze_object.py   (writes lightcurve.png next to this script)"""
import os, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__))
def clean(d):
    d = d[(d.catflags == 0) & (d.magerr < 0.25) & (d.mag < d.limitmag - 0.2)].copy()
    d = d[d.groupby('oid').mag.transform('size') >= 25]
    d['dm'] = d.mag - d.groupby('oid').mag.transform('median'); return d
z = clean(pd.read_csv(f'{H}/ztf_dr24_lightcurve.csv'))
r, g = z[z.filtercode == 'zr'], z[z.filtercode == 'zg']
print('ZTF r median %.2f, g median %.2f, N(r)=%d N(g)=%d, MJD %.0f-%.0f' % (r.mag.median(), g.mag.median(), len(r), len(g), z.mjd.min(), z.mjd.max()))
print('baseline IQR r = %.3f mag' % np.subtract(*np.percentile(r.dm, [75, 25])))
for name, a, b in [('2022', 59700, 59790), ('2023', 60120, 60200), ('2024', 60360, 60400)]:
    x = r[(r.mjd > a) & (r.mjd < b)]; dim = x[x.dm > 0.2]
    gx = g[(g.mjd > a) & (g.mjd < b)]
    print(f'{name}: r max depth {x.dm.max():.2f} mag, r points >0.2 mag: {len(dim)}, span {dim.mjd.min():.1f}-{dim.mjd.max():.1f}; g max depth {gx.dm.max() if len(gx) else float("nan"):.2f}')
# periodicity test of the ZTF event spacing
for P in (211, 422):
    hits = []
    for k in range(-6, 7):
        t = 60157 + k * P; w = r[(r.mjd > t - 15) & (r.mjd < t + 15)]
        if len(w) >= 4: hits.append((t, round(float(w.dm.max()), 2)))
    print(f'P={P} d: covered predicted epochs (t, max depth):', hits)
nb = clean(pd.read_csv(f'{H}/ztf_bright_neighbour_686213300059611.csv')); nr = nb[nb.filtercode == 'zr']
for a, b in [(59700, 59790), (60120, 60200)]:
    w = nr[(nr.mjd > a) & (nr.mjd < b)]; print(f'bright neighbour (r={nr.mag.median():.2f}, 4.8") during {a}-{b}: N={len(w)}, dm range {w.dm.min():+.2f}..{w.dm.max():+.2f}')
A = pd.read_csv(f'{H}/ztf_alerts_alerce.csv')
print('ZTF alerts:', len(A), 'negative:', int((A.isdiffpos.astype(str).isin(['-1', 'f', 'False', 'false'])).sum()), 'max distnr %.2f"' % A.distnr.max(), 'MJD', A.mjd.round(1).tolist())
G = pd.read_csv(f'{H}/gaia_dr4_epoch_photometry.csv'); G['mjd'] = G.g_obs_time + 55197.0; G = G[np.isfinite(G.g_mag)]; G['dm'] = G.g_mag - G.g_mag.median()
ep = G[(G.mjd > 57050) & (G.mjd < 57510)]
print('Gaia DR4: N=%d, MJD %.0f-%.0f; 2015-02..2016-04 (MJD 57050-57510): N=%d, median dG=%+.2f, max %+.2f; 2017 (57800-57950) median %+.2f; rest median %+.2f' % (
    len(G), G.mjd.min(), G.mjd.max(), len(ep), ep.dm.median(), ep.dm.max(), G[(G.mjd > 57800) & (G.mjd < 57950)].dm.median(), G[(G.mjd > 57950)].dm.median()))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(9, 4.6))
ax.plot(r.mjd, r.dm, '.', ms=2.5, color='#c8432b', label='ZTF r (DR24)'); ax.plot(g.mjd, g.dm, '.', ms=2.5, color='#2e8b57', label='ZTF g (DR24)')
ax.plot(G.mjd, G.dm, 'o', ms=3.5, mfc='none', color='#1f6fb4', label='Gaia DR4 G (epoch)')
ax.plot(A.mjd, np.full(len(A), -0.35), 'v', color='k', ms=5, label='ZTF alert (negative difference)')
ax.invert_yaxis(); ax.axhline(0, color='k', lw=0.5); ax.set_xlabel('MJD'); ax.set_ylabel('Δmag relative to median (fainter down)')
ax.set_title('ZTF J200442.48+354906.8 = Gaia DR3 2059090888914864256', fontsize=10); ax.legend(fontsize=7, loc='lower left')
fig.tight_layout(); fig.savefig(f'{H}/lightcurve.png', dpi=110); print('figure written')
