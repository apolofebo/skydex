#!/usr/bin/env python3
"""Every close pass of Alpha Centauri A and B in front of a background star, 2014-2050, with Gaia DR4.

Needs: numpy, astropy.  Reads next to itself: alpha_cen_path.json (fitted path and its covariance) and
gaia_dr4_field.csv (Gaia DR4 stars within 0.04 deg, made on demand by download()).
Writes: alpha_cen_passes.csv.   Run: python3 alpha_cen_passes.py          Wentao Li (@VictorLiwentao), 2026
"""
import csv, json, os, sys, urllib.parse, urllib.request
import numpy as np
from astropy.time import Time
from astropy.coordinates import get_body_barycentric

HERE = os.path.dirname(os.path.abspath(__file__))
MAS = np.pi / 180 / 3.6e6                 # one milliarcsecond in radians
KMS = 365.25 * 86400 / 149597870.7        # 1 km/s in au per year
RA0, DEC0 = 219.84, -60.8313              # centre of the flat map used for all distances (deg)
REF = 2019.5                              # reference year of the path
MASS = dict(A=1.0788, B=0.9092)           # solar masses, Akeson et al. 2021
GMAG = dict(A=-0.2, B=1.1)                # rough Gaia G magnitudes of the two stars
KMAG = dict(A=-1.49, B=-0.60)             # infrared K magnitudes, Kervella et al. 2016
SOURCE_PLX = 0.15                         # parallax assumed for a background star without a good one (mas)
FIELD_PM, FIELD_SD = (-6.2, -3.4), (3.0, 2.5)   # usual motion of distant stars here and its spread (mas/yr)
rng = np.random.default_rng(2028)


# ---------------------------------------------------------------- directions
def axes(ra, dec):
    """unit vectors: toward the point, local east, local north"""
    a, d = np.radians(ra), np.radians(dec)
    return (np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)]),
            np.array([-np.sin(a), np.cos(a), 0.]),
            np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)]))

def flat(u):
    """unit vectors -> east, north on the flat map (mas)"""
    r, e, n = axes(RA0, DEC0); c = u @ r
    return np.array([(u @ e)/c/MAS, (u @ n)/c/MAS])

def flat_radec(ra, dec):
    ra, dec = np.atleast_1d(ra).astype(float), np.atleast_1d(dec).astype(float)
    return flat(np.array([axes(a, d)[0] for a, d in zip(ra, dec)]))

def radec(x, y):
    """east, north on the flat map (mas) -> RA, Dec (deg)"""
    r, e, n = axes(RA0, DEC0); v = r + x*MAS*e + y*MAS*n; v = v/np.linalg.norm(v)
    return np.degrees(np.arctan2(v[1], v[0])) % 360, np.degrees(np.arcsin(v[2]))


# ---------------------------------------------------------------- path of Alpha Cen A and B
def kepler(M, e):
    E = M + e*np.sin(M)
    for _ in range(50):
        E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return E

def orbit(t, a, i, w, O, P, T0, e):
    """B relative to A (arcsec): east, north, away from us"""
    M = 2*np.pi*(t - T0)/P; E = kepler(np.mod(M + np.pi, 2*np.pi) - np.pi, e)
    X, Y = np.cos(E) - e, np.sqrt(1 - e*e)*np.sin(E)
    i, w, O = np.radians([i, w, O]); cw, sw, cO, sO, ci, si = np.cos(w), np.sin(w), np.cos(O), np.sin(O), np.cos(i), np.sin(i)
    return (a*((cw*sO + sw*cO*ci)*X + (-sw*sO + cw*cO*ci)*Y),
            a*((cw*cO - sw*sO*ci)*X + (-sw*cO - cw*sO*ci)*Y),
            a*(sw*si*X + cw*si*Y))

def path(t, p, centre=(219.85892215, -60.83163195)):
    """flat-map positions (mas) of A and B seen from the Earth.  The centre of mass moves on a straight line in
    space, so the slow growth of its proper motion and parallax comes out by itself."""
    t = np.atleast_1d(np.asarray(t, float)); r0, e0, n0 = axes(*centre)
    D = 1/(p[4]*MAS)                                             # distance in au
    c = r0 + (p[0]*e0 + p[1]*n0)*MAS; c = c/np.linalg.norm(c)
    X = c*D + (t - REF)[:, None]*((p[2]*e0 + p[3]*n0)*MAS*D + r0*p[5]*KMS)
    x, y, z = (q[:, None]*1e3*MAS*D for q in orbit(t, *p[6:13])); R = x*e0 + y*n0 + z*r0
    X = X - get_body_barycentric('earth', Time(t, format='jyear', scale='tdb')).xyz.to('au').value.T
    out = []
    for V in (X - (1 - p[13])*R, X + p[13]*R):                    # A and B on both sides of the centre of mass
        out.append(flat(V/np.linalg.norm(V, axis=1)[:, None]))
    return out

