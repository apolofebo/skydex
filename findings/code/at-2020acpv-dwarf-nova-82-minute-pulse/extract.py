#!/usr/bin/env python3
"""Light curve of AT 2020acpv from TESS sector 32 full-frame images (10 minutes each). Needs numpy, scipy, astropy.
  python3 extract.py tess-s0032-3-1_82.467660_-37.045310_25x25_astrocut.fits
The cutout comes from MAST TESScut (position 82.46766 -37.04531, 25 x 25 pixels, sector 32).
Writes light_curve.csv, pulse_image.csv and controls.csv.

1. Subtract the median image of the quiet star (BTJD 2187.3 to 2189.3, before the outburst).
2. In every image, remove a sloping background and the effect of pointing drift, both measured on pixels away from the star.
   (The pointing columns of this file are all zero, so the drift has to come from the neighbours.)
3. The image of the 81.6-minute pulse itself shows how the star's light spreads over the pixels, free of leaks from neighbours.
4. Fit that shape in every image, together with a constant and the two main leak patterns seen before the outburst."""
import sys, csv
import numpy as np
from math import erf
from astropy.io import fits
from astropy.wcs import WCS
from scipy.interpolate import BSpline
from scipy.optimize import least_squares, minimize_scalar

RA, DEC = 82.46766, -37.04531
h = fits.open(sys.argv[1]); d = h[1].data
x0, y0 = [float(v) for v in WCS(h[2].header).all_world2pix(RA, DEC, 0)]
t, q, f = np.asarray(d['TIME'], float), np.asarray(d['QUALITY']), np.asarray(d['FLUX'], float)
ok = np.isfinite(t) & (q == 0) & (t > 2187.0) & np.isfinite(f).all((1, 2)); t, f = t[ok], f[ok]
n = f.shape[1]; yy, xx = np.mgrid[:n, :n]; r = np.hypot(xx - x0, yy - y0)
quiet = (t > 2187.3) & (t < 2189.3); before = (t > 2187.0) & (t < 2189.3)
R = np.median(f[quiet], 0); gy, gx = np.gradient(R); D = f - R

far = ((r > 4) & (r < 11.5)).ravel()
X = np.column_stack([np.ones(n*n), (xx-x0).ravel()/10, (yy-y0).ravel()/10, gx.ravel()/100, gy.ravel()/100])
wt = 1/np.sqrt(np.maximum(R, 50) + (0.02*np.hypot(gx, gy))**2).ravel()
Y = D.reshape(len(t), -1); A = X[far]*wt[far, None]; Yw = Y[:, far]*wt[far]
C = Yw @ np.linalg.pinv(A).T; res = Yw - C @ A.T; s = 1.48*np.median(np.abs(res), 1)[:, None]
for _ in range(2):
    C = np.array([np.linalg.lstsq(A[k], Yw[i][k], rcond=None)[0] for i, k in enumerate(np.abs(res) < 4*s)]); res = Yw - C @ A.T
E = (Y - C @ X.T).reshape(D.shape)


def spline(tt, a, b, step):
    k = np.linspace(a, b, max(int(round((b-a)/step)), 1)+1); kn = np.r_[[k[0]]*3, k, [k[-1]]*3]
    return BSpline.design_matrix(np.clip(tt, a, b-1e-9), kn, 3).toarray()


def waves(tt, P, K):
    ph = 2*np.pi*(tt-2190.5)/P
    return np.column_stack([g(j*ph) for j in range(1, K+1) for g in (np.cos, np.sin)])


def fit(tt, y, P, a, b, K=3, step=.45):
    """trend x (1 + waves), least squares"""
    S = spline(tt, a, b, step); tr = S @ np.linalg.lstsq(S, y, rcond=None)[0]
    for _ in range(3):
        Z = np.column_stack([S, waves(tt, P, K)*tr[:, None]]); c = np.linalg.lstsq(Z, y, rcond=None)[0]; tr = np.maximum(S @ c[:S.shape[1]], .5)
    e = y - Z @ c
    return e @ e, c[S.shape[1]:], tr


def G(cx, cy, s):
    e = lambda c: np.array([0.5*(erf((i+.5-c)/s/2**.5)-erf((i-.5-c)/s/2**.5)) for i in range(n)])
    return np.outer(e(cy), e(cx))


