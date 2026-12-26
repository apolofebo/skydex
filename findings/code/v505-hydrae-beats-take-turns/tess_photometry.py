"""Makes tess.csv and tess_position.csv from public TESS cutouts (about 100 MB from MAST TESScut, kept in memory).
python3 tess_photometry.py outdir     needs numpy, astropy, requests"""
import csv, io, os, sys, time, zipfile
import numpy as np, requests
from astropy.io import fits
from astropy.wcs import WCS
RA, DEC, WAVES = 132.519764, -1.502413, [1 / .3616, 1 / .3679, 1 / .3458]; N = 13; OUT, POS = [], []

def cutout(sector):
    q = requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut', params=dict(ra=RA, dec=DEC, x=N, y=N, units='px', sector=sector), headers={'User-Agent': 'archive-client/1.0'}, timeout=300); z = zipfile.ZipFile(io.BytesIO(q.content)); h = fits.open(io.BytesIO(z.read(z.namelist()[0]))); d = h[1].data
    x, y = WCS(h[2].header).all_world2pix(RA, DEC, 0); g = (d['QUALITY'] == 0) & np.isfinite(d['TIME']) & np.isfinite(d['FLUX'].sum((1, 2))); t, F = d['TIME'][g].astype(float), d['FLUX'][g].astype(float)
    u, i = np.unique(np.floor(t * 48), return_inverse=True); m = np.bincount(i); A = np.zeros((len(u), N, N)); np.add.at(A, i, F); return np.bincount(i, t) / m + 56999.5, A / m[:, None, None], float(x), float(y)   # half-hour averages, modified Julian date

def waves(t, F): return np.array([g(2 * np.pi * f * (t - t.mean())) for f in F for g in (np.cos, np.sin)]).T
for sector in (8, 34, 61, 88):
    t, F, x0, y0 = cutout(sector); yy, xx = np.mgrid[:N, :N]; r = np.hypot(xx - x0, yy - y0); med = np.median(F, 0); sky = np.median(F[:, (r > 3) & (med < np.percentile(med, 45))], 1); k = sky < np.median(sky) + 6 * 1.4826 * np.median(abs(sky - np.median(sky))) + 20
    t, A = t[k], (F - sky[:, None, None])[k]; y = A[:, r < 1.6].sum(1); far = A[:, r > 3.2]; far = far - far.mean(0); u = np.linalg.svd(far / np.maximum(far.std(0), 1e-9), full_matrices=False)[0][:, :4]; X = list((u / u.std(0)).T)
    part = np.r_[0, np.cumsum(np.diff(t) > .7)]                                                          # slow drifts: one low polynomial per uninterrupted stretch
    for p in np.unique(part):
        i = part == p; s = (t - t[i].mean()) / max(np.ptp(t[i]), 1); X += [np.where(i, s ** n, 0) for n in range(max(1, int(np.ptp(t[i]) / 3) + 1) + 1)]
    X = np.array(X).T; H = np.c_[X, waves(t, WAVES + [WAVES[0] + WAVES[1]])]; k = np.ones(len(t), bool)
    for _ in range(6): c = np.linalg.lstsq(H[k], y[k], rcond=None)[0]; e = y - H @ c; k = abs(e) < 4 * 1.4826 * np.median(abs(e[k]))
    flux = y - X @ c[:X.shape[1]]; OUT += [(sector, f'{a:.5f}', f'{b:.4f}') for a, b in zip(t[k], flux[k])]
    # where in the image does each beat come from? strength in every pixel, light centre within two pixels of the star
    M = np.linalg.lstsq(H[k], A[k].reshape(k.sum(), -1), rcond=None)[0][X.shape[1]:]; q = r < 2.1; best = c[X.shape[1]:]; row = [sector]
    for j in range(3): v = (M[2 * j] * best[2 * j] + M[2 * j + 1] * best[2 * j + 1]) / np.hypot(best[2 * j], best[2 * j + 1]); v = v.reshape(N, N)[q]; row.append(f'{np.hypot((v * xx[q]).sum() / v.sum() - x0, (v * yy[q]).sum() / v.sum() - y0):.2f}')
    POS.append(row); print(row, len(t), k.sum(), flush=True); time.sleep(5)
os.makedirs(sys.argv[1], exist_ok=True)
for name, head, rows in (('tess.csv', ('sector', 'time', 'flux'), OUT), ('tess_position.csv', ('sector', 'pixels_0.362', 'pixels_0.368', 'pixels_0.346'), POS)):
    with open(os.path.join(sys.argv[1], name), 'w', newline='') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)
