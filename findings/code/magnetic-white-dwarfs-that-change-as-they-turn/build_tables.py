"""From the public files to the tables in this folder. Needs numpy and astropy, and the files listed in README.md in a folder RAW (first argument)."""
import sys, os, csv, json, numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
import astropy.units as u
RAW, OUT = sys.argv[1], os.path.dirname(os.path.abspath(__file__))
STARS = {'SDSS J1630+2724': (247.653394, 27.414302), 'CSO 572': (228.925508, 32.964475), 'WD J1838-4113': (279.711830, -41.226220),
         'J0452-0228': (73.242058, -2.475890), 'J1518-1646': (229.613335, -16.774207), 'J0915-2747': (138.923440, -27.784608), 'J0000+6418': (0.035411, 64.306148),
         'J2044+1610': (311.109257, 16.172999), 'J0223+2329': (35.956408, 23.496134), 'J2038+4756': (309.715953, 47.938230)}
GAIA = {'WD J1838-4113': '6722639595190126208', 'J0452-0228': '3225510887289102976', 'J1518-1646': '6259118890581848320', 'J0915-2747': '5637481099576026624', 'J0000+6418': '431738019645116416',
        'J2044+1610': '1811050274070745856', 'J0223+2329': '101721906654414592', 'J2038+4756': '2167679271424582912'}
SITE = dict(palomar=(-116.863, 33.356, 1712), apo=(-105.820, 32.780, 2788), kitt=(-111.600, 31.960, 2120))
SITE = {k: EarthLocation.from_geodetic(a*u.deg, b*u.deg, c*u.m) for k, (a, b, c) in SITE.items()}
def bjd(mjd, star, site):
    """middle of the exposure, UTC, to barycentric time (TDB), as MJD"""
    t = Time(mjd, format='mjd', scale='utc', location=SITE[site]); return (t.tdb + t.light_travel_time(SkyCoord(*STARS[star], unit='deg'))).mjd
