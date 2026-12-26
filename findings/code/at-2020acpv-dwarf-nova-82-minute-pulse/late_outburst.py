#!/usr/bin/env python3
"""Was AT 2020acpv still bright when TESS sector 33 began (18 December 2020), and when did it fade out? Needs numpy, scipy, astropy.
  python3 late_outburst.py cutout.fits prf.fits gaia.tsv
cutout.fits  MAST TESScut, sector 33, 31 x 31 pixels at 82.46766 -37.04531
prf.fits     TESS star shape, archive.stsci.edu/missions/tess/models/prf_fitsfiles/start_s0004/cam3_ccd2/, file row1536-col2092
gaia.tsv     Gaia DR3 stars within 9 arcmin (VizieR I/355/gaiadr3, columns RA_ICRS, DE_ICRS, Gmag, RPmag, BPmag, tab separated)
Writes late_outburst.csv: half-day averages at the star and at eight places without a star.

1. Build the star field from Gaia and the star shape; fit pointing and brightness scale to the mean image of BTJD 2220 to 2226.
2. In every image, measure the pointing drift on all other stars and subtract what it does to the field.
3. Fit the star shape at the wanted place. What drift is left is measured on the quiet star (BTJD 2212.0 to 2213.3 and after 2215.3)
   as a straight line and as a curve in the drift; the difference between the two shows the uncertainty.
4. Look for the pulse in BTJD 2201.7 to 2206.5: trend plus two waves, every period from 78 to 88 minutes."""
import csv, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.interpolate import BSpline
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares

h = fits.open(sys.argv[1]); d = h[1].data; w = WCS(h[2].header); PRF = fits.getdata(sys.argv[2]).astype(float)
t, q, F = np.asarray(d['TIME'], float), np.asarray(d['QUALITY']), np.asarray(d['FLUX'], float)
ok = np.isfinite(t) & (q == 0) & np.isfinite(F).all((1, 2)); t, F = t[ok], F[ok]; n = F.shape[1]; yy, xx = np.mgrid[:n, :n]


def star(x, y): return map_coordinates(PRF, [58+9*(yy-y), 58+9*(xx-x)], order=3, mode='constant')


PRF /= np.mean([star(15+a, 15+b).sum() for a in np.linspace(-.5, .5, 5) for b in np.linspace(-.5, .5, 5)])
G = []
for line in open(sys.argv[3]):
    p = (line.rstrip('\n').split('\t')+['']*5)[:5]
    try: ra, de, g = map(float, p[:3])
    except ValueError: continue
    rp, bp = (float(v) if v.strip() else np.nan for v in p[3:]); c = bp-rp if np.isfinite(bp-rp) and g < 19 else 1.
    G.append((ra, de, g-.00522555*c**3+.0891337*c**2-.633923*c+.0324473))
G = np.array(G); X, Y = w.all_world2pix(G[:, :2], 0).T; k = (X > -5) & (X < n+5) & (Y > -5) & (Y < n+5); X, Y, light = X[k], Y[k], 10**(.4*(20.44-G[k, 2]))
def field(a, b): return sum(f*star(x+a, y+b) for x, y, f in zip(X, Y, light))


ref = F[(t > 2220) & (t < 2226)].mean(0)
def miss(p):
    S = field(*p).ravel(); A = np.column_stack([S, np.ones(n*n), xx.ravel()-15, yy.ravel()-15]); u = 1/np.sqrt(ref+(.05*(ref-ref.min()))**2).ravel()
    c = np.linalg.lstsq(A*u[:, None], ref.ravel()*u, rcond=None)[0]; return (A @ c-ref.ravel())*u, c[0]
