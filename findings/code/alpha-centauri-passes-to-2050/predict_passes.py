#!/usr/bin/env python3
"""Predict when a nearby star passes in front of a more distant star, and how far the background star's light is bent.

Stand-alone. Needs numpy, astropy, requests, pandas and internet access to the ESA Gaia archive (no account).

  python3 predict_passes.py pair LENS_ID SOURCE_ID MASS     one pass, Gaia DR4 numbers of the two stars, mass of the lens in Suns
  python3 predict_passes.py luhman16                        the nearest brown dwarf pair against the star it meets in 2036
  python3 predict_passes.py check LIST.csv [N]              repeat N events of the published DR4 list (Zenodo 25296125) and compare

Method. Both stars move in straight lines on the sky (plus the slow change caused by the lens's radial velocity),
and both show the yearly parallax loop caused by the Earth's real orbit. The closest distance d is found on a fine
time grid. The shift of the brighter image is (sqrt(u^2+4)-u)/2 * thetaE with u = d/thetaE and
thetaE^2 [mas^2] = 8.144 * mass [Suns] * (parallax of lens - parallax of background star) [mas].
Errors come from a Monte Carlo over the Gaia errors with their correlations. Like the published list, the errors are
enlarged: x 1.3 x max(RUWE,1), plus 0.06 mas/yr on every proper motion.
"""
import io, sys, time
import numpy as np
from astropy.time import Time
from astropy.coordinates import get_body_barycentric

K = 8.144            # mas per Sun: 4GM/(c^2 au) in convenient units
MAS = 3.6e6          # mas in a degree
EPOCH = 2017.5       # reference epoch of Gaia DR4
T0, T1 = 9.4, 28.5   # search window in years after EPOCH: 2026.9 to 2046.0
P5 = ['ra', 'dec', 'parallax', 'pmra', 'pmdec']

# ---------------------------------------------------------------- geometry
_grid = np.arange(-20.0, 40.0, 0.01); _earth = None

def earth(t):
    """barycentric position of the Earth in au, t in years after 2017.5"""
    global _earth
    if _earth is None:
        _earth = get_body_barycentric('earth', Time(EPOCH + _grid, format='jyear', scale='tcb')).xyz.to('au').value
    x = np.clip((np.asarray(t) - _grid[0])/0.01, 0, len(_grid) - 1.001); j = x.astype(int); f = x - j
    return _earth[:, j]*(1 - f) + _earth[:, j + 1]*f

def parallax_factors(ra, dec, t):
    """east and north displacement of a star with a parallax of 1 mas"""
    x, y, z = earth(t); a, d = np.radians(ra), np.radians(dec)
    return x*np.sin(a) - y*np.cos(a), (x*np.cos(a) + y*np.sin(a))*np.sin(d) - z*np.cos(d)

def offset(ra, dec, ra0, dec0):
    """east and north offset of (ra,dec) from (ra0,dec0) in mas, on the tangent plane"""
    a, d, d0 = np.radians(ra - ra0), np.radians(dec), np.radians(dec0)
    c = np.sin(d0)*np.sin(d) + np.cos(d0)*np.cos(d)*np.cos(a)
    e = np.cos(d)*np.sin(a)/c; n = (np.sin(d - d0) + 2*np.sin(d0)*np.cos(d)*np.sin(a/2)**2)/c
    return np.degrees(e)*MAS, np.degrees(n)*MAS

def shift(d, theta):
    """displacement of the brighter image, mas"""
    u = np.maximum(d, 1e-3)/theta
    return (np.sqrt(u*u + 4) - u)/2*theta

# ---------------------------------------------------------------- Gaia archive
def tap(query, tries=8):
    import requests
    for k in range(tries):
        try:
            r = requests.post('https://gea.esac.esa.int/tap-server/tap/sync', timeout=110,
                              data=dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=query))
            if r.status_code == 200 and not r.text.lstrip().startswith('<'): return r.text
            if r.status_code == 400: raise SystemExit('query refused:\n' + r.text[:800])
        except requests.RequestException: pass
        time.sleep(2 + 3*k)
    raise SystemExit('the Gaia archive did not answer')

def stars(ids):
    """DR4 rows with errors and correlations, indexed by source_id"""
    import pandas as pd
    corr = [f'{P5[i]}_{P5[j]}_corr' for i in range(5) for j in range(i + 1, 5)]
    cols = ['source_id'] + P5 + [p + '_error' for p in P5] + corr + ['ruwe', 'phot_g_mean_mag', 'bp_rp', 'radial_velocity', 'radial_velocity_error']
    ids = [int(i) for i in dict.fromkeys(ids)]; out = []
    for i in range(0, len(ids), 200):
        out.append(pd.read_csv(io.StringIO(tap(f"select {','.join(cols)} from gaiadr4.gaia_source where source_id in ({','.join(map(str, ids[i:i+200]))})"))))
    return pd.concat(out).set_index('source_id')

