"""From the public files to the tables of this folder.   python3 measure.py FOLDER_WITH_PUBLIC_FILES
Needs numpy, astropy. File names are those of the archives (MAST TESScut, HEASARC Swift, ESA XMM-Newton, Gaia DR4 DataLink)."""
import sys, io, glob, gzip, zipfile, csv, os, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
warnings.simplefilter('ignore')
R = sys.argv[1].rstrip('/') + '/'; OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
STARS = {'J1742': (265.675807, 18.686620), 'CKLyn': (117.55618, 39.77064), 'J1447': (221.83086, -58.27165), 'J0848': (132.10768, -53.55105), 'J1615': (243.77706, -51.85016)}
GAIA = {'4552045454019968128': 'J1742', '920715064117897216': 'CKLyn', '5879166120570299776': 'J1447'}
P, T0 = 0.3475113, 2460459.9123          # J1742: orbital period (days) and middle of an eclipse (BJD)

def save(name, head, rows):
    with open(OUT + name, 'w', newline='') as f: w = csv.writer(f); w.writerow(head); w.writerows(rows)
    print(name, len(rows))
def cutout(path):
    z = zipfile.ZipFile(path); return fits.open(io.BytesIO(z.read([n for n in z.namelist() if n.endswith('fits')][0])))
def xy_wcs(H):
    c = {H[f'TTYPE{i}']: i for i in range(1, 99) if f'TTYPE{i}' in H}; i, j = c['X'], c['Y']; w = WCS(naxis=2)
    w.wcs.crpix = [H[f'TCRPX{i}'], H[f'TCRPX{j}']]; w.wcs.cdelt = [H[f'TCDLT{i}'], H[f'TCDLT{j}']]; w.wcs.crval = [H[f'TCRVL{i}'], H[f'TCRVL{j}']]; w.wcs.ctype = ['RA---TAN', 'DEC--TAN']
    return w
def events(path, star):
    """Swift XRT photons: east and north offset from the star (arcsec), energy (keV), time, good time intervals"""
    h = fits.open(io.BytesIO(gzip.decompress(open(path, 'rb').read()))); e = h['EVENTS']; d = e.data; w = xy_wcs(e.header); a, b = STARS[star]
    ra, de = w.wcs_pix2world(d['X'].astype(float), d['Y'].astype(float), 1); ok = d['GRADE'] <= 12
    return (((ra - a) * np.cos(np.radians(b)) * 3600)[ok], ((de - b) * 3600)[ok], (d['PI'] * .01)[ok], d['TIME'][ok], [(x, y) for x, y in zip(h['GTI'].data['START'], h['GTI'].data['STOP'])], e.header)

# ---- SWIFT J1742.9+1842: TESS light, four sectors
rows = []; a, b = STARS['J1742']
for s in (26, 52, 53, 79):
    h = cutout(R + f'J1742_s{s:04d}.zip'); d = h[1].data; F = d['FLUX'].astype(float); t = d['TIME'] + 2457000; x, y = WCS(h[2].header).all_world2pix(a, b, 0)
    g = (d['QUALITY'] == 0) & np.isfinite(t) & (np.nansum(F, axis=(1, 2)) != 0); t, F = t[g], F[g]; yy, xx = np.mgrid[:F.shape[1], :F.shape[2]]; r = np.hypot(xx - x, yy - y)
    med = np.nanmedian(F, 0); far = r > 3.2; sky = far & (med < np.nanpercentile(med[far], 30)); bg = np.nanmedian(F[:, sky], 1); f = np.nansum(F[:, r <= 1.8], 1) - (r <= 1.8).sum() * bg
    ok = np.isfinite(f) & ((bg < np.nanpercentile(bg, 85)) if s != 53 else True); t, f = t[ok], f[ok] / np.nanmedian(f[ok])
    if s == 79: n = len(t) // 3 * 3; t, f = t[:n].reshape(-1, 3).mean(1), f[:n].reshape(-1, 3).mean(1)      # 200 s images, three at a time
    rows += [(s, f'{u:.5f}', f'{v:.4f}') for u, v in zip(t, f)]
save('j1742_tess.csv', ['sector', 'bjd', 'flux_over_sector_median'], rows)