r = least_squares(lambda p: miss(p)[0], [0, 0], diff_step=.02); a, b = r.x; light = light*miss(r.x)[1]
S = field(a, b); Gx = (field(a+.05, b)-field(a-.05, b))/.1; Gy = (field(a, b+.05)-field(a, b-.05))/.1
sx, sy = w.all_world2pix([[82.46766, -37.04531]], 0)[0]+r.x; u = 1/np.sqrt(ref+(.03*S)**2); D = F-ref
m = (np.hypot(xx-sx, yy-sy) > 3.5) & (S < 4000); A = np.column_stack([Gx[m], Gy[m], S[m], np.ones(m.sum()), xx[m]-15, yy[m]-15])
C = np.linalg.lstsq(A*u[m][:, None], (D[:, m]*u[m]).T, rcond=None)[0].T; dx, dy = C[:, 0], C[:, 1]
quiet = (t > 2215.3) | ((t > 2212) & (t < 2213.3))


def measure(px, py):
    """light at one place, corrected for the drift with a line and with a curve"""
    s = (abs(xx-px) < 4.5) & (abs(yy-py) < 4.5); A = np.column_stack([star(px, py)[s], np.ones(s.sum()), xx[s]-px, yy[s]-py])
    f = np.linalg.lstsq(A*u[s][:, None], ((D[:, s]-C[:, :1]*Gx[s]-C[:, 1:2]*Gy[s]-C[:, 2:3]*S[s])*u[s]).T, rcond=None)[0][0]; o = []
    for Z in (np.column_stack([np.ones(len(t)), dx, dy]), np.column_stack([np.ones(len(t)), dx, dy, dy**2, dx*dy])): o.append(f-Z @ np.linalg.lstsq(Z[quiet], f[quiet], rcond=None)[0])
    return o


gx, gy = w.all_world2pix([[82.46993, -37.03398]], 0)[0]+r.x; ex, ey = sx-gx, sy-gy   # the G 14.8 star; three places as far from it as our star
line, curve = measure(sx, sy); empty = [measure(sx+i, sy+j)[0] for i, j in ((-7, 0), (5, -3), (-5, -6), (7, -7), (-9, 5))]+[measure(gx+i, gy+j)[0] for i, j in ((ey, -ex), (-ey, ex), (-ex, -ey))]
mean = lambda v, k: v[k].mean()
with open('late_outburst.csv', 'w', newline='') as o:
    wr = csv.writer(o); wr.writerow('t_mid_btjd,flux_line_e_per_s,flux_curve_e_per_s,flux_error,empty_places_lowest,empty_places_highest,n_images'.split(','))
    for x in np.arange(2201.7, 2227.6, .5):
        k = (t >= x) & (t < x+.5)
        if k.sum() > 20: e = [mean(v, k) for v in empty]; wr.writerow([f'{x+.25:.2f}']+[f'{v:.2f}' for v in (mean(line, k), mean(curve, k), line[k].std()/k.sum()**.5, min(e), max(e))]+[int(k.sum())])
for x, y in ((2201.7, 2206), (2206, 2209), (2209, 2213.9), (2215.3, 2227.6)):
    k = (t >= x) & (t < y); f = (mean(line, k)+mean(curve, k))/2; print(f'BTJD {x} to {y}: {mean(line, k):.2f} (line), {mean(curve, k):.2f} (curve) e/s'+(f' = magnitude {20.44-2.5*np.log10(f):.1f}' if f > .5 else ''))

k = (t >= 2201.7) & (t < 2206.5); tt = t[k]; kn = np.r_[[2201.7]*3, np.linspace(2201.7, 2206.5, 11), [2206.5]*3]; B = BSpline.design_matrix(tt, kn, 3).toarray(); P = np.arange(78, 88, .05)
def gain(v):
    e0 = v-B @ np.linalg.lstsq(B, v, rcond=None)[0]; o = []
    for p in P: ph = 2*np.pi*1440*(tt-2190.5)/p; Z = np.column_stack([B]+[g(j*ph) for j in (1, 2) for g in (np.cos, np.sin)]); e = v-Z @ np.linalg.lstsq(Z, v, rcond=None)[0]; o.append(e @ e)
    o = np.array(o); return (e0 @ e0-o.min())/(e0 @ e0/len(v)), P[o.argmin()]
g, p = gain(line[k]); print(f'pulse in BTJD 2201.7 to 2206.5: best period {p:.2f} min, chi square better by {g:.0f}; empty places at most {max(gain(v[k])[0] for v in empty):.0f}')