def covariance(s):
    """5x5 covariance of position, parallax and proper motion, enlarged as described above"""
    e = np.array([s[p + '_error'] for p in P5], float); C = np.eye(5)
    for i in range(5):
        for j in range(i + 1, 5): C[i, j] = C[j, i] = s[f'{P5[i]}_{P5[j]}_corr']
    ruwe = s.ruwe if np.isfinite(s.ruwe) else 1.2
    return C*np.outer(e, e)*(1.3*max(ruwe, 1))**2 + np.diag([0, 0, 0, .06**2, .06**2])

# ---------------------------------------------------------------- one pass
def predict(lens, star, mass, n=2000, seed=1, t0=T0, t1=T1):
    """returns the nominal pass and Monte Carlo draws (date, distance, shift). The first draw is error free"""
    rng = np.random.default_rng(seed)
    dl = rng.multivariate_normal(np.zeros(5), covariance(lens), n); dl[0] = 0
    if np.isfinite(star.pmra):
        ds = rng.multivariate_normal(np.zeros(5), covariance(star), n); plx, mu = star.parallax, (star.pmra, star.pmdec)
    else:            # only a position is known: typical motion of a distant star, with a wide spread
        ds = rng.standard_normal((n, 5))*[star.ra_error*1.3, star.dec_error*1.3, 2., 5., 5.]; plx, mu = 0., (-2.5, -3.)
    ds[0] = 0
    x0, y0 = offset(star.ra, star.dec, lens.ra, lens.dec)
    x0, y0 = x0 + ds[:, 0] - dl[:, 0], y0 + ds[:, 1] - dl[:, 1]
    vx, vy = mu[0] - lens.pmra + ds[:, 3] - dl[:, 3], mu[1] - lens.pmdec + ds[:, 4] - dl[:, 4]
    pl, ps = lens.parallax + dl[:, 2], np.maximum(plx + ds[:, 2], 0)
    has = np.isfinite(lens.radial_velocity); rv = np.full(n, lens.radial_velocity if has else 0.)
    if not has: rv[1:] = 40*rng.standard_normal(n - 1)
    q = rv*pl/977792221.                       # radial velocity / distance, per year: the motion slows by this rate
    qx, qy = lens.pmra*q, lens.pmdec*q
    tc = np.clip(-(x0*vx + y0*vy)/(vx**2 + vy**2), t0, t1)
    half = np.clip(1.2 + 2*lens.parallax/np.median(np.hypot(vx, vy)), 1.2, 6); g = np.arange(-half, half, .01)
    T, D = np.empty(n), np.empty(n)
    for i in range(0, n, 500):                 # in blocks, to save memory
        s = slice(i, i + 500); t = np.clip(tc[s, None] + g, t0, t1); pe, pn = parallax_factors(lens.ra, lens.dec, t.ravel())
        pe, pn = pe.reshape(t.shape), pn.reshape(t.shape); dp = (ps - pl)[s, None]
        d = np.hypot(x0[s, None] + vx[s, None]*t + qx[s, None]*t*t + dp*pe, y0[s, None] + vy[s, None]*t + qy[s, None]*t*t + dp*pn)
        k = np.clip(d.argmin(1), 1, t.shape[1] - 2); r = np.arange(len(k)); a, b, c = d[r, k - 1]**2, d[r, k]**2, d[r, k + 1]**2
        w = a - 2*b + c; f = np.clip(np.where(w > 0, .5*(a - c)/np.where(w > 0, w, 1), 0), -1, 1)      # parabola through the three lowest points
        T[s], D[s] = np.clip(t[r, k] + .01*f, t0, t1), np.sqrt(np.maximum(b - .25*(a - c)*f, 0))
    theta = np.sqrt(np.maximum(K*mass*(pl - ps), 1e-9))
    return EPOCH + T, D, shift(D, theta), theta

def report(lens, star, mass):
    T, D, S, th = predict(lens, star, mass); pc = lambda v: np.percentile(v, [16, 84])
    print(f'in front: G={lens.phot_g_mean_mag:.2f}, parallax {lens.parallax:.3f} mas, RUWE {lens.ruwe:.2f};  behind: G={star.phot_g_mean_mag:.2f}')
    print(f'closest on {Time(T[0], format="jyear").strftime("%Y-%m-%d")} ({T[0]:.3f}; 68% range {pc(T)[0]:.3f} to {pc(T)[1]:.3f})')
    print(f'distance {D[0]:.1f} mas (68% range {pc(D)[0]:.1f} to {pc(D)[1]:.1f}), Einstein radius {th[0]:.2f} mas for {mass} Suns')
    print(f'shift of the background star {S[0]:.3f} mas (68% range {pc(S)[0]:.3f} to {pc(S)[1]:.3f}); chance of at least 0.1 mas: {(S >= .1).mean():.2f}')