def earth_pull(t):
    """shift of a star of parallax 1 mas on the flat map (mas), from the place of the Earth"""
    E = get_body_barycentric('earth', Time(t, format='jyear', scale='tdb')).xyz.to('au').value.T
    r, e, n = axes(RA0, DEC0)
    return -np.array([E @ e, E @ n])

def sun_angle(t):
    """angle between the Sun and Alpha Cen on the sky (deg). The Webb telescope can only look at 85 to 135"""
    T = Time(t, format='jyear', scale='tdb'); v = (get_body_barycentric('sun', T) - get_body_barycentric('earth', T)).xyz.to('au').value
    return np.degrees(np.arccos(v @ axes(RA0, DEC0)[0]/np.linalg.norm(v)))


# ---------------------------------------------------------------- lensing by one star
def lens(beta, thE):
    """beta: true distance star - lens (mas). Returns: shift of the bright image, brightening, distance of both images"""
    s = np.sqrt(beta**2 + 4*thE**2); u = np.maximum(beta/thE, 1e-6)
    return (s - beta)/2, (u*u + 2)/(u*np.sqrt(u*u + 4)), (beta + s)/2, (s - beta)/2

def weigh(vec, thE, sig):
    """relative error of the lens mass from 15 visits within a year of the pass, each measuring star minus lens to
    sig (mas) per axis, with place and motion of the star relative to the lens also free. vec(days) -> offsets (mas)"""
    d = np.array([-365, -160, -80, -40, -20, -10, -5, 0, 5, 10, 20, 40, 80, 160, 365.]); V = vec(d)
    def im(x0, y0, vx, vy, m):
        X = V + np.array([x0 + vx*d/365.25, y0 + vy*d/365.25]); b = np.hypot(*X)
        return (X/b*(b + np.sqrt(b*b + 4*thE**2*m))/2).ravel()
    p0 = np.array([0, 0, 0, 0, 1.]); h = np.array([.01, .01, .01, .01, 1e-4]); J = []
    for k in range(5):
        q = np.zeros(5); q[k] = h[k]; J.append((im(*(p0 + q)) - im(*(p0 - q)))/2/h[k])
    J = np.array(J).T/sig
    return np.sqrt(np.linalg.inv(J.T @ J)[4, 4])


# ---------------------------------------------------------------- background stars
# S5 = Gaia DR4 5878475837752100352 has only a position in DR4, so its motion is fitted here.
# Eight Gaia visits: year from 2017.5, scan angle (deg), position along the scan (mas), error, parallax factor,
# and the change when a sloping background (glare of Alpha Cen) and the red colour of the star are allowed for.
S5_REF = (219.83984436144158, -60.83135069743837)
S5_VISITS = np.array(json.load(open(os.path.join(HERE, 'alpha_cen_path.json')))['s5_visits'])
# infrared positions by Aryg 2026 (Zenodo 22225922): year, RA, Dec, covariance (mas^2); and 2MASS
S5_IR = [(2009.1535, 219.83987877611472, -60.83134137039364, [[156.018, 48.599], [48.599, 199.892]]),
         (2023.4539, 219.83981845272035, -60.83135383953391, [[91.106, -30.921], [-30.921, 133.005]]),
         (2000.1940, 219.840002, -60.831345, [[6400., 0.], [0., 6400.]])]

def fit_s5(gaia=True, infrared=True, field=True):
    """least squares for place at 2017.5 (mas from the Gaia reference position) and motion of S5"""
    A, y = [], []; t, psi, w, e, pf, glare = S5_VISITS.T; e = np.where(t > 1.5, 1.8*e, e)   # 2019 windows fit badly
    if gaia:
        s, c, q = np.sin(np.radians(psi)), np.cos(np.radians(psi)), np.hypot(e, 2.0)          # 2 mas for unknown faults
        A += list(np.c_[s, c, s*t, c*t]/q[:, None]); y += list((w + glare - SOURCE_PLX*pf)/q)
    if infrared:
        o = flat_radec(*S5_REF)[:, 0]
        for t, ra, dec, C in S5_IR:
            W = np.linalg.inv(np.linalg.cholesky(np.array(C))); dt = t - 2017.5
            A += list(W @ np.array([[1, 0, dt, 0], [0, 1, 0, dt]])); y += list(W @ (flat_radec(ra, dec)[:, 0] - o))
    if field:
        A += [[0, 0, 1/FIELD_SD[0], 0], [0, 0, 0, 1/FIELD_SD[1]]]; y += [FIELD_PM[0]/FIELD_SD[0], FIELD_PM[1]/FIELD_SD[1]]
    A, y = np.array(A), np.array(y); C = np.linalg.inv(A.T @ A); p = C @ A.T @ y
    return p, C, ((y - A @ p)**2).sum(), len(y) - 4

