"""Light of the star (and of the G 18.4 neighbour 12.6 arcsec away) in every TESS image of a sector. Needs numpy, scipy, astropy.
usage: python3 tess_photometry.py CUTOUT.fits PRF.fits gaia_dr3.tsv out.npz
  CUTOUT: https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=104.68928&dec=-57.73008&y=15&x=15&units=px&sector=NN
  PRF:    nearest file of https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/ for the camera, CCD, row and column
  gaia:   VizieR I/355/gaiadr3, 5 arcmin around the star, columns _r Source RA_ICRS DE_ICRS Gmag RPmag BPmag
In every image, minus the median image of the sector, one weighted linear fit gives: the light of the star and of the neighbour
(TESS point-source model at their Gaia places), the drift of the camera (from all Gaia stars in the field) and a tilted, curved
background. Times are corrected from the centre of the detector to the star."""
import sys, numpy as np, warnings; warnings.filterwarnings('ignore')
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
import astropy.units as u
from scipy.ndimage import map_coordinates
RA, DEC, NRA, NDEC = 104.68928, -57.73008, 104.69318, -57.73291
cut, prf_file, gaia, out = sys.argv[1:5]
h = fits.open(cut, memmap=True); d = h[1].data; w = WCS(h[2].header)
T = np.asarray(d['TIME'], float); F = np.asarray(d['FLUX'], float); TC = np.asarray(d['TIMECORR'], float); Q = np.asarray(d['QUALITY'])
ok = ((Q & ~np.int64(0b1000000000000)) == 0) & np.isfinite(T) & np.isfinite(F).all(axis=(1, 2)) & (np.abs(F).sum(axis=(1, 2)) > 0); T, F, TC = T[ok], F[ok], TC[ok]
P = fits.getdata(prf_file).astype(float); P /= P.sum(); c0 = (P.shape[0] - 1) / 2; n = F.shape[1]; yy, xx = np.mgrid[0:n, 0:n]
prf = lambda x, y: map_coordinates(P, [(yy - y) * 9 + c0, (xx - x) * 9 + c0], order=1, mode='constant') * 81
stars = []
for l in open(gaia):
    q = l.rstrip('\n').split('\t')
    try: r, de, g = float(q[2]), float(q[3]), float(q[4])
    except (ValueError, IndexError): continue
    try: rp = float(q[5])
    except ValueError: rp = g - .6
    x, y = w.all_world2pix(r, de, 0)
    if -4 < x < n + 4 and -4 < y < n + 4: stars.append((float(x), float(y), 10 ** ((20.44 - rp) / 2.5)))
scene = lambda dx, dy: sum(f * prf(x + dx, y + dy) for x, y, f in stars)
e = .05; Sx = (scene(e, 0) - scene(-e, 0)) / (2 * e); Sy = (scene(0, e) - scene(0, -e)) / (2 * e)
ref = np.median(F, axis=0); sig = 1.4826 * np.median(np.abs(np.diff(F, axis=0)), axis=0) / 2 ** .5; b = ref - np.median(ref)
W = 1 / np.sqrt(sig ** 2 + (.005 * np.clip(b, 0, None)) ** 2)
X, Y = [float(q) for q in w.all_world2pix(RA, DEC, 0)]; NX, NY = [float(q) for q in w.all_world2pix(NRA, NDEC, 0)]; v, z = (yy - Y) / 7, (xx - X) / 7
M = [prf(X, Y), prf(NX, NY), Sx, Sy, np.ones((n, n)), v, z, v * v, z * z, v * z]
A = np.array([m.ravel() for m in M]).T * W.ravel()[:, None]; D = (F - ref).reshape(len(F), -1) * W.ravel()
c = D @ np.linalg.pinv(A).T; chi = 1.4826 * np.median(np.abs(D - c @ A.T), axis=1)
A1 = np.delete(A, 1, 1); c1 = D @ np.linalg.pinv(A1).T
i = np.linspace(0, len(T) - 1, 40).astype(int); s = SkyCoord(RA, DEC, unit='deg').cartesian.xyz.value
earth = get_body_barycentric('earth', Time(T[i] - TC[i] + 2457000, format='jd', scale='tdb')).xyz.to(u.au).value
corr = (earth * s[:, None]).sum(0) * 499.004784 / 86400 - TC[i]; T = T + np.polyval(np.polyfit(T[i], corr, 3), T)
np.savez_compressed(out, t=T, star=c1[:, 0], star_joint=c[:, 0], neighbour=c[:, 1], bkg=c[:, 4], chi=chi, resid=(F - ref - (c[:, 2:] @ np.array(M[2:]).reshape(8, -1)).reshape(F.shape)).astype('f4'), X=X, Y=Y, NX=NX, NY=NY, prfstar=M[0])
print(cut.split('/')[-1][:14], 'images', len(T), 'chi median %.2f' % np.median(chi), 'time correction %.0f to %.0f s' % (corr.min() * 86400, corr.max() * 86400), 'noise per image %.2f e/s' % (1.4826 * np.median(np.abs(np.diff(c1[:, 0]))) / 2 ** .5), 'pixel', round(X, 2), round(Y, 2), 'background max %.0f' % np.abs(c[:, 4]).max())