# first light curve: shape = mean image at the peak; then the image of the pulse
T = E[(t > 2190.3) & (t < 2191.3)].mean(0); m = r < 1.8
first = E[:, m]@np.linalg.pinv((T[m]/T[r < 2].sum())[:, None])[0]; first -= np.median(first[quiet])
a, b = 2189.8, 2194.5; k = (t >= a) & (t < b)
P = minimize_scalar(lambda p: fit(t[k], first[k], p, a, b)[0], bounds=(81.4/1440, 81.85/1440), method='bounded', options=dict(xatol=1e-8)).x
a, b = 2189.8, 2193.5; k = (t >= a) & (t < b); _, c, tr = fit(t[k], first[k], P, a, b)
w = (waves(t[k], P, 3)@c)*tr; Z = np.column_stack([w, spline(t[k], a, b, .45)]); L = np.linalg.lstsq(Z, E[k].reshape(k.sum(), -1), rcond=None)[0]
pulse = L[0].reshape(n, n); err = (E[k].reshape(k.sum(), -1) - Z @ L).std(0).reshape(n, n)/np.sqrt((w**2).sum())
two = lambda p: p[0]*(G(p[1], p[2], abs(p[3])) + p[4]*G(p[1], p[2], abs(p[5])))
near = r < 3.2; g = least_squares(lambda p: ((two(p)-pulse)/err)[near], [.9, x0, y0, .5, .3, 1.2]); J = np.linalg.inv(g.jac.T @ g.jac)
off = np.hypot(g.x[1]-x0, g.x[2]-y0)
print(f'first period {P*1440:.3f} min; pulse centre {off:.2f} +- {np.sqrt(np.diag(J)[1:3].mean()):.2f} pixel from the star (1 pixel = 21 arcsec)')


def shape(cx, cy):
    M = G(cx, cy, abs(g.x[3])) + g.x[4]*G(cx, cy, abs(g.x[5])); return M/M.sum()


def light(cx, cy, px, py, nleak=2):
    reg = np.hypot(xx-cx, yy-cy) < 3.6; Q = E[before][:, reg]; V = np.linalg.svd(Q-Q.mean(0), full_matrices=False)[2]
    Z = np.column_stack([shape(px, py)[reg], np.ones(reg.sum())] + [V[i] for i in range(nleak)])
    y = E[:, reg]@np.linalg.pinv(Z)[0]; return y - np.median(y[quiet])


main = light(x0, y0, g.x[1], g.x[2]); alt = light(x0, y0, g.x[1], g.x[2], 1)
m = r < 1.5; ap = E[:, m].sum(1)*T[r < 2].sum()/T[m].sum(); ap -= np.median(ap[quiet])
with open('light_curve.csv', 'w', newline='') as o:
    w_ = csv.writer(o); w_.writerow(['t_btjd', 'flux_e_per_s', 'flux_one_leak_pattern', 'flux_simple_aperture'])
    for v in zip(t, main, alt, ap): w_.writerow([f'{v[0]:.5f}'] + [f'{x:.2f}' for x in v[1:]])
iy, ix = int(round(y0)), int(round(x0))
with open('pulse_image.csv', 'w', newline='') as o:
    w_ = csv.writer(o); w_.writerow(['dx_pixel', 'dy_pixel', 'pulse_strength', 'error'])
    for j in range(iy-4, iy+5):
        for i in range(ix-4, ix+5): w_.writerow([f'{i-x0:.2f}', f'{j-y0:.2f}', f'{pulse[j, i]:.4f}', f'{err[j, i]:.4f}'])
a, b = 2189.8, 2194.5; k = (t >= a) & (t < b); S = spline(t[k], a, b, .45)
with open('controls.csv', 'w', newline='') as o:
    w_ = csv.writer(o); w_.writerow(['place', 'dx_pixel', 'dy_pixel', 'half_swing_e_per_s', 'error'])
    for name, dx, dy in [('AT 2020acpv', 0, 0)] + [(f'empty place {i+1}', *v) for i, v in enumerate(((5, 0), (5, 5), (0, 5), (-5, 5), (-5, -5), (0, -6), (5, -5), (8, 3), (-3, 8), (3, -8)))]:
        y = main if not (dx or dy) else light(g.x[1]+dx, g.x[2]+dy, g.x[1]+dx, g.x[2]+dy)
        Z = np.column_stack([S, waves(t[k], P, 1)]); c = np.linalg.lstsq(Z, y[k], rcond=None)[0]; e = (y[k]-Z @ c).std()*np.sqrt(2/k.sum())
        w_.writerow([name, dx, dy, f'{np.hypot(c[-2], c[-1]):.2f}', f'{e:.2f}'])
