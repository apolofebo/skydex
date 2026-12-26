"""Recompute the numbers of skydex entry ztf-galactic-plane-dimming-candidates-hendrik (object ZTF 640208100066819) and the figures.
Inputs (this directory): ztf_dr24_lightcurve.csv, gaia_dr4_epoch_photometry.csv, ztf_alerts_alerce.csv
Usage: python3 analyze_object.py   (writes lightcurve.png and folded.png next to this script)"""
import os, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__))
d = pd.read_csv(f'{H}/ztf_dr24_lightcurve.csv')
d = d[(d.catflags == 0) & (d.magerr < 0.25) & (d.mag < d.limitmag - 0.2)].copy(); d = d[d.groupby('oid').mag.transform('size') >= 25]
d['dm'] = d.mag - d.groupby('oid').mag.transform('median'); r = d[d.filtercode == 'zr']
print('ZTF r median %.2f, N=%d, MJD %.0f-%.0f; IQR %.3f mag' % (r.mag.median(), len(r), r.mjd.min(), r.mjd.max(), np.subtract(*np.percentile(r.dm, [75, 25]))))
cs, deps = [], []
for t0 in (59440, 59929, 60424, 60916):
    x = r[(r.mjd > t0 - 20) & (r.mjd < t0 + 30)]; y = x[x.dm > 0.15]
    cs.append(np.sum(y.mjd * y.dm) / np.sum(y.dm)); deps.append(x.dm.max())
cs = np.array(cs); n = np.arange(len(cs)); p, cov = np.polyfit(n, cs, 1, cov=True)
P, T0 = p; eP = np.sqrt(cov[0, 0])
print('eclipse centroids (MJD):', cs.round(2), ' max depths r:', np.round(deps, 2))
print('P = %.1f +- %.1f d, T0 = %.2f, residuals %s' % (P, eP, T0, (cs - np.polyval(p, n)).round(1)))
print('predicted earlier mid-eclipses:', [round(T0 + k * P, 1) for k in range(-6, 0)])
G = pd.read_csv(f'{H}/gaia_dr4_epoch_photometry.csv'); G['mjd'] = G.g_obs_time + 55197.0; G = G[np.isfinite(G.g_mag)]
G['dm'] = G.g_mag - G.g_mag.median(); G['ph'] = ((G.mjd - T0) / P + 0.5) % 1 - 0.5
G['rp_dm'] = G.rp_mag - G.rp_mag.median()
inn = G[np.abs(G.ph * P) < 15]; out = G[np.abs(G.ph * P) >= 15]
print('Gaia DR4 G: N=%d; in-eclipse (|t-tmid|<15 d): N=%d, dG=%s at t-tmid=%s d, dRP=%s' % (len(G), len(inn), inn.dm.round(2).tolist(), (inn.ph * P).round(1).tolist(), inn.rp_dm.round(2).tolist()))
print('Gaia out of eclipse: max dG %+.3f, MAD %.3f' % (out.dm.max(), 1.4826 * np.median(np.abs(out.dm))))
print('rank of in-eclipse Gaia points among all (1 = faintest):', sorted(G.dm.rank(ascending=False)[inn.index].astype(int).tolist()))
A = pd.read_csv(f'{H}/ztf_alerts_alerce.csv'); A['t_rel'] = ((A.mjd - T0) / P + 0.5) % 1 * P - 0.5 * P
print('ZTF alerts:', A[['mjd', 'isdiffpos', 'magpsf', 'distnr', 't_rel']].round(2).to_dict('records'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(9, 4.2))
ax.plot(r.mjd, r.dm, '.', ms=2.5, color='#c8432b', label='ZTF r (DR24)'); ax.plot(G.mjd, G.dm, 'o', ms=3.5, mfc='none', color='#1f6fb4', label='Gaia DR4 G (epoch)')
for k in range(-6, 4): ax.axvline(T0 + k * P, color='0.8', lw=0.8, zorder=0)
ax.invert_yaxis(); ax.axhline(0, color='k', lw=0.5); ax.set_xlabel('MJD (grey lines: predicted mid-eclipse, P = %.1f d)' % P); ax.set_ylabel('Δmag (fainter down)')
ax.set_title('ZTF J195301.46+260113.1 = Gaia DR3 2026856334708296704', fontsize=10); ax.legend(fontsize=7, loc='lower left'); fig.tight_layout(); fig.savefig(f'{H}/lightcurve.png', dpi=110)
fig, ax = plt.subplots(figsize=(9, 4.2)); rp = ((r.mjd - T0) / P + 0.5) % 1 - 0.5
ax.plot(rp * P, r.dm, '.', ms=3, color='#c8432b', label='ZTF r 2018-2025'); ax.plot(G.ph * P, G.dm, 's', ms=4.5, mfc='none', color='#1f6fb4', label='Gaia DR4 G 2014-2020')
ax.set_xlim(-60, 60); ax.invert_yaxis(); ax.axhline(0, color='k', lw=0.5); ax.set_xlabel('days from mid-eclipse (P = %.1f d)' % P); ax.set_ylabel('Δmag (fainter down)')
ax.legend(fontsize=7, loc='lower left'); fig.tight_layout(); fig.savefig(f'{H}/folded.png', dpi=110); print('figures written')