def write(name, head, rows):
    with open(os.path.join(OUT, name), 'w', newline='') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)
    print(name, len(rows), 'rows', os.path.getsize(os.path.join(OUT, name))//1000, 'kB')
def sdss_exposures(fn):
    """single 15-minute exposures of an SDSS or BOSS file: (first letter of the camera arm, middle of the exposure, wavelength, flux, inverse variance)"""
    for x in fits.open(os.path.join(RAW, fn))[4:]:
        if x.data is None or 'loglam' not in [c.lower() for c in x.data.names]: continue
        h, d = x.header, x.data; yield x.name, float(h['TAI-BEG'])/86400 + h['EXPTIME']/172800, h['EXPTIME'], 10**d['loglam'].astype(float), d['flux'].astype(float), d['ivar'].astype(float)
def spectra(star, files, lo, hi):
    rows, log = [], []
    for inst, fn in files:
        if fn.endswith('.npz'):
            z = np.load(os.path.join(RAW, fn)); L = [('R', float(np.mean(z['mjd'])) + float(np.mean(z['expt']))/172800, float(np.sum(z['expt'])), z['Rw'], z['Rf'], z['Rv'], 'kitt')]
            if hi > z['Rw'].max(): L.append(('Z', L[0][1], L[0][2], z['Zw'], z['Zf'], z['Zv'], 'kitt'))
        elif fn.startswith('sv'):
            h = fits.open(os.path.join(RAW, fn)); d = h[1].data; L = [('R', SV[fn], 900., 10**d['LOGLAM'].astype(float), d['FLUX'].astype(float), d['IVAR'].astype(float), 'apo')]
        else: L = [(n[0], m, e, w, f, v, 'apo') for n, m, e, w, f, v in sdss_exposures(fn) if n[0] == 'R']
        for arm, m, e, w, f, v, site in L:
            if arm == 'Z': key = log[-1][0]
            else: key = '%s-%d' % (''.join(c for c in star if c.isdigit())[:4] if star != 'CSO 572' else '572', len(log)+1); log.append((key, star, inst, Time(m, format='mjd').iso[:16], '%.5f' % bjd(m, star, site), '%.0f' % e))
            k = (w > lo) & (w < hi) & (v > 0) & np.isfinite(f)
            if arm == 'Z': k &= w > last
            last = w[k].max(); rows += [(key, '%.2f' % a, '%.3f' % b, '%.3f' % c) for a, b, c in zip(w[k], f[k], v[k]**-.5)]
    return log, rows
SV = {'sv-1630-60119.fits': 60119.30472}
if __name__ == '__main__':
    A = spectra('SDSS J1630+2724', [('SDSS', 'spec-1408-52822-0547.fits'), ('BOSS', 'spec-5005-55751-0254.fits'), ('DESI', 'desi_J1630_mainbright.npz'), ('SDSS-V (BOSS)', 'sv-1630-60119.fits')], 5950, 7600)
    B = spectra('CSO 572', [('BOSS', 'spec-4720-55691-0160.fits'), ('DESI', 'desi_J1515_mainbright.npz')], 5900, 7600)
    write('exposures.csv', ['exposure', 'star', 'instrument', 'middle_utc', 'middle_bjd_tdb_minus_2400000.5', 'seconds'], A[0] + B[0])
    write('spectra_j1630.csv', ['exposure', 'wavelength_angstrom', 'flux', 'error'], A[1]); write('spectra_cso572.csv', ['exposure', 'wavelength_angstrom', 'flux', 'error'], B[1])
    d = fits.open(os.path.join(RAW, 'J0452-0228.fits'))[1].data; w = 10**d['LOGLAM'].astype(float); v = d['IVAR'].astype(float); k = (w > 3750) & (w < 7000) & (v > 0)
    write('spectrum_j0452.csv', ['wavelength_angstrom', 'flux', 'error'], [('%.2f' % a, '%.3f' % b, '%.3f' % c) for a, b, c in zip(w[k], d['FLUX'][k].astype(float), v[k]**-.5)])
    rows = []
    for star in ['SDSS J1630+2724', 'CSO 572', 'J0452-0228', 'J1518-1646', 'J0915-2747', 'J0000+6418', 'J2044+1610', 'J0223+2329', 'J2038+4756']:
        J = json.load(open(os.path.join(RAW, 'ztf_%s.json' % star.split()[-1].replace('+2724', '')))); S = {}
        for k, x in J.items():
            if star == 'CSO 572' and k not in ('677106100001292', '677206100018573', '677306100021768', '1675115200015151', '1675215200018902'): continue      # the other sources belong to a neighbour 3.8 arcsec away
            a = np.array([(q['mjd'], q['mag'], q['magerr']) for q in x['lc']])
            if len(a) >= 15: S.setdefault(x['meta']['filter'][1], []).append(a)
        for b in 'gri':
            if b not in S: continue
            L = sorted(S[b], key=lambda a: -len(a)); ref = np.median(L[0][:, 1]); L = [np.c_[a[:, 0], a[:, 1] + ref - np.median(a[:, 1]), a[:, 2]] for a in L if abs(np.median(a[:, 1]) - ref) < .7]
            a = np.concatenate(L); f = 10**(-.4*(a[:, 1] - 23.9)); e = f*a[:, 2]*.921; s = 1.48*np.median(abs(f - np.median(f))); k = (abs(f - np.median(f)) < 6*s) & (e < 3*np.median(e))
            t = bjd(a[k, 0] + 15/86400, star, 'palomar'); o = np.argsort(t); rows += [(star, b, '%.5f' % t[i], '%.2f' % f[k][i], '%.2f' % e[k][i]) for i in o]
    for name, single in (('ztf_points_two_stars.csv', True), ('ztf_points_pairs.csv', False)): write(name, ['star', 'filter', 'bjd_tdb_minus_2400000.5', 'flux_microjansky', 'error'], [r for r in rows if (r[0] in ('SDSS J1630+2724', 'CSO 572')) == single])
    rows = []
    for star, sid in GAIA.items():
        z = np.load(os.path.join(RAW, 'gaia_%s.npz' % sid))
        for b, zp, jy in (('g', 25.6874, 3229), ('bp', 25.3386, 3552), ('rp', 24.7479, 2555)):
            t, f, e = (np.asarray(z[b+q], float) for q in ('_obs_time', '_flux', '_flux_error')); k = np.isfinite(t+f+e) & (e > 0); t, f, e = t[k], f[k], e[k]; s = 1.48*np.median(abs(f-np.median(f))); k = (abs(f-np.median(f)) < 6*s) & (e < 4*np.median(e)); c = jy*1e6*10**(-.4*zp)
            t = t + 55197 - 1.550519768e-8*(t + 55197 + 2400000.5 - 2443144.5)      # Gaia's barycentric time (TCB) to TDB
            rows += [(star, b.upper(), '%.5f' % x, '%.2f' % (y*c), '%.2f' % (r*c)) for x, y, r in zip(t[k], f[k], e[k])]
    write('gaia_points.csv', ['star', 'band', 'bjd_tdb_minus_2400000.5', 'flux_microjansky', 'error'], rows)
