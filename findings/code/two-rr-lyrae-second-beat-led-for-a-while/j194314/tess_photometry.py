"""Light of the star in the TESS cutouts -> tess.csv (needs numpy and astropy; the cutouts are not kept here).
python3 tess_photometry.py <folder with cut_54.zip and cut_81.zip from MAST TESScut, 11 x 11 pixels>"""
import csv, io, os, sys, zipfile
import numpy as np
from astropy.io import fits
HERE = os.path.dirname(os.path.abspath(__file__)); O = []; M = []; FU, FV = 1 / .31248, 1 / .32116
wave = lambda x, f: np.stack([np.cos(2 * np.pi * f * x), np.sin(2 * np.pi * f * x)], 1)
def slow(t, step=1.5):
    """straight pieces between knots 1.5 days apart, separately for each stretch without a gap of 0.4 days"""
    ed = np.r_[0, np.where(np.diff(t) > .4)[0] + 1, len(t)]; C = []
    for i, j in zip(ed[:-1], ed[1:]):
        if j - i < 12: continue
        k = np.arange(t[i] - 1e-6, t[j - 1] + step, step); L = np.maximum(1 - abs(t[i:j, None] - k[None]) / step, 0); L = L[:, L.sum(0) > 4]; B = np.zeros((len(t), L.shape[1])); B[i:j] = L; C.append(B)
    return np.hstack(C)
for s in (54, 81):
    z = zipfile.ZipFile(os.path.join(sys.argv[1], f'cut_{s}.zip')); d = fits.open(io.BytesIO(z.read(z.namelist()[0])))[1].data; F = d['FLUX'].astype(float); ok = (d['QUALITY'] == 0) & np.isfinite(d['TIME']) & np.isfinite(F[:, 5, 5]) & (F[:, 5, 5] != 0); t = d['TIME'][ok] + 56999.5; F = F[ok].reshape(ok.sum(), -1)
    b = np.unique(np.floor(t * 48), return_inverse=True)[1]; n = np.bincount(b); T = np.bincount(b, t) / n; Y = np.stack([np.bincount(b, F[:, j]) for j in range(F.shape[1])], 1) / n[:, None]; med = np.median(Y, 0); faint = med < np.percentile(med, 45); bg = np.median(Y[:, faint] - med[faint], 1)
    y = Y[:, 6 * 11 + 6] - bg; k = (bg < 45) & (abs(y - np.median(y)) < 400)                    # the pixel of the star farthest from the bright star 38 arcsec away
    for _ in range(6):
        S = slow(T[k]); g = S.sum(1) > .2; i = np.where(k)[0][g]; S = S[g]; x = T[i] - T[i].mean(); X = np.hstack([S] + [wave(x, f) for f in (FU, FV, 2 * FU, 2 * FV, FU + FV)]); c = np.linalg.lstsq(X, y[i], rcond=None)[0]; r = y[i] - X @ c; h = abs(r) < 4 * 1.4826 * np.median(abs(r)); k = np.zeros(len(T), bool); k[i[h]] = True
    i, S, c0 = i[h], S[h], c[:S.shape[1]]; base = S @ c0; O += [dict(sector=s, time=f'{a:.5f}', flux=f'{q:.3f}', flat=f'{q - p:.3f}') for a, q, p in zip(T[i], y[i], base)]
    # where on the detector do the two beats swing?
    Z = Y[i] - bg[i, None]; X = np.hstack([S, wave(x[h], FU), wave(x[h], FV)]); C = np.linalg.lstsq(X, Z, rcond=None)[0]; m = S.shape[1]; yy, xx = np.mgrid[:11, :11]; box = (abs(yy - 5.5) < 2) & (abs(xx - 5.5) < 2)
    for lab, q in (('0.3125', m), ('0.3212', m + 2)):
        W = C[q:q + 2]; ref = W[:, 6 * 11 + 6]; a = 2 * (W.T @ ref / np.hypot(*ref)).reshape(11, 11); M.append(dict(sector=s, beat=lab, column=round((a * box * xx).sum() / (a * box).sum(), 2), row=round((a * box * yy).sum() / (a * box).sum(), 2), **{f'r{u}c{v}': round(a[u, v], 2) for u in range(4, 8) for v in range(4, 8)}))
    print(s, 'points', len(i), 'rms', round(r[h].std(), 2), M[-2:])
for n, Q in (('tess.csv', O), ('tess_place.csv', M)):
    with open(os.path.join(HERE, n), 'w', newline='') as f: w = csv.DictWriter(f, list(Q[0])); w.writeheader(); w.writerows(Q)
