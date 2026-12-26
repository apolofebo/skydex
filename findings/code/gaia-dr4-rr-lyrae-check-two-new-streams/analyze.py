"""Counts Gaia DR4 RR Lyrae stars along the orbits of two proposed streams and of Palomar 5. Needs Python 3 and numpy; no network; about one minute. Usage: python analyze.py"""
import csv
from pathlib import Path
import numpy as np
H = Path(__file__).parent; R = [r for n in ('low', 'high') for r in csv.DictReader(open(H / f'rr_lyrae_ra_{n}.csv', encoding='utf-8'))]; ID = [r['gaia_dr4_source_id'] for r in R]
ra, de, g, ag, pa, pd = (np.array([float(r[k]) for r in R]) for k in ('ra_deg', 'dec_deg', 'g_mag', 'g_extinction', 'pmra_masyr', 'pmdec_masyr')); G0 = g - ag
T = np.array([[-.0548755604, -.8734370902, -.4838350155], [.4941094279, -.44482963, .7469822445], [-.867666149, -.1980763734, .4559837762]]); SUN = np.array([[-8.178], [0], [.02]]); VS = np.array([[12.9], [245.6], [7.78]]); K = 4.74047
def basis(a, d): a, d = np.radians(a), np.radians(d); return np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)]), np.array([-np.sin(a), np.cos(a), 0*a]), np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)])
def to_galaxy(a, d, D, ma, md, rv): r, p, q = basis(*np.atleast_1d(a, d)); return T@(r*D) + SUN, T@(r*rv + p*K*D*ma + q*K*D*md) + VS
def to_sky(x, v): X = T.T@(x - SUN); V = T.T@(v - VS); D = np.sqrt((X**2).sum(0)); a = np.degrees(np.arctan2(X[1], X[0])) % 360; d = np.degrees(np.arcsin(X[2]/D)); r, p, q = basis(a, d); return np.array([a, d, D, (p*V).sum(0)/K/D, (q*V).sum(0)/K/D, (r*V).sum(0)])
def acc(x, s):                                                # bulge + disc + dark halo; s scales all masses
    r = np.sqrt((x**2).sum(0)); z = np.sqrt(x[2]**2 + .28**2); a = -5e9*x/(r*(r + .6)**2) - 6.8e10*np.array([x[0], x[1], x[2]*(3 + z)/z])/(x[0]**2 + x[1]**2 + (3 + z)**2)**1.5
    return 4.30091e-6*s*(a - 8e11/(np.log(14) - 13/14)*(np.log(1 + r/16) - r/16/(1 + r/16))*x/r**3)
def orbits(w, s=1., n=330, h=.00025):                         # many orbits at once: returns 6 x orbits x steps
    x0, v0 = to_galaxy(*w); P = [(x0, v0)]
    for sg in (-1, 1):
        x, v = x0.copy(), v0.copy(); a = acc(x, s); L = []
        for _ in range(n): v = v + a*sg*h/2; x = x + v*sg*h; a = acc(x, s); v = v + a*sg*h/2; L.append((x, v))
        P = L[::-1] + P if sg < 0 else P + L
    X, V = (np.array([p[i] for p in P]).transpose(1, 2, 0) for i in (0, 1)); return X, V
u = basis(ra, de)[0].T
def match(O, MG, wide=0):                                     # angular distance to the track; right distance and motion?
    c = u@basis(O[0], O[1])[0]; q = c.argmax(1); s = np.degrees(np.arccos(np.clip(c[np.arange(len(u)), q], -1, 1))); d = (q > 0) & (q < O.shape[1] - 1) & (abs(G0 - MG - 5*np.log10(O[2][q]) - 10) < .35)
    return s, d & (np.hypot(pa - O[3][q], pd - O[4][q]) < .35), d, O[5][q]
