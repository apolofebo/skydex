"""WD J1838-4113 in TESS two-minute light curves (MAST, TIC 1697348546, sectors 66, 93, 104; the files' folder is the first argument): blind period search in each sector, then the wave folded with the joint period. Needs numpy, scipy, astropy."""
import sys, os, glob, csv, numpy as np
from astropy.io import fits
from astropy.timeseries import LombScargle as LS
from scipy.ndimage import uniform_filter1d
OUT = os.path.dirname(os.path.abspath(__file__)); P0 = 2314.0885/86400; T0 = 58000.
def smooth_off(t, f, win=0.35):
    """take a running mean over 0.35 days away, 4-sigma points left out of the mean; drop six hours at each edge"""
    n = max(7, int(win/np.median(np.diff(t)))); y = f.copy()
    for _ in range(3): g = uniform_filter1d(y, n, mode='nearest'); r = f-g; s = 1.4826*np.median(abs(r-np.median(r))); y = np.where(abs(r) > 4*s, g, f)
    k = np.ones(len(t), bool)
    for i in np.where(np.r_[True, np.diff(t) > 0.2])[0]: k &= ~((t >= t[i]-0.25) & (t < t[i]+0.25))
    return r, k & (abs(r) < 5*s)
A, B = [], []
for p in sorted(glob.glob(sys.argv[1]+'/*0000001697348546*_lc.fits')):
    h = fits.open(p); d = h[1].data; sec = h[0].header['SECTOR']; t = d['TIME'].astype(float)+56999.5; y = d['PDCSAP_FLUX'].astype(float); k = (d['QUALITY'] & 0b1010000010111111 == 0) & np.isfinite(t+y); t, y = t[k], y[k]
    r, k = smooth_off(t, y); t, r = t[k], r[k]; span = np.ptp(t); f = np.arange(5, 350, .25/span); q = LS(t, r).power(f, method='fast'); i = q.argmax(); lf = np.log10(len(f))+(len(t)-3)/2*np.log10(1-q[i])
    g = np.linspace(f[i]-1/span, f[i]+1/span, 4001); f1 = g[LS(t, r).power(g).argmax()]; X = np.c_[np.ones(len(t)), np.cos(2*np.pi*(t-T0)/P0), np.sin(2*np.pi*(t-T0)/P0)]; C = np.linalg.inv(X.T@X); c = C@X.T@r; s = np.std(r-X@c); a = np.hypot(c[1], c[2]); ea = s*np.sqrt(C[1, 1])
    ef = np.sqrt(6/len(t))*s/(np.pi*span*a); A.append((sec, len(t), '%.4f' % t[0], '%.4f' % t[-1], '%.2f' % (86400/f1), '%.2f' % (86400*ef/f1**2), '%.0f' % lf, '%.3f' % a, '%.3f' % ea))
    b = ((t-T0)/P0 % 1*16).astype(int)
    for j in range(16): z = r[b == j]; B.append((sec, '%.5f' % ((j+.5)/16), '%.4f' % z.mean(), '%.4f' % (z.std()/len(z)**.5), len(z)))
    print(A[-1], 'median flux of the aperture', round(float(np.median(y)), 1))
for n, h, r in (('tess_j1838_sectors.csv', ['sector', 'points', 'first_bjd_minus_2400000.5', 'last_bjd_minus_2400000.5', 'period_seconds_blind', 'period_error', 'log10_false_alarm', 'half_swing_electrons_per_second', 'half_swing_error'], A), ('tess_j1838_folded.csv', ['sector', 'phase', 'brightness_electrons_per_second', 'error', 'points'], B)):
    with open(os.path.join(OUT, n), 'w', newline='') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(h); w.writerows(r)
