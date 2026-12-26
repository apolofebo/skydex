"""Light curves of the star and of 8 empty places from public TESS images (needs numpy, scipy, astropy).
usage: python3 tess_photometry.py OUTPUT_FOLDER SECTOR [SECTOR ...]      (then make_tables.py)
Fetches a 13 x 13 pixel cutout per sector from MAST TESScut. In every image, minus the sector's median image of the quiet days, one
weighted linear fit gives: a point source at the place (Gaussian, sigma 0.66 pixel), a smooth curved sky, and the drift of the camera
(gradients of the median image). Times: the barycentric correction in the file is replaced by the star's own (4 to 58 s different)."""
import io, sys, urllib.request, zipfile
import numpy as np, astropy.units as u
from astropy.coordinates import get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from scipy.special import erf
RA, DEC, N = 271.96439858, 65.15986316, 13
OUTBURST = {48: (2620.2, 2627), 85: (3613.2, 3622)}
PLACES = [(0, 0)] + [(4.2 * np.cos(a), 4.2 * np.sin(a)) for a in np.arange(8) * np.pi / 4 + .2]
r, d = np.radians([RA, DEC]); star = np.array([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)])
def point(x0, y0, s=.66):
    i = np.arange(N); g = lambda c: .5 * (erf((i - c + .5) / 2 ** .5 / s) - erf((i - c - .5) / 2 ** .5 / s)); return np.outer(g(y0), g(x0))
Y, X = np.mgrid[:N, :N]
for s in map(int, sys.argv[2:]):
    url = f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DEC}&y={N}&x={N}&units=px&sector={s}'
    z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(url, timeout=600).read()))
    h = fits.open(io.BytesIO(z.read(z.namelist()[0]))); D = h[1].data; t = np.asarray(D['TIME'], float); F = np.asarray(D['FLUX'], float); tc = np.asarray(D['TIMECORR'], float)
    ok = np.isfinite(t) & (np.asarray(D['QUALITY']) == 0) & np.isfinite(F).all((1, 2)); t, F, tc = t[ok], F[ok], tc[ok]
    x0, y0 = [float(v) for v in WCS(h[2].header).all_world2pix(RA, DEC, 0)]
    i = np.linspace(0, len(t) - 1, 60).astype(int); earth = get_body_barycentric('earth', Time(t[i] - tc[i] + 2457000, format='jd', scale='tdb')).xyz.to(u.au).value
    own = (earth * star[:, None]).sum(0) * 499.004784 / 86400; T = t - tc + np.polyval(np.polyfit(t[i] - t.mean(), own, 4), t - t.mean())
    a, b = OUTBURST.get(s, (0, 0)); quiet = (t < a) | (t > b); sky = np.median(F.reshape(len(F), -1), 1)
    M = np.median(F[quiet & (sky < np.percentile(sky, 60))], 0); gy, gx = np.gradient(M)
    w = 2 ** .5 / (1.4826 * np.median(abs(np.diff(F, axis=0)), 0)); w[M - np.median(M) > 600] = 0; V = (F - M).reshape(len(F), -1) * w.ravel(); R = []
    for k, (dx, dy) in enumerate(PLACES):
        A = np.array([point(x0 + dx, y0 + dy), np.ones((N, N)), X - 6., Y - 6., (X - 6.) ** 2 - 14, (Y - 6.) ** 2 - 14, (X - 6.) * (Y - 6.), gx, gy]).reshape(9, -1).T * w.ravel()[:, None]
        c = V @ np.linalg.pinv(A).T; R.append(c[:, 0])
        if k == 0: chi = 1.4826 * np.median(abs(V - c @ A.T), 1)
    np.savez(f'{sys.argv[1]}/lc{s:03d}.npz', T=T, R=np.array(R), chi=chi, sky=sky, quiet=quiet); print(s, len(T), 'images')