# three more stars with only a position in DR4: motion from their visits and the usual motion of the field
FAINT = {5878475803392101632: ((63.2, 17.4, -7.1, -3.8), (6.1, 5.3, 2.7, 2.5)),
         5878475734644876544: ((-2.6, -1.7, -5.1, -3.5), (4.6, 4.1, 2.1, 2.1)),
         5878475803368479104: ((2.8, 0.0, -3.4, -5.2), (3.9, 2.9, 2.3, 1.9))}
DROP = {5877725214919860995: 'false entry in the glare (parallax 28 mas, no visits published)'}
NAMES = {5877725214919860992: 'S2', 5877725214942898688: 'S4', 5878475837752100352: 'S5', 5878475837751411200: 'S6',
         5878475837751415040: 'S7', 5878475803391695872: 'S11', 5878475734678984064: 'S12', 5878475734678983936: 'S12 companion',
         5878475803364428288: 'S14?', 5878475803391964800: 'S16', 5878475803391709056: 'S17', 5878475803392055808: 'S18',
         # not in the 2016 list, numbered here by date
         5877725214942898816: 'N1', 5878475837751404288: 'N2', 5878475734644876544: 'N3', 5878475803392101632: 'N4', 5878475803364483456: 'N5b',
         5878475803364483584: 'N5', 5878475803364496640: 'N6', 5878475803397163136: 'N7'}
# stars of Kervella et al. 2016 that Gaia does not list: seconds of RA (14h39m), arcsec of Dec (-60d49m), year, magnitudes.
# Nine stars seen by both show that all his positions need the same correction, KERV (mas east, north), with this scatter.
KERV, KERV_SD = (-132., 96.), (44., 30.)
KSTARS = {'S1': (25.224, 49.67, 2009.152, 20.0, 13.58), 'S3': (24.264, 46.03, 2009.152, 19.7, 12.89), 'S8': (18.017, 37.33, 2004.252, None, 12.84),
          'S9': (17.119, 42.18, 2004.252, None, 11.91), 'S10': (15.142, 43.66, 2004.252, None, 10.67), 'S13': (14.508, 34.19, 2004.252, None, 13.17),
          'S15': (12.596, 45.89, 2004.252, None, None)}
KMAGS = {'S2': 11.14, 'S5': 7.76, 'S14?': 13.05, 'S16': 13.02, 'S17': 11.78, 'S18': 12.74}
# Kervella et al. 2016, table 3: lens, closest distance and error (arcsec), date
OLD = {'S1': ('B', .205, .177, '2021-05-03'), 'S2': ('A', 1.643, .112, '2023-04-27'), 'S3': ('B', 1.354, .186, '2023-12-12'), 'S4': ('B', 2.433, .119, '2024-10-26'),
       'S5': ('A', .015, .135, '2028-05-06'), 'S6': ('B', .269, .277, '2031-05-25'), 'S7': ('B', .194, .318, '2034-11-20'), 'S8': ('B', 3.417, .338, '2036-11-28'),
       'S9': ('B', .216, .342, '2037-05-28'), 'S10': ('B', .487, .381, '2041-04-29'), 'S11': ('A', .263, .385, '2041-10-15'), 'S12': ('B', .752, .382, '2041-06-09'),
       'S13': ('A', 1.120, .395, '2042-10-18'), 'S14?': ('B', 3.168, .420, '2045-04-27'), 'S15': ('B', 2.600, .429, '2046-05-02'), 'S16': ('B', 4.261, .430, '2046-05-16'),
       'S17': ('A', 3.121, .454, '2048-10-24'), 'S18': ('B', .269, .460, '2049-06-12')}

def download(f):
    """Gaia DR4 stars around the path, from the ESA archive"""
    q = """select source_id,ra,dec,ra_error,dec_error,ra_dec_corr,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,ra_pmra_corr,ra_pmdec_corr,
    dec_pmra_corr,dec_pmdec_corr,pmra_pmdec_corr,ruwe,phot_g_mean_mag from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',219.833,-60.829,0.04))"""
    u = 'https://gea.esac.esa.int/tap-server/tap/sync?' + urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=q))
    open(f, 'wb').write(urllib.request.urlopen(u, timeout=300).read())