# ---- SWIFT J1742.9+1842: Swift XRT, 0.3 to 10 keV, pieces of about 250 s
rows = []; C = SkyCoord(a, b, unit='deg'); geo = EarthLocation.from_geocentric(0, 0, 0, unit='m')
for p in sorted(glob.glob(R + 'sw0004178200*evt.gz')):
    x, y, E, t, gti, H = events(p, 'J1742'); r = np.hypot(x, y); band = (E >= .3) & (E < 10); mj = H['MJDREFI'] + H['MJDREFF']
    for u, v in gti:
        if v - u < 30: continue
        ed = np.linspace(u, v, max(1, round((v - u) / 250)) + 1)
        for q, z in zip(ed[:-1], ed[1:]):
            m = band & (t >= q) & (t < z); T = Time(mj + (q + z) / 2 / 86400, format='mjd', scale='tt', location=geo); bjd = (T.tdb + T.light_travel_time(C)).jd
            rows.append((H['OBS_ID'], H['DATE-OBS'][:10], f'{bjd:.6f}', f'{((bjd - T0) / P + .5) % 1 - .5:.4f}', f'{z - q:.1f}', int((m & (r < 47)).sum()), f'{(m & (r > 120) & (r < 300)).sum() * 47**2 / (300**2 - 120**2):.2f}'))
save('j1742_swift.csv', ['observation', 'date', 'bjd', 'phase', 'seconds', 'photons', 'background'], rows)

# ---- Gaia DR4 velocities (three stars) and light (CK Lyn, J1742)
rows = []
for g, n in GAIA.items():
    for q in csv.DictReader(open(R + g + '_EPOCH_PARAMETERS_RVS_SINGLE.csv')):
        if q['radial_velocity'] and q['rv_validity_flag'].lower() == 'true': rows.append((n, f"{float(q['obs_time_rv']) + 2455197.5:.5f}", f"{float(q['radial_velocity']):.3f}", f"{float(q['radial_velocity_error']):.3f}"))
save('gaia_velocity.csv', ['star', 'bjd', 'km_s', 'error'], rows)
rows = [(f"{float(q['g_obs_time']) + 2455197.5:.5f}", f"{float(q['g_mag']):.4f}") for q in csv.DictReader(open(R + '920715064117897216_EPOCH_PHOTOMETRY.csv')) if q['g_mag'] and q['g_obs_time'] and np.isfinite(float(q['g_mag']))]
save('cklyn_gaia_light.csv', ['bjd', 'g_mag'], rows)

# ---- CK Lyn: flicker within hours in TESS sector 47, and in three ordinary giants
rows = []
for k, n in (('CK', 'CK Lyn'), ('c1', 'giant 1'), ('c3', 'giant 2'), ('c5', 'giant 3')):
    d = cutout(R + k + '_47.zip')[1].data; t = d['TIME'].astype(float); F = d['FLUX'].astype('f4'); ok = (d['QUALITY'] == 0) & np.isfinite(t) & np.isfinite(F).reshape(len(F), -1).all(1); t, F = t[ok], F[ok]
    med = np.median(F[::7], 0); lo = np.percentile(med, 10); bg = np.median(F[:, med <= lo], 1); M = med - lo > .02 * (med.max() - lo); f = F[:, M].sum(1) - bg * M.sum(); f /= np.median(f); h = np.full(len(f), np.nan)
    for s in np.split(np.arange(len(t)), np.where(np.diff(t) > .3)[0] + 1):
        x, y = t[s], f[s]
        for i in range(len(s)):
            if x[i] - x[0] < .6 or x[-1] - x[i] < .6: continue
            m = abs(x - x[i]) < .6; h[s[i]] = y[i] - np.polyfit(x[m] - x[i], y[m], 2)[-1]      # parabola over 1.2 days removed
    nb = max(1, round(1 / 24 / np.median(np.diff(t)))); m = len(h) // nb * nb; H1, T1 = h[:m].reshape(-1, nb).mean(1), t[:m].reshape(-1, nb).mean(1); g = np.isfinite(H1)
    rows += [(n, f'{u + 2457000:.4f}', f'{v * 1e6:.0f}') for u, v in zip(T1[g], H1[g])]
save('cklyn_tess_hourly.csv', ['star', 'bjd', 'ppm'], rows)

# ---- SWIFT J1447.0-5814: Swift UVOT u images of 22 December 2010, seven exposures
def ap(q, w, A, B, rad=5, sc=1.00398):
    px, py = [float(v) for v in w.wcs_world2pix(A, B, 0)]; ix, iy, s = int(px), int(py), 30
    if ix < s or iy < s or ix + s + 1 > q.data.shape[1] or iy + s + 1 > q.data.shape[0]: return (np.nan,) * 4
    c = q.data[iy-s:iy+s+1, ix-s:ix+s+1].astype(float); yy, xx = np.mgrid[iy-s:iy+s+1, ix-s:ix+s+1]; r = np.hypot(xx - px, yy - py) * sc; bg = np.median(c[(r > 14) & (r < 25)]); x0, y0 = px, py
    for _ in range(20): W = np.exp(-((xx-x0)**2 + (yy-y0)**2) / 2 / 1.5**2) * (c - bg); x0, y0 = (W*xx).sum() / W.sum(), (W*yy).sum() / W.sum()
    if np.hypot(x0 - px, y0 - py) > 2.5: x0, y0 = px, py
    m = np.hypot(xx - x0, yy - y0) * sc < rad; n = c[m].sum(); return (n - bg * m.sum()) / q.header['EXPOSURE'], np.sqrt(max(n, 1)) / q.header['EXPOSURE'], (x0 - px) * sc, (y0 - py) * sc
