"""Light curve of the star from a TESS cutout (needs numpy, scipy, astropy).
usage: python3 tess_photometry.py CUTOUT.fits PRF_row1536.fits PRF_row2048.fits gaia.tsv out.csv
  CUTOUT: https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=271.40189&dec=62.08626&y=25&x=25&units=px&sector=75
  PRF:    https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/start_s0004/cam3_ccd2/ (column 557, rows 1536 and 2048)
  gaia:   VizieR I/355/gaiadr3, 5 arcmin around the star, tab-separated, columns _r Source RA_ICRS DE_ICRS Gmag RPmag BPmag
In every image, minus the median image of the quiet days before BTJD 3343.6, one weighted linear fit gives: the star's light
(TESS point-source model at the Legacy Surveys position), the drift of the camera (from the Gaia stars in the field), a free
level for each pixel column (this removes the readout stripes) and a smooth background gradient. Times are corrected from the
centre of the detector to the star (-27 to -39 s)."""
import csv, sys
import numpy as np
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
import astropy.units as u
from scipy.ndimage import map_coordinates
RA, DEC = 271.40189, 62.08626
cut, p1, p2, gaia, out = sys.argv[1:6]
h = fits.open(cut, memmap=True); d = h[1].data; w = WCS(h[2].header)
T = np.asarray(d['TIME'], float); F = np.asarray(d['FLUX'], float); TC = np.asarray(d['TIMECORR'], float)
ok = (np.asarray(d['QUALITY']) == 0) & np.isfinite(T) & np.isfinite(F).all(axis=(1, 2)); T, F, TC = T[ok], F[ok], TC[ok]
k = (2048 - 1699) / 512; P = k * fits.getdata(p1).astype(float) + (1 - k) * fits.getdata(p2).astype(float); P /= P.sum(); c0 = (P.shape[0] - 1) / 2
n = F.shape[1]; yy, xx = np.mgrid[0:n, 0:n]
prf = lambda x, y: map_coordinates(P, [(yy - y) * 9 + c0, (xx - x) * 9 + c0], order=1, mode='constant') * 81
stars = []
for l in open(gaia):
    q = l.rstrip('\n').split('\t')
    try: r, de, g = float(q[2]), float(q[3]), float(q[4])
    except (ValueError, IndexError): continue
    try: rp = float(q[5])
    except ValueError: rp = g - 0.6
    x, y = w.all_world2pix(r, de, 0)
    if -4 < x < n + 4 and -4 < y < n + 4: stars.append((float(x), float(y), 10 ** ((20.44 - rp) / 2.5)))
scene = lambda dx, dy: sum(f * prf(x + dx, y + dy) for x, y, f in stars)
e = .05; Sx = (scene(e, 0) - scene(-e, 0)) / (2 * e); Sy = (scene(0, e) - scene(0, -e)) / (2 * e)
ref = np.median(F[T < 3343.6], axis=0); sig = 1.4826 * np.median(np.abs(np.diff(F, axis=0)), axis=0) / 2 ** .5; b = ref - np.median(ref)
W = 1 / np.sqrt(sig ** 2 + (.01 * np.clip(b, 0, None)) ** 2); W[b > 400] = 0
v = (yy - 12) / 12.; X, Y = [float(q) for q in w.all_world2pix(RA, DEC, 0)]
M = [prf(X, Y), Sx, Sy] + [(xx == i).astype(float) for i in range(n)] + [v, v * (xx - 12) / 12., v ** 2 - np.mean(v ** 2)]
A = np.array([m.ravel() for m in M]).T * W.ravel()[:, None]; D = (F - ref).reshape(len(F), -1) * W.ravel()
c = D @ np.linalg.pinv(A).T; chi = 1.4826 * np.median(np.abs((D - c @ A.T)[:, W.ravel() > 0]), axis=1)
i = np.linspace(0, len(T) - 1, 40).astype(int); s = SkyCoord(RA, DEC, unit='deg').cartesian.xyz.value
earth = get_body_barycentric('earth', Time(T[i] - TC[i] + 2457000, format='jd', scale='tdb')).xyz.to(u.au).value
corr = (earth * s[:, None]).sum(0) * 499.004784 / 86400 - TC[i]; T = T + np.polyval(np.polyfit(T[i], corr, 3), T)
with open(out, 'w', newline='') as f:
    o = csv.writer(f); o.writerow(['bjd_tdb_minus_2457000', 'flux_e_per_s', 'in_quiet_reference'])
    o.writerows(('%.5f' % t, '%.2f' % a, int(t < 3343.6)) for t, a, x in zip(T, c[:, 0], chi) if x < 1.8)