# ---------------------------------------------------------------- Luhman 16, a pair of brown dwarfs with an orbit
BARY = dict(ra=162.3056872254, dec=-53.3176683112, pmra=-2768.725, pmdec=359.258, plx=501.731, rv=22.2)   # Zenodo 23489011, epoch 2017.5
BARY_ERR = dict(ra=.129, dec=.302, pmra=.2, pmdec=.19, plx=.088)                                            # mas, mas/yr
ORBITS = {   # value and error: period, periastron, size (mas), eccentricity, inclination, node, argument of periastron
    'Gaia DR4 (arXiv 2612.03619)': dict(P=(23.868, .927), T=(2017.854, .014), a=(1634., 33.), e=(.2965, .0187), i=(100.413, .036), O=(139.786, .095), w=(130.95, .257)),
    'Hubble (Bedin et al. 2024)': dict(P=(25.508, .158), T=(2018.009, .009), a=(1716.5, 7.), e=(.3262, .003), i=(100.196, .023), O=(139.857, .027), w=(135.13, .23))}
SHARE_A, MASS_B = .5463, .0281     # mass of A / total mass; mass of B in Suns

def relative_orbit(t, P, T, a, e, i, O, w):
    """position of B relative to A, east and north, mas"""
    M = 2*np.pi*(t - T)/P; E = M + e*np.sin(M)
    for _ in range(30): E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    x, y = np.cos(E) - e, np.sqrt(1 - e*e)*np.sin(E); i, O, w = np.radians([i, O, w]); c = np.cos(i)
    north = a*((np.cos(w)*np.cos(O) - np.sin(w)*np.sin(O)*c)*x + (-np.sin(w)*np.cos(O) - np.cos(w)*np.sin(O)*c)*y)
    east = a*((np.cos(w)*np.sin(O) + np.sin(w)*np.cos(O)*c)*x + (-np.sin(w)*np.sin(O) + np.cos(w)*np.cos(O)*c)*y)
    return east, north

def luhman16(star_id=5353625164808386816, n=4000):
    s = stars([star_id]).loc[star_id]; rng = np.random.default_rng(3); t = np.arange(17.5, 20.5, .004); pe, pn = parallax_factors(BARY['ra'], BARY['dec'], t)
    x0, y0 = offset(s.ra, s.dec, BARY['ra'], BARY['dec']); q = BARY['rv']*BARY['plx']/977792221.
    for name, orb in ORBITS.items():
        out = []
        for k in range(n):
            g = (lambda e: 0.) if k == 0 else (lambda e: e*rng.standard_normal())
            b = {c: g(1.3*v) for c, v in BARY_ERR.items()}; e, nn = relative_orbit(EPOCH + t, **{c: v[0] + g(v[1]) for c, v in orb.items()})
            mx, my = BARY['pmra'] + b['pmra'], BARY['pmdec'] + b['pmdec']; ps = max(s.parallax + g(1.3*s.parallax_error), 0); dp = ps - BARY['plx'] - b['plx']
            X = x0 + g(s.ra_error) - b['ra'] + (s.pmra + g(1.3*s.pmra_error) - mx)*t + mx*q*t*t + dp*pe - SHARE_A*e
            Y = y0 + g(s.dec_error) - b['dec'] + (s.pmdec + g(1.3*s.pmdec_error) - my)*t + my*q*t*t + dp*pn - SHARE_A*nn
            d2 = X*X + Y*Y; j = np.clip(d2.argmin(), 1, len(t) - 2); a, b2, c = d2[j-1:j+2]; f = .5*(a - c)/(a - 2*b2 + c)   # parabola through the three lowest points
            dmin = np.sqrt(max(b2 - .25*(a - c)*f, 0)); out.append((EPOCH + t[j] + .004*f, dmin, shift(dmin, np.sqrt(K*MASS_B*-dp))))
        o = np.array(out); lo, mid, hi = np.percentile(o, [16, 50, 84], axis=0)
        print(f'{name}: Luhman 16 B closest at {mid[0]:.3f} (68% {lo[0]:.3f} to {hi[0]:.3f}); distance {mid[1]:.0f} mas (68% {lo[1]:.0f} to {hi[1]:.0f}); shift {mid[2]:.1f} mas (68% {lo[2]:.1f} to {hi[2]:.1f})')

# ---------------------------------------------------------------- comparison with the published list
def check(path, n):
    import pandas as pd
    b = pd.read_csv(path); b = b[b.source_n_params > 2].head(n); D = stars(list(b.lens_id) + list(b.source_id)); dt, dd = [], []
    for r in b.itertuples():
        T, d, S, th = predict(D.loc[r.lens_id], D.loc[r.source_id], r.lens_mass_msun, n=2, t0=9.5, t1=27.5); dt.append((T[0] - r.t0_jyr)*365.25); dd.append(d[0] - r.d_min_mas)
    print(f'{len(b)} published events: median difference {np.median(np.abs(dt)):.2f} days and {np.median(np.abs(dd)):.3f} mas; largest {np.max(np.abs(dt)):.1f} days and {np.max(np.abs(dd)):.2f} mas')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['pair'] and len(a) == 4: D = stars(a[1:3]); report(D.loc[int(a[1])], D.loc[int(a[2])], float(a[3]))
    elif a[:1] == ['luhman16']: luhman16()
    elif a[:1] == ['check'] and len(a) > 1: check(a[1], int(a[2]) if len(a) > 2 else 60)
    else: print(__doc__)
