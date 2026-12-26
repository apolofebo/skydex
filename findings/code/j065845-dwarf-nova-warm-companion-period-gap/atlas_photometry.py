"""Light of the star and of its neighbour (Gaia DR3 5483860049361616000, 12.6 arcsec away) in public ATLAS images.
Needs numpy, scipy, astropy.   usage: python3 atlas_photometry.py FOLDER_WITH_CUTOUTS gaia_dr3.tsv out.csv
  cutouts: https://catch-api.astro.umd.edu/fixed?ra=104.68928&dec=-57.73008&sources=atlas_rio_hurtado (and atlas_sutherland), field
           cutout_url with size=0.045deg, saved as SITE_MJDSTART_FILTER.fits; one image per night (the deepest), and every image
           from 2022-11-17 to 2023-01-18 and around three nights with a slightly bright value
  gaia:    VizieR I/355/gaiadr3, 5 arcmin around the star, columns _r Source RA_ICRS DE_ICRS Gmag RPmag BPmag
In each image all Gaia stars brighter than G 19.5 are fitted together (common shift, width and brightness scale); then the star, its
near neighbours and the sky are fitted with free brightness. Unit: 1 = a star of Gaia magnitude G = 20, so the filters are only
roughly calibrated. Where the star is bright its position is fitted too (arcsec east and north of the Gaia place)."""
import csv, glob, logging, os, re, sys, warnings
import numpy as np
warnings.filterwarnings('ignore'); logging.disable(50)
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from scipy.optimize import least_squares
RA, DEC, NB = 104.68928, -57.73008, (104.69318, -57.73291); S = []
for l in open(sys.argv[2]):
    q = l.rstrip('\n').split('\t')
    try: S.append((float(q[2]), float(q[3]), float(q[4])))
    except (ValueError, IndexError): pass
S = np.array(S); out = []
for f in sorted(glob.glob(os.path.join(sys.argv[1], '**', '*.fits'), recursive=True)):
    h = fits.open(f)[0]; D = h.data.astype(float); w = WCS(h.header); n, m = D.shape; yy, xx = np.mgrid[0:n, 0:m]
    x, y = w.all_world2pix(S[:, 0], S[:, 1], 0); X, Y = [float(v) for v in w.all_world2pix(RA, DEC, 0)]
    if not (8 < X < m - 8 and 8 < Y < n - 8): continue
    g = lambda cx, cy, s: np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / 2 / s ** 2) / (2 * np.pi * s ** 2)
    sky = np.median(D); rms = 1.4826 * np.median(abs(D - sky)); up = np.clip(D - sky, 0, None)
    B = np.where((S[:, 2] < 17.6) & (S[:, 2] > 12.5) & (x > 6) & (x < m - 6) & (y > 6) & (y < n - 6))[0]
    A = np.where((x > -3) & (x < m + 3) & (y > -3) & (y < n + 3) & (S[:, 2] < 19.5))[0]; fl = 10 ** (-.4 * (S[:, 2] - 20))
    if len(B) < 3: continue
    near = np.zeros((n, m), bool)
    for i in B: near |= np.hypot(xx - x[i], yy - y[i]) < 5
    e = np.sqrt(rms ** 2 + up / 1.9 + (.03 * up) ** 2); mod = lambda p: p[0] * sum(fl[i] * g(x[i] + p[1], y[i] + p[2], p[3]) for i in A) + p[4]
    a, dx, dy, s, b = least_squares(lambda p: ((mod(p) - D) / e)[near], [max(1, up[near].sum() / fl[B].sum()), 0, 0, 1.3, sky], loss='soft_l1', max_nfev=25).x; s = abs(s)
    if not .6 < s < 4 or a <= 0 or np.hypot(dx, dy) > 1.5: continue
    r = np.hypot(x - X, y - Y); box = np.hypot(xx - X, yy - Y) < 9
    loc = [i for i in A if .5 < r[i] < 14 and S[i, 2] < 19]; far = [i for i in A if r[i] >= 14]
    R = D - (a * sum(fl[i] * g(x[i] + dx, y[i] + dy, s) for i in far) if far else 0); W = 1 / np.sqrt(rms ** 2 + up / 1.9)[box]
    M = np.array([g(X + dx, Y + dy, s)[box]] + [g(x[i] + dx, y[i] + dy, s)[box] for i in loc] + [np.ones(box.sum())]).T * W[:, None]
    C = np.linalg.inv(M.T @ M); c = C @ (M.T @ (R[box] * W)); F, eF = c[0] / a, C[0, 0] ** .5 / a
    k = [j for j, i in enumerate(loc) if np.hypot((S[i, 0] - NB[0]) * .534, S[i, 1] - NB[1]) * 3600 < 1]; k = k[0] + 1 if k else None; pos = ('', '')
    if F / eF > 20:
        rest = sum(cc * g(x[i] + dx, y[i] + dy, s) for cc, i in zip(c[1:-1], loc))
        p = least_squares(lambda p: ((p[0] * g(X + dx + p[1], Y + dy + p[2], s) + rest + p[3] - R) / np.sqrt(rms ** 2 + up / 1.9))[box], [c[0], 0, 0, c[-1]]).x
        r1, d1 = w.all_pix2world(X + p[1], Y + p[2], 0); pos = ('%.2f' % ((r1 - RA) * np.cos(np.radians(DEC)) * 3600), '%.2f' % ((d1 - DEC) * 3600))
    q = re.search(r'(\w{3})_([\d.]+)_(\w)\.fits', os.path.basename(f)).groups()
    out.append((q[0], '%.5f' % (float(q[1]) + 15 / 86400), q[2], '%.2f' % F, '%.2f' % eF, '%.2f' % (c[k] / a) if k else '', '%.2f' % (C[k, k] ** .5 / a) if k else '', '%.1f' % (s * 2.355 * 1.86), *pos))
out.sort(key=lambda r: float(r[1]))
t = Time([float(r[1]) for r in out], format='mjd', scale='utc', location=EarthLocation.from_geodetic(-70.76, -30.47, 1575))   # one site is good to 0.04 s
bjd = (t.tdb + t.light_travel_time(SkyCoord(RA, DEC, unit='deg'))).jd - 2457000; out = [(*r[:2], '%.5f' % b, *r[2:]) for r, b in zip(out, bjd)]
with open(sys.argv[3], 'w', newline='') as f:
    o = csv.writer(f); o.writerow('site,mjd_mid_utc,bjd_tdb_minus_2457000,filter,flux_g20,err,neighbour_flux_g20,neighbour_err,fwhm_arcsec,east_arcsec,north_arcsec'.split(',')); o.writerows(out)
print(len(out), 'images')
