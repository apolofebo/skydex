#!/usr/bin/env python3
"""Periods, pulse height, errors and simulations for AT 2020acpv from light_curve.csv. Needs numpy and scipy; under a minute.
  python3 measure.py > measure_output.txt"""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize_scalar, least_squares

T = np.genfromtxt('light_curve.csv', delimiter=',', names=True); t = T['t_btjd']; y = T['flux_e_per_s']
LC = {'main': y, 'one leak pattern': T['flux_one_leak_pattern'], 'simple aperture': T['flux_simple_aperture']}
rng = np.random.default_rng(5); mag = lambda f: 20.44-2.5*np.log10(f)


def spline(tt, a, b, step):
    k = np.linspace(a, b, max(int(round((b-a)/step)), 1)+1); kn = np.r_[[k[0]]*3, k, [k[-1]]*3]
    return BSpline.design_matrix(np.clip(tt, a, b-1e-9), kn, 3).toarray()


def waves(tt, P, K):
    ph = 2*np.pi*(tt-2190.5)/P
    return np.column_stack([g(j*ph) for j in range(1, K+1) for g in (np.cos, np.sin)])


def fit(tt, v, P, a, b, K=3, step=.45):
    S = spline(tt, a, b, step); tr = S @ np.linalg.lstsq(S, v, rcond=None)[0]
    for _ in range(3):
        Z = np.column_stack([S, waves(tt, P, K)*tr[:, None]]); c = np.linalg.lstsq(Z, v, rcond=None)[0]; tr = np.maximum(S @ c[:S.shape[1]], .5)
    return ((v-Z @ c)**2).sum(), c[S.shape[1]:], tr, Z @ c


best = lambda tt, v, a, b, **k: minimize_scalar(lambda p: fit(tt, v, p, a, b, **k)[0], bounds=(81.4/1440, 81.85/1440), method='bounded', options=dict(xatol=1e-8)).x


def height(c, P, sharp=False):
    """peak to trough of the mean curve in magnitudes; sharp = without the blur of 10-minute exposures"""
    c = c.copy()
    if sharp:
        for j in range(3): x = np.pi*(j+1)*594/86400/P; c[2*j:2*j+2] *= x/np.sin(x)
    m = 1+waves(2190.5+np.linspace(0, P, 2000), P, 3)@c; return 2.5*np.log10(m.max()/m.min())


def shuffle(e, L=16):
    n = len(e); s = rng.integers(0, n-L, n//L+1); return np.concatenate([e[i:i+L] for i in s])[:n]


print('MAIN PERIOD, BTJD 2189.8 to 2194.5'); a, b = 2189.8, 2194.5; k = (t >= a) & (t < b); tt = t[k]
for name, v in LC.items(): print(f'  {name}: {best(tt, v[k], a, b)*1440:.3f} min')
P = best(tt, y[k], a, b); _, c, tr, mod = fit(tt, y[k], P, a, b); w = np.sqrt(tr+20); e = (y[k]-mod)/w
bs = [best(tt, mod+shuffle(e)*w, a, b)*1440 for _ in range(100)]; print(f'  {P*1440:.3f} +- {np.std(bs):.3f} min = {P:.6f} d')
S_ = spline(tt, a, b, .45)
def drift(x):
    E_ = (tt-2192.15)/(P+x[0]*1e-4); ph = E_-.5*x[1]*1e-5*E_**2; H = np.column_stack([g(2*np.pi*j*ph) for j in (1, 2, 3) for g in (np.cos, np.sin)])*tr[:, None]
    Z = np.column_stack([S_, H]); return (y[k]-Z @ np.linalg.lstsq(Z, y[k], rcond=None)[0])/w
q = least_squares(drift, [0, 0], diff_step=1e-2, x_scale=[.05, 1]); cov = np.linalg.inv(q.jac.T @ q.jac)*2*q.cost/len(tt)
print(f'  change over 4.7 days: {q.x[1]*1e-5*4.7*86400:.1f} +- {np.sqrt(cov[1, 1])*1e-5*4.7*86400:.1f} s')

print('PULSE HEIGHT, BTJD 2190.2 to 2191.4'); a, b = 2190.2, 2191.4; k = (t >= a) & (t < b)
for name, v in LC.items(): _, c, tr, mod = fit(t[k], v[k], P, a, b); print(f'  {name}: {height(c, P):.3f} mag; without blur {height(c, P, True):.3f}')
_, c, tr, mod = fit(t[k], y[k], P, a, b); bs = [height(fit(t[k], mod+shuffle(y[k]-mod, 8), P, a, b)[1], P) for _ in range(300)]
print(f'  noise {np.std(bs):.3f}; zero level -2, +2 e/s: {height(fit(t[k], y[k]-2, P, a, b)[1], P):.3f}, {height(fit(t[k], y[k]+2, P, a, b)[1], P):.3f}')

print('SECOND PERIOD, BTJD 2196.4 to 2199.5'); a, b = 2196.4, 2199.5; k = (t >= a) & (t < b); tt = t[k]; S = spline(tt, a, b, .6); N = k.sum()
Q = lambda ps: [np.linalg.qr(np.column_stack([S]+p))[0] for p in ps]
g1 = np.linspace(80.4, 85.2, 97)/1440; g2 = np.linspace(82.2, 85.8, 121)/1440; Pm = P
Q1 = Q([[waves(tt, p, 2)] for p in g1]); Q2 = Q([[waves(tt, Pm, 2), waves(tt, p, 2)] for p in g2])
rss = lambda Qs, v: np.array([v @ v-((q.T @ v)**2).sum() for q in Qs])
def test(v): r1, r2 = rss(Q1, v), rss(Q2, v); return (r1.min()-r2.min())/(r2.min()/(N-20)), r1.argmin(), r2.argmin()
for name, v in LC.items(): o = test(v[k]); print(f'  {name}: second period {g2[o[2]]*1440:.2f} min; two periods better than one (best {g1[o[1]]*1440:.2f}) by {o[0]:.0f} in chi square')
o = test(y[k]); q1, q2 = Q1[o[1]], Q2[o[2]]; m1, m2 = q1@(q1.T @ y[k]), q2@(q2.T @ y[k]); e = y[k]-m2
one = [test(m1+shuffle(e))[0] for _ in range(300)]; two = [g2[test(m2+shuffle(e))[2]]*1440 for _ in range(300)]
print(f'  300 simulations of one steady period reach at most {max(one):.0f}; error of the second period {np.std(two):.2f} min')
P2 = g2[o[2]]; print(f'  excess {100*(P2/P-1):.2f}%, 1 - P/P2 = {1-P/P2:.4f}')
print('  half swing of the second wave in windows of 1.4 days, fitted with the main wave:')
for A in np.arange(2193.8, 2199.2, .7):
    k = (t >= A) & (t < A+1.4); Z = np.column_stack([spline(t[k], A, A+1.4, .6), waves(t[k], P, 2), waves(t[k], P2, 1)]); c = np.linalg.lstsq(Z, y[k], rcond=None)[0]
    print(f'    {A+.7:.1f}: {np.hypot(*c[-2:]):.2f} +- {(y[k]-Z @ c).std()*np.sqrt(2/k.sum()):.2f} e/s')
k = np.abs(t-2197.699) < 1/24; print(f'TESS within 1 hour of MASTER: {y[k].mean():.1f} e/s = magnitude {mag(y[k].mean()):.2f} (zero level -2, +2: {mag(y[k].mean()-2):.2f}, {mag(y[k].mean()+2):.2f})')
