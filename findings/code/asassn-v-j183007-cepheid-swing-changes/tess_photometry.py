"""Measures the star on the TESS full-frame images (MAST TESScut), sectors 80 and 92 -> tess.csv
Usage: python3 tess_photometry.py [folder with the cutouts <sector>.fits]   (downloads about 50 MB if the folder is empty; needs numpy, astropy)
Light inside circles of 1.5, 2.5 and 3.5 pixels, minus the 8th percentile of the small image, averaged over half an hour. Times: Sun-centred (TESScut corrects to the chip centre: good to about a minute)."""
import sys, os, io, zipfile, time, warnings, urllib.request, numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
D = sys.argv[1] if len(sys.argv) > 1 else 'cutouts'; os.makedirs(D, exist_ok=True); RA, DE, N, out = 277.532721, -12.668930, 9, []
for s in (80, 92):
    f = f'{D}/{s}.fits'
    if not os.path.exists(f):
        u = f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DE}&y={N}&x={N}&units=px&sector={s}'; z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'archive-client/1.0'}), timeout=400).read())); open(f, 'wb').write(z.read(z.namelist()[0])); time.sleep(2)
    h = fits.open(f); d = h[1].data; x0, y0 = WCS(h[2].header).all_world2pix(RA, DE, 0); k = (d['QUALITY'] == 0) & np.isfinite(d['TIME']); t = d['TIME'][k].astype(float) + 56999.5; F = d['FLUX'][k].astype(float).reshape(k.sum(), -1); g = np.isfinite(F).all(1); t, F = t[g], F[g]
    yy, xx = np.mgrid[:N, :N]; r = np.hypot(xx - x0, yy - y0).ravel(); sky = np.percentile(F, 8, axis=1); A = [(F - sky[:, None])[:, r < q].sum(1) for q in (1.5, 2.5, 3.5)]; b = np.unique(np.floor(t * 48), return_inverse=True)[1]; m = np.bincount(b); ok = m >= 3; T, *A = [(np.bincount(b, v) / m)[ok] for v in [t] + A]
    print('sector', s, ok.sum(), 'half hours, medians', [round(float(np.median(a))) for a in A]); out += ['%d,%.4f,%.1f,%.1f,%.1f' % (s, *v) for v in zip(T, *A)]
    P = 5.2306; w = (T > 0); X = np.array([np.ones(len(T)), T - T.mean(), np.cos(2 * np.pi * T / P), np.sin(2 * np.pi * T / P)]).T; G = np.array([(np.bincount(b, F[:, i] - sky) / m)[ok] for i in range(N * N)]).T; c = np.linalg.lstsq(X, G, rcond=None)[0]; V = np.hypot(c[2], c[3]).reshape(N, N); near = (np.hypot(xx - x0, yy - y0) < 2); print('  light that varies: centre off the star by %.2f, %.2f pixels' % ((V * near * xx).sum() / (V * near).sum() - x0, (V * near * yy).sum() / (V * near).sum() - y0))
open('tess.csv', 'w').write('sector,mjd_sun,flux_r15,flux_r25,flux_r35\n' + '\n'.join(out) + '\n')