def stars():
    """list of (name, id, flat-map place at 2017.5, motion, covariance, parallax, G, K, how measured)"""
    f = os.path.join(HERE, 'gaia_dr4_field.csv')
    if not os.path.exists(f): download(f)
    F = lambda v: float(v) if v not in ('', 'null', None) else np.nan
    out = []
    for r in csv.DictReader(open(f)):
        sid = int(r['source_id']); g = F(r['phot_g_mean_mag']); name = NAMES.get(sid, ''); x = flat_radec(F(r['ra']), F(r['dec']))[:, 0]
        if sid in DROP: continue
        if name == 'S5':
            p, C, _, _ = fit_s5(); q = np.r_[x + p[:2], p[2:]]; plx = SOURCE_PLX; how = 'Gaia DR4 visits + infrared'
        elif np.isfinite(F(r['pmra'])):
            s = np.array([F(r[k]) for k in ('ra_error', 'dec_error', 'pmra_error', 'pmdec_error')]); c = np.eye(4)
            for (i, j), k in {(0, 1): 'ra_dec_corr', (0, 2): 'ra_pmra_corr', (0, 3): 'ra_pmdec_corr', (1, 2): 'dec_pmra_corr', (1, 3): 'dec_pmdec_corr', (2, 3): 'pmra_pmdec_corr'}.items():
                c[i, j] = c[j, i] = F(r[k])
            C = c*np.outer(s, s); q = np.r_[x, F(r['pmra']), F(r['pmdec'])]; how = 'Gaia DR4'
            plx = F(r['parallax']) if F(r['parallax']) > 4*F(r['parallax_error']) else SOURCE_PLX
        elif sid in FAINT:
            p, s = FAINT[sid]; q = np.r_[x[0] + p[0], x[1] + p[1], p[2:]]; C = np.diag(np.square(s)); plx = SOURCE_PLX; how = 'Gaia DR4 visits'
        else:
            q = np.r_[x, FIELD_PM]; C = np.diag(np.square([F(r['ra_error']), F(r['dec_error']), *FIELD_SD])); plx = SOURCE_PLX; how = 'Gaia DR4 position'
        out.append((name, sid, q[:2], q[2:], C, plx, g, KMAGS.get(name), how))
    for n, (s, d, ep, v, k) in KSTARS.items():
        x = flat_radec(15*(14 + 39/60 + s/3600), -(60 + 49/60 + d/3600))[:, 0] + KERV; dt = 2017.5 - ep
        C = np.diag(np.r_[np.square(KERV_SD), np.square(FIELD_SD)]); J = np.eye(4); J[0, 2] = J[1, 3] = dt
        out.append((n, None, x + np.array(FIELD_PM)*dt, np.array(FIELD_PM), J @ C @ J.T, SOURCE_PLX, v if v else np.nan, k, 'infrared (2016 list, corrected)'))
    return out


# ---------------------------------------------------------------- closest approach with errors
def closest(t, lens_xy, star_xy):
    D = np.hypot(*(star_xy - lens_xy)); i = int(np.clip(D.argmin(), 1, len(t) - 2)); a, b, c = D[i-1]**2, D[i]**2, D[i+1]**2
    s = .5*(a - c)/(a - 2*b + c) if a - 2*b + c > 0 else 0.
    return np.sqrt(max(b - .25*(a - c)*s, 0)), t[i] + s*(t[1] - t[0])