def cut(O, ax, lo, hi): return O[:, (O[ax] > lo) & (O[ax] < hi)]
M = lambda feh: .32*feh + 1.11                                # absolute magnitude, Muraveva et al. 2018
if __name__ == '__main__':
    print(len(R), 'RR Lyrae stars,', sum(r['in_rrlyrae_table'] == '0' for r in R), 'only in the main catalogue'); rng = np.random.default_rng(5)
    S = {'Palomar 5 (control)': ((229.02, -.112, 21.9, -2.73, -2.654, -58.6), -1.4, 1, -7, 8), 'Serpens-24': ((225., 3.09, 24.6, .073, -1.531, -20.7), -1.86, 0, 206, 248), 'CorBor-Serpens': ((236.71, 21.55, 20.2, -.94, -3.057, 37.4), -2.16, 1, -4, 36)}
    for n, (w, feh, ax, lo, hi) in S.items():
        X, V = orbits(w); X, V = X[:, 0], V[:, 0]; O = to_sky(X, V); m = (O[ax] > lo) & (O[ax] < hi); X, V, O = X[:, m], V[:, m], O[:, m]; s, z, d, rv = match(O, M(feh)); core = np.degrees(np.arccos(np.clip(u@basis(*np.atleast_1d(*w[:2]))[0][:, 0], -1, 1))) < .3 if 'Pal' in n else np.zeros(len(u), bool)
        print(f'\n{n}: per 1.5 deg from the track', np.histogram(s[z & ~core], np.arange(0, 12.1, 1.5))[0].tolist(), '; in cluster', (z & core).sum()); C = []
        for f in range(0, 360, 6):
            for sp in (1, -1):
                if sp == 1 and (f < 25 or f > 335): continue
                c, e = np.cos(np.radians(f)), np.sin(np.radians(f)); Q = np.array([[c, -e, 0], [e, c, 0], [0, 0, 1]])@np.diag([1, sp, 1]); Y = to_sky(Q@X, Q@V)
                if ((T@basis(Y[0], Y[1])[0])[2] > np.sin(np.radians(22))).mean() > .85: t, y, dd, _ = match(Y, M(feh)); C.append(((y & (t < 1.5)).sum(), (dd & (t < 1.5)).sum()))
        C = np.array(C); print(f'  {len(C)} rotated control orbits: mean {C[:, 0].mean():.2f}, counts {np.bincount(C[:, 0]).tolist()}; stars at the right distance, any motion: {(d & (s < 1.5)).sum()} here, {C[:, 1].mean():.0f} in controls')
        N = 200; Z = np.zeros(len(u)); wv = np.array([w[0] + 0*rng.normal(size=N), w[1] + 0*rng.normal(size=N), w[2] + rng.normal(0, 1.2, N), w[3] + rng.normal(0, .06, N), w[4] + rng.normal(0, .06, N), w[5] + rng.normal(0, 6, N)]); XX, VV = orbits(wv, rng.uniform(.85, 1.15, N)); num = []
        for k in range(N): t, y, _, _ = match(cut(to_sky(XX[:, k], VV[:, k]), ax, lo, hi), M(feh)); y = y & (t < 1.5) & ~core; Z += y; num.append(y.sum())
        print('  varied orbits: median count', int(np.median(num)), 'range (90 %)', np.percentile(num, [5, 95]).astype(int).tolist())
        if 'Pal' not in n:
            for k in [k for k in np.argsort(-Z)[:5] if Z[k] > .1*N]: print(f'   Gaia DR4 {ID[k]} ra {ra[k]:.3f} dec {de[k]:.3f} G {g[k]:.2f} distance {10**((G0[k] - M(feh))/5 - 2):.1f} kpc, pm {pa[k]:.2f} {pd[k]:.2f}, {s[k]:.2f} deg off, expected velocity {rv[k]:.0f} km/s, in {100*Z[k]/N:.0f} % of varied orbits')
    a, b = (basis(*np.atleast_1d(*e))[0][:, 0] for e in ((229.75, 35.15), (247.64, -3.12))); p = np.cross(a, b); print('\nDistance from the line between the published ends of CorBor-Serpens:', {i: round(float(np.degrees(np.arcsin(abs(u[ID.index(i)]@p)/np.linalg.norm(p)))), 1) for i in ('1218150208020820480', '4456515039074017024', '4358123243900238080', '4354884048284543744')})
    print('Pulsation phase of Gaia DR4 4456515039074017024 in the SDSS spectrum of MJD 54582.339-54582.417:', [round(((t + .003 - 56909.21703)/.6172713753754) % 1, 2) for t in (54582.339, 54582.417)])