red = list(csv.DictReader(open(OUT + 'j1447_red_stars_gaia.csv'))); W = [(q, WCS(q.header)) for q in fits.open(R + 'sw00041775001uuu_sk.img.gz')[1:]]; rows = []; single = []
for s in red:
    x = np.array([ap(q, w, float(s['ra_deg']), float(s['dec_deg'])) for q, w in W]); n = np.isfinite(x[:, 0]).sum(); m = np.nanmean(x[:, 0]); e = np.sqrt(np.nansum(x[:, 1]**2)) / n
    rows.append((s['gaia_id'], s['bp_mag'], s['bp_rp'], f'{m:.4f}', f'{e:.4f}', f'{18.34 - 2.5 * np.log10(m):.2f}' if m > 3 * e else '', f'{np.hypot(np.nanmean(x[:, 2]), np.nanmean(x[:, 3])):.2f}'))
    if s['gaia_id'] == '5879166120570299776': single = [(q.header['DATE-OBS'], f"{q.header['EXPOSURE']:.0f}", f'{v[0]:.3f}', f'{v[1]:.3f}') for (q, w), v in zip(W, x)]
save('j1447_uvot_u.csv', ['gaia_id', 'bp_mag', 'bp_rp', 'u_counts_per_s', 'error', 'u_mag', 'offset_arcsec'], rows); save('j1447_uvot_u_exposures.csv', ['start_utc', 'seconds', 'u_counts_per_s', 'error'], single)

# ---- X-ray photons of the other stars, counted in the same way for Swift
rows = []
def swift(star, pattern, rad, r1, r2):
    for p in sorted(glob.glob(R + pattern)):
        x, y, E, t, gti, H = events(p, star); r = np.hypot(x, y); f = rad**2 / (r2**2 - r1**2); sec = sum(v - u for u, v in gti)
        for lo, hi in ((.3, 2), (2, 10)):
            m = (E >= lo) & (E < hi); rows.append((star, 'Swift XRT', H['OBS_ID'], H['DATE-OBS'][:10], f'{sec:.0f}', lo, hi, rad, int((m & (r < rad)).sum()), f'{(m & (r > r1) & (r < r2)).sum() * f:.2f}'))
swift('J1447', 'sw00041775001xpcw3po_cl.evt.gz', 35, 70, 180); swift('J0848', '0003582400*evt.gz', 35, 70, 200)
for p in ('sw0003515300[1256]xpcw2po_cl.evt.gz', 'sw0003773100[2345]xpcw3po_cl.evt.gz', 'sw0004282*evt.gz'): swift('J1615', p, 30, 60, 220)
for o in ('0406650101', '0406550101'):
    for cam, code in (('pn', 'PNS001PI'), ('MOS1', 'M1S002MI'), ('MOS2', 'M2S003MI')):
        h = fits.open(io.BytesIO(gzip.decompress(open(R + f'P{o}{code}EVLI0000.FTZ', 'rb').read()))); e = h['EVENTS']; d = e.data; w = xy_wcs(e.header); a, b = STARS['J1615']; px, py = w.all_world2pix(a, b, 1); sc = abs(w.wcs.cdelt[1]) * 3600
        r = np.hypot(d['X'] - px, d['Y'] - py) * sc; E = d['PI'] / 1000.; ok = (d['PATTERN'] <= (4 if cam == 'pn' else 12)) & (d['FLAG'] == 0 if cam == 'pn' else (d['FLAG'] & 0x766a0000) == 0); T = d['TIME']
        if (ok & (r < 70)).sum() < 20: continue                                                                # outside the live chips
        bins = np.arange(T.min(), T.max() + 100, 100); fl = np.histogram(T[ok & (E > 7) & (E < 12) & (r > 60)], bins)[0]; good = (fl > 0) & (fl <= np.percentile(fl[fl > 0], 35) * 1.6)
        q = ok & good[np.clip(((T - T.min()) // 100).astype(int), 0, len(good) - 1)] & (E > 2) & (E < 10)
        rows.append(('J1615', 'XMM-Newton ' + cam, o, e.header['DATE-OBS'][:10], good.sum() * 100, 2, 10, 15, int((q & (r < 15)).sum()), f'{(q & (r > 25) & (r < 70)).sum() * 225 / (70**2 - 25**2):.2f}'))
save('xray_photons.csv', ['star', 'telescope', 'observation', 'date', 'seconds', 'kev_from', 'kev_to', 'radius_arcsec', 'photons', 'background'], rows)