def passes(P, CP, first=2014., last=2051., limit=5000., n=2000):
    T = np.arange(first, last, .01); pull = earth_pull(T); base = path(T, P); rows = []
    L = np.linalg.cholesky(CP + np.diag(np.diag(CP))*1e-9); sd = np.sqrt(np.diag(CP)); Z = rng.standard_normal((n, 14)) @ L.T
    for name, sid, x, pm, C, plx, g, k, how in stars():
        for il, lens_ in enumerate('AB'):
            place = lambda t: x[:, None] + pm[:, None]*(t - 2017.5) + plx*earth_pull(t)
            d0, t0 = closest(T, base[il], x[:, None] + pm[:, None]*(T - 2017.5) + plx*pull)
            if d0 > limit: continue                                # farther than 5 arcsec
            t = np.arange(t0 - .7, t0 + .7, .002); b = path(t, P)[il]; S = place(t); d0, t0 = closest(t, b, S)
            if t0 >= last: continue
            # Monte Carlo: errors of the path (through derivatives) and of the star
            G = np.array([(path(t, P + e)[il] - path(t, P - e)[il])/(.6*sd[h]) for h, e in enumerate(np.eye(14)*.3*sd)])
            q = rng.multivariate_normal(np.zeros(4), C, n); m = np.empty(n); tm = np.empty(n); dt = t - 2017.5
            for i in range(n):
                m[i], tm[i] = closest(t, b + np.tensordot(Z[i], G, 1), S + q[i, :2, None] + q[i, 2:, None]*dt)
            thE = np.sqrt(8.144*MASS[lens_]*(P[4] - plx)); sh, amp, _, _ = lens(d0, thE); lo, hi, l2, h2 = np.percentile(m, [15.87, 84.13, 2.5, 97.5])
            vec = lambda days: place(t0 + days/365.25) - path(t0 + days/365.25, P)[il]
            ra, dec = radec(*place(np.array([t0]))[:, 0]); old = OLD.get(name, (None,)*4)
            rows.append(dict(star=name, gaia_dr4_id=sid or '', lens=lens_, date=Time(t0, format='jyear').iso[:10], year=round(t0, 4), date_error_days=round(np.subtract(*np.percentile(tm, [84.13, 15.87]))/2*365.25, 1),
                closest_mas=round(d0, 1), low68=round(lo, 1), high68=round(hi, 1), low95=round(l2, 1), high95=round(h2, 1), einstein_radius_mas=round(thE, 2), chance_inside_ring=round((m < thE).mean(), 4),
                shift_mas=round(sh, 2), shift_low68=round(lens(hi, thE)[0], 2), shift_high68=round(lens(lo, thE)[0], 2), brightening=round(amp, 4), ra_deg=round(ra, 7), dec_deg=round(dec, 7),
                G=round(g, 2) if np.isfinite(g) else '', K=k or '', fainter_than_lens_mag=round(k - KMAG[lens_], 1) if k else (round(g - GMAG[lens_], 1) if np.isfinite(g) else ''), contrast_band='K' if k else 'G', sun_angle_deg=round(sun_angle(t0), 1), webb_can_look='yes' if 85 <= sun_angle(t0) <= 135 else 'no', two_minima='yes' if np.subtract(*np.percentile(tm, [97.5, 2.5])) > .25 else '',
                mass_error_percent_at_0p05mas=round(100*weigh(vec, thE, .05), 3), mass_error_percent_at_0p10mas=round(100*weigh(vec, thE, .1), 3), measured_by=how,
                kervella2016_mas=round(old[1]*1e3) if old[0] == lens_ else '', kervella2016_error_mas=round(old[2]*1e3) if old[0] == lens_ else '', kervella2016_date=old[3] if old[0] == lens_ else ''))
    return sorted(rows, key=lambda r: r['year'])

if __name__ == '__main__':
    d = json.load(open(os.path.join(HERE, 'alpha_cen_path.json'))); P, CP = np.array(d['x']), np.array(d['cov'])*2.**2
    # path errors doubled: the path behind the 2025 table for the Webb telescope lies 12 mas from this one in 2028
    for lab, kw in (('Gaia DR4 only', dict(infrared=False, field=False)), ('infrared only', dict(gaia=False, field=False)), ('all', {})):
        p, C, chi, nf = fit_s5(**kw); print('S5 %-14s place %+.1f %+.1f mas, motion %+.2f+-%.2f %+.2f+-%.2f mas/yr, chi2 %.1f for %d' % (lab, p[0], p[1], p[2], C[2, 2]**.5, p[3], C[3, 3]**.5, chi, nf))
    R = passes(P, CP); f = os.path.join(HERE, 'alpha_cen_passes.csv')
    with open(f, 'w', newline='') as h:
        w = csv.DictWriter(h, R[0].keys()); w.writeheader(); w.writerows(R)
    print(len(R), 'passes within 5 arcsec ->', f)
    for r in R:
        if r['closest_mas'] < 2600: print(r['date'], r['lens'], '%-13s' % r['star'], '%19s' % r['gaia_dr4_id'], 'G', r['G'], 'K', r['K'], '| %.0f (%.0f-%.0f; %.0f-%.0f) mas +-%.1f d%s | shift %.2f (%.2f-%.2f) A %.4f | mass %.2f%% %.2f%% | P_ring %.3f | old %s+-%s %s' % (r['closest_mas'], r['low68'], r['high68'], r['low95'], r['high95'], r['date_error_days'], ' (two minima)' if r['two_minima'] else '', r['shift_mas'], r['shift_low68'], r['shift_high68'], r['brightening'], r['mass_error_percent_at_0p05mas'], r['mass_error_percent_at_0p10mas'], r['chance_inside_ring'], r['kervella2016_mas'], r['kervella2016_error_mas'], r['kervella2016_date']))
