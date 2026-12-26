#!/usr/bin/env python3
"""Weigh two white dwarfs by the way they bend the light of a star behind them, from public Gaia DR4 data,
with the white dwarf's own light taken out of Gaia's raw images.

The problem: the white dwarf is as faint as, or fainter than, the star behind it, and passes about one arcsecond away.
Its light enters the star's window. Where Gaia fitted one star, the measured position is pulled toward the white dwarf,
mostly by 0.05 to 0.5 mas, as much as the bending itself. Where Gaia fitted two stars at once, the position is already clean.

Steps, per background star:
 1. download EPOCH_ASTROMETRY (Gaia's position in every detector) and EPOCH_IMAGE (the raw samples);
 2. fit the raw windows the way Gaia did (one star, or two stars with one line shape), then with the white dwarf described
    properly: known place, brightness measured in the same visit, light cut by the window edge, shortened windows modelled;
 3. corrected position = Gaia's position + (second fit - first fit);
 4. fit position, motion and parallax of the star, and the bending theta_E^2 / separation. Mass = theta_E^2 / (8.144 x parallax).

python3 weigh.py               both white dwarfs (about 2 minutes)
python3 weigh.py --fakes 200   the same, with 200 fake tracks per star
Needs numpy, scipy, astropy, requests. Files are kept in ./gaia_cache.
"""
import argparse, csv, os, tarfile, time
import numpy as np, requests
from astropy.coordinates import get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from scipy.optimize import minimize
from scipy.special import erf

csv.field_size_limit(10**9)
CACHE = 'gaia_cache/'
GAIA = 'https://gea.esac.esa.int/data-server/data'
ZENODO = 'https://zenodo.org/api/records/25374000/files/gaia_dr4_pairs_c85a558.tar/content'
K = 8.1440              # theta_E^2 [mas^2] = K * mass [Suns] * (parallax of lens - parallax of star) [mas]
HALF = 6 * 176.8        # half height of a window across the scan, mas
SIGMA = 230.            # width of a star's image across the scan, mas
WING = 1.4              # the line-shape library ends near 600 mas; it is continued as a power law with this exponent
RON = 4.                # read noise, electrons
# Gaia DR4 catalogue values, epoch J2017.5: ra, dec (deg), parallax (mas), motion (mas/yr), G, BP-RP
PAIRS = [
    dict(name='white dwarf PM J08503-5848 (5302618648583292800)', star=5302618648591015808,
         lens=(132.5848360529244, -58.799493459154405, 42.88402107848323, -418.6115028747956, 458.79133677437335, 17.53382110595703, 0.786529541015625),
         back=(132.5845314821561, -58.799706643008214, 0.419147670613154, -5.737558310906287, 1.055611763900705, 16.425506591796875, 0.9340476989746094),
         third=None),
    dict(name='white dwarf 5389590533737966208', star=5389590529438711552,
         lens=(167.80035909095278, -41.092494895942224, 32.353448041707125, -1254.46162857683, -135.18668141225558, 17.72041893005371, 1.469491958618164),
         back=(167.80098746316256, -41.09269471043996, 0.9682038963890699, -13.598669992378355, -4.925586765275229, 15.608996391296387, 1.1573619842529297),
         # its brighter companion passes the same star: known bending (0.40 Suns) and glare (sloped background) are included
         third=(167.79896927612717, -41.093073444959884, 32.223, -1251.0685849, -137.172238, 0.40))]


# ---------------------------------------------------------------- download and decode
def download(star, product):
    path = f'{CACHE}{star}_{product}.csv'
    for k in range(6):
        if os.path.exists(path) and os.path.getsize(path) > 200:
            return path
        try:
            r = requests.get(GAIA, params=dict(ID=f'Gaia DR4 {star}', RETRIEVAL_TYPE=product, FORMAT='csv',
                                               DATA_STRUCTURE='DATAMODEL_GAIA', RELEASE='Gaia DR4'), timeout=200)
            if r.status_code == 200 and r.text.startswith('solution_id'):
                open(path, 'w').write(r.text)
        except requests.RequestException:
            pass
        time.sleep(3 * k)
    raise SystemExit(f'could not download {product} of {star}')


def numbers(t):
    t = t.strip().strip('()')
    return np.array([float(q) if q.strip() not in ('', 'NaN', 'null') else np.nan for q in t.split(',')]) if t else np.array([])


revolution = lambda tid: 204800 * ((tid >> 17) & 0x3FFFFFFFFFF) / 21600e9     # of the satellite, from the visit number


def read_visits(star):
    """dict visit -> strips AF2-AF9: Gaia's positions (mas), errors, raw samples, scan angle, window centre and shape"""
    ast = list(csv.DictReader(open(download(star, 'EPOCH_ASTROMETRY'))))
    img = {int(r['transit_id']): r for r in csv.DictReader(open(download(star, 'EPOCH_IMAGE')))}
    ra0, dec0, out = float(ast[0]['ra0']), float(ast[0]['dec0']), {}
    for r in ast:
        tid = int(r['transit_id'])
        if '' in (r['obs_time_bary_corr'], r['centroid_pos_al'], r['parallax_factor_al']) or tid not in img or revolution(tid) < 1317:
            continue
        t, w, e, psi = (numbers(r[c]) for c in ('obs_time_tcb', 'centroid_pos_al', 'centroid_pos_error_al', 'scan_pos_angle'))
        i = img[tid]
        na, nc = numbers(i['n_samp_al']).astype(int), numbers(i['n_samp_ac']).astype(int)
        start, size, gate, counts, ac = (numbers(i[c]) for c in ('sample_pos_al', 'sample_size_al', 'gates', 'af19_samples', 'sample_pos_ac'))
        shape = numbers(i['shape_af']).astype(int) & 255 if i.get('shape_af') else np.array([], int)
        year = 2010.0 + (1666.4375 + (revolution(tid) - 1078.3795) / 4) / 365.25
        k, rows = 0, []
        for j in range(1, len(na)):
            n = na[j] * nc[j]
            y, k = counts[k:k + n], k + max(n, 0)
            if j < 2 or n <= 0 or len(y) < n or j >= len(start) or not np.isfinite(start[j]) or not np.isfinite(y).all():
                continue
            if j >= len(w) or not (np.isfinite(w[j]) and np.isfinite(e[j])):
                continue
            rows.append(dict(strip=j, t=(t[j] + float(r['obs_time_bary_corr'])) / 1e9 / 86400 / 365.25 - 7.5, w=w[j], e=e[j], psi=np.radians(psi[j]),
                             x=start[j] + size[j] * np.arange(na[j]), y=y.reshape(na[j], nc[j]).sum(1), gate=int(gate[j]) if np.isfinite(gate[j]) else 0,
                             ac=ac[j] if j < len(ac) else np.nan, gs=1., gn=1., gb=1.))
        if len(rows) >= 3:
            out[tid] = dict(rows=rows, multi=r['multipeak'] == 'true', pf=float(r['parallax_factor_al']), fov=1 + ((tid >> 15) & 3), row=int(i['ccd_row']),
                            year=year, shape=shape, cut=len(shape) > 0 and not np.all(shape == 11))
    return ra0, dec0, out


class Library:
    """empirical along-scan line shape for (telescope, row, strip, gate, year, colour): Marquart, Zenodo 25374000"""
    def __init__(self):
        path = CACHE + 'lsf_faint.fits'
        if not os.path.exists(path):        # read one member of the tar file with range requests
            get = lambda a, n: requests.get(ZENODO, headers={'Range': f'bytes={a}-{a + n - 1}'}, timeout=120).content
            pos = 0
            while True:
                h = tarfile.TarInfo.frombuf(get(pos, 512), 'utf-8', 'surrogateescape')
                if h.name.endswith('faint.fits'):
                    open(path, 'wb').write(get(pos + 512, h.size))
                    break
                pos += 512 + (h.size + 511) // 512 * 512
        with fits.open(path) as h:
            hd, self.x = h[0].header, h['X'].data.astype(float)
            self.c0, self.lo, self.hi = hd['COL_C0'], hd['COL_MIN'] - hd['COL_CLIP'], hd['COL_MAX'] + hd['COL_CLIP']
            self.edges, self.base, self.cor, self.cache = [hd[f'YEDGE{i}'] for i in range(hd['NYEDGE'])], {}, {}, {}
            for r in h['BASE'].data:
                kind = str(r['KIND']).strip()
                self.base[(int(r['FOV']), int(r['ROW']), int(r['STRIP'])) if kind == 'ccd' else (int(r['STRIP']),) if kind == 'strip' else ()] = r['PROFILE'].astype(float)
            for r in h['CORR'].data:
                self.cor[str(r['KIND']).strip(), str(r['ID']).strip()] = r['PROFILE'].astype(float)
        self.dx = self.x[1] - self.x[0]
        self.g = np.arange(-2500., 2500. + self.dx / 2, self.dx)

    def __call__(self, fov, row, strip, gate, year, colour):
        gate = 4 if 0 < gate <= 5 else 7 if gate in (6, 7) else gate
        key = (fov, row, strip, gate, int(np.digitize(year, self.edges)), round(float(colour), 2))
        if key not in self.cache:
            p = self.base.get(key[:3], self.base.get((strip,), self.base.get(()))) + self.cor.get(('gate', str(gate)), 0)
            p = p + self.cor.get(('time', str(key[4])), 0) + (np.clip(key[5], self.lo, self.hi) - self.c0) * self.cor['colour', 'D']
            q = np.interp(self.g, self.x, p, left=0, right=0)
            for side in (-1, 1):            # power-law wings beyond 600 mas
                m, o = (self.g * side > 550) & (self.g * side <= 600), self.g * side > 600
                q[o] = np.mean(q[m] * (abs(self.g[m]) / 600)**WING) * (600 / abs(self.g[o]))**WING
            self.cache[key] = (q, np.gradient(q, self.dx))
        return self.cache[key]

    def at(self, p, u):
        q = (u - self.g[0]) / self.dx
        i = np.clip(q.astype(int), 0, len(p) - 2)
        return np.where((q >= 0) & (q < len(p) - 1), p[i] * (1 - q + i) + p[i + 1] * (q - i), 0.)


# ---------------------------------------------------------------- geometry
def parallax_vector(ra, dec, t):
    T = Time(2017.5 + np.round(t, 6), format='jyear', scale='tcb')
    e, s = (get_body_barycentric(b, T).xyz.to('au').value for b in ('earth', 'sun'))
    (x, y, z), a, d = e + 0.01 * (e - s), np.radians(ra), np.radians(dec)       # Gaia is 1 per cent farther out than the Earth
    return x * np.sin(a) - y * np.cos(a), x * np.cos(a) * np.sin(d) + y * np.sin(a) * np.sin(d) - z * np.cos(d)


def track(c, ra0, dec0, t, pe, pn):
    """east and north offset (mas) of a catalogue star from the reference point"""
    a, d, a0, d0 = map(np.radians, (c[0], c[1], ra0, dec0))
    R, s = np.degrees(1) * 3.6e6, np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a - a0)
    return (np.cos(d) * np.sin(a - a0) / s * R + c[3] * t + c[2] * pe,
            (np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a - a0)) / s * R + c[4] * t + c[2] * pn)


def share(c, lo=-HALF, hi=HALF):
    """share of a star's light between two edges across the scan; c = its distance from the window centre"""
    return 0.5 * (erf((hi - c) / SIGMA / 2**.5) - erf((lo - c) / SIGMA / 2**.5))


# ---------------------------------------------------------------- fits of the raw windows
def fit_window(lib, w, P, c, N=None, sep=0., ratio=0., known=False, slope=False):
    """flux, centre, flat background (and slope) of one window, maximum likelihood. Neighbour with line shape N at distance sep:
    moving with the star (Gaia's several-star fit), or known = light subtracted beforehand. Returns centre, chi2"""
    x, y, W, F = w['x'], w['y'], 1 / np.sqrt(np.clip(w['y'], 1, None) + RON**2), max(w['y'].max() - np.median(w['y']), 10) / 0.35
    fsub = max(y.sum() * 0.9, 10)
    for it in range(40):
        L, D, sub = w['gs'] * lib.at(P[0], x - c), w['gs'] * lib.at(P[1], x - c), 0.
        if N is not None and known:
            sub = fsub * ratio * w['gn'] * lib.at(N[0], x - c - sep)
        elif N is not None:
            L, D = L + ratio * w['gn'] * lib.at(N[0], x - c - sep), D + ratio * w['gn'] * lib.at(N[1], x - c - sep)
        A = np.array([L, -F * D, np.ones(len(x)) * w['gb']] + ([(x - x.mean()) / 300] if slope else [])).T
        AW = A * W[:, None]
        try:
            p = np.linalg.solve(AW.T @ AW, AW.T @ ((y - sub) * W))
        except np.linalg.LinAlgError:
            return np.nan, 1e9
        step = np.clip(p[1], -40, 40)
        F = max(p[0], 1.)
        fsub = F
        c += step
        model = A @ p - A[:, 1] * p[1] + sub
        W = 1 / np.sqrt(np.clip(model, 5, None) + RON**2)
        if abs(step) < 1e-4 and it > 4:
            break
    return c, float(((y - model)**2 * W**2).sum())


def fit_joint(lib, rows, Ps, Ns, sep, ratio):
    """Gaia's several-star fit: one separation and one flux ratio for all strips of a visit"""
    f = lambda q: sum(fit_window(lib, w, P, w['w'], N, q[0], np.exp(np.clip(q[1], -7, 3)))[1] for w, P, N in zip(rows, Ps, Ns))
    r = np.log(max(ratio, 3e-3))
    m = minimize(f, [sep, r], method='Nelder-Mead', options=dict(xatol=.05, fatol=.02, maxiter=150, initial_simplex=[[sep, r], [sep + 6, r], [sep, r + .25]]))
    s, k = m.x[0], np.exp(np.clip(m.x[1], -7, 3))
    return np.array([fit_window(lib, w, P, w['w'], N, s, k)[0] for w, P, N in zip(rows, Ps, Ns)]), s, k, m.fun


def correct_visit(lib, v, a, b, sc, pair, third):
    """correction for every strip, its systematic error, chi2/dof, neighbour matters?, usable?"""
    rows, bc = v['rows'], sc - b                                # bc: neighbour's distance from the window centre across the scan
    if v['cut']:                                                # shortened window: start and length across the scan of every sample
        lo = -HALF + 176.8 * (v['shape'] >> 4)
        hi, good = lo + 176.8 * ((v['shape'] & 15) + 1), v['shape'] != 255
        for w, s, n in zip(rows, sc, bc):
            if len(good) != len(w['x']) or good.sum() < 6 or not np.isfinite(s):
                return None
            w.update(gs=(share(s, lo, hi) / max(share(s), 1e-3))[good], gn=(share(n, lo, hi) / max(share(n), 1e-3))[good],
                     gb=((hi - lo) / 2 / HALF)[good], x=w['x'][good], y=w['y'][good])
            if w['gs'].max() < .3:
                return None
    ratio = 10**(-0.4 * (pair['lens'][5] - pair['back'][5])) * share(bc) / np.clip(share(sc), .3, None)
    Ps, Ns = ([lib(v['fov'], v['row'], w['strip'], w['gate'], v['year'], c) for w in rows] for c in (pair['back'][6], pair['lens'][6]))
    dof, A, R = max(sum(len(w['x']) - 3 for w in rows), 1), np.median(a), np.median(ratio)
    plain = np.array([fit_window(lib, w, P, w['w']) for w, P in zip(rows, Ps)])
    corr, sys, chi, k, seps, near = np.zeros(len(rows)), 0., np.nansum(plain[:, 1]), 0 * ratio, a, abs(A) < 2000 and R > 1e-3
    if near and v['multi'] and 100 < abs(A) < 1100:             # Gaia fitted two stars: only the colour of the line shape differs
        p, s1, k1, _ = fit_joint(lib, rows, Ps, Ps, A, R)
        q, s2, k2, chi = fit_joint(lib, rows, Ps, Ns, A, R)
        corr, k, seps = q - p, np.full(len(rows), k2), np.full(len(rows), s2)
        sys = .2 * abs(np.median(corr))
    elif near and not v['multi']:                               # Gaia fitted one star: remove the neighbour, brightness measured here
        known = lambda f: np.array([fit_window(lib, w, P, w['w'], N, s, f * r, known=True) for w, P, N, s, r in zip(rows, Ps, Ns, a, ratio)])
        f, ef, grid = 1., .3, np.array([0., .6, 1.2, 1.8])
        q = np.polyfit(grid, [np.nansum(known(g)[:, 1]) for g in grid], 2)
        if q[0] > 0 and abs(A) < 1250:                          # combine with the expected brightness, known to 30 per cent
            em = np.sqrt(max((q[2] - q[1]**2 / 4 / q[0]) / dof, 1) / q[0])
            f, ef = np.clip((-q[1] / 2 / q[0] / em**2 + 1 / .3**2) / (1 / em**2 + 1 / .3**2), 0, 8), (1 / em**2 + 1 / .3**2)**-.5
        z = known(f)
        corr, chi, k = z[:, 0] - plain[:, 0], np.nansum(z[:, 1]), f * ratio
        sys = np.hypot(.2, ef / max(f, .2)) * np.median(abs(corr))
    if third is not None and abs(np.median(third[0])) < 3500 and abs(np.median(third[1])) < 2500:       # glare of a third, bright star
        z = [[fit_window(lib, w, P, c, N, s, r, known=True, slope=sl)[0] for w, P, N, c, s, r in zip(rows, Ps, Ns, plain[:, 0], seps, k)] for sl in (True, False)]
        corr = corr + np.array(z[0]) - np.array(z[1])
        sys = np.hypot(sys, .3 * np.median(abs(np.array(z[0]) - np.array(z[1]))))
    return corr, sys, chi / dof, near, not (near and abs(A) < 100 and R > 3e-3)


# ---------------------------------------------------------------- mass
def visit_mean(rows, corr):
    w, e = np.array([r['w'] for r in rows]) + corr, np.maximum([r['e'] for r in rows], 1e-3)
    m = abs(w - np.median(w)) < 5 * np.maximum(1.4826 * np.median(abs(w - np.median(w))), e)
    if m.sum() < 3:
        return np.nan, np.nan
    W, c = 1 / e[m]**2, np.average(w[m], weights=1 / e[m]**2)
    return c, max(np.sqrt(max(((w[m] - c)**2 * W).sum() / (m.sum() - 1), 1) / W.sum()), .02)


def solve(w, e, s, c, t, pf, G):
    A = np.array([s, c, s * t, c * t, pf, G]).T / e[:, None]
    C = np.linalg.inv(A.T @ A)
    p = C @ (A.T @ (w / e))
    return p, np.sqrt(C[-1, -1]), (w / e - A @ p)


def weigh(w, e, T, pair, geo, fakes=0):
    """star's five parameters + theta_E^2, extra noise until chi2/dof = 1, outliers beyond 4.5 sigma removed one by one"""
    ra0, dec0, pe, pn = geo
    s, c, t, pf = np.sin(T['psi']), np.cos(T['psi']), T['t'], T['pf']
    le, ln = track(pair['lens'], ra0, dec0, t, pe, pn)
    use, p = np.isfinite(w), np.zeros(6)
    p[:5] = (pair['back'][0] - ra0) * 3.6e6 * np.cos(np.radians(dec0)), (pair['back'][1] - dec0) * 3.6e6, pair['back'][3], pair['back'][4], pair['back'][2]
    offset = lambda p, le, ln, t, pe, pn: (p[0] + p[2] * t + p[4] * pe - le, p[1] + p[3] * t + p[4] * pn - ln)
    while True:
        lo, hi, extra = 0., 5., 0.
        for i in range(34):
            De, Dn = offset(p, le, ln, t, pe, pn)
            G = (De * s + Dn * c) / (De**2 + Dn**2)
            p, err, res = solve(w[use], np.hypot(e, extra)[use], s[use], c[use], t[use], pf[use], G[use])
            if i >= 4:
                if (res**2).sum() > use.sum() - 6:
                    lo = extra
                elif extra == 0:
                    break
                else:
                    hi = extra
                extra = (lo + hi) / 2
        if abs(res).max() < 4.5:
            break
        use[np.where(use)[0][np.argmax(abs(res))]] = False
    scale, out = 1 / K / (pair['lens'][2] - max(pair['back'][2], 0)), []
    rng = np.random.default_rng(7)
    noise = w - p[5] * G                                        # the same visits with the measured bending taken out
    for i in range(fakes):                                      # ... tested against rotated, mirrored and time-shifted tracks
        dt, ph, mi = rng.uniform(-2.5, 2.5), rng.uniform(np.radians(25), np.radians(335)), rng.choice([-1, 1])
        q = parallax_vector(ra0, dec0, t + dt)
        X, Y = offset(p, *track(pair['lens'], ra0, dec0, t + dt, *q), t + dt, *q)
        E, N = mi * X * np.cos(ph) - Y * np.sin(ph), mi * X * np.sin(ph) + Y * np.cos(ph)
        f = solve(noise[use], np.hypot(e, extra)[use], s[use], c[use], t[use], pf[use], ((E * s + N * c) / np.clip(E**2 + N**2, 3e5, None))[use])
        out.append(f[0][5] / f[1])
    return p[5] * scale, err * scale, extra, use.sum(), np.sqrt((De**2 + Dn**2)[use].min()), np.array(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--fakes', type=int, default=0)
    n = ap.parse_args().fakes
    os.makedirs(CACHE, exist_ok=True)
    lib = Library()
    for pair in PAIRS:
        ra0, dec0, V = read_visits(pair['star'])
        ids = sorted(V)
        flat = {k: np.concatenate([[r[k] for r in V[i]['rows']] for i in ids]) for k in ('t', 'psi')}
        cut = np.cumsum([0] + [len(V[i]['rows']) for i in ids])
        pe, pn = parallax_vector(ra0, dec0, flat['t'])
        s, c = np.sin(flat['psi']), np.cos(flat['psi'])
        pos = {k: track(pair[k], ra0, dec0, flat['t'], pe, pn) for k in ('lens', 'back', 'third') if pair[k]}
        off = {k: ((q[0] - pos['back'][0]) * s + (q[1] - pos['back'][1]) * c, (q[0] - pos['back'][0]) * c - (q[1] - pos['back'][1]) * s) for k, q in pos.items()}
        across = -(pos['back'][0] * c - pos['back'][1] * s)     # Gaia's across-scan axis
        rec = []
        for j, i in enumerate(ids):
            m, v, ac = slice(cut[j], cut[j + 1]), V[i], np.array([r['ac'] for r in V[i]['rows']])
            z = correct_visit(lib, v, off['lens'][0][m], off['lens'][1][m], np.where(np.isfinite(ac), across[m] - ac, 0.), pair,
                              [x[m] for x in off['third']] if pair['third'] else None)
            if z is None:
                continue
            raw, cor = visit_mean(v['rows'], 0.), visit_mean(v['rows'], z[0])
            psi = np.arctan2(s[m].mean(), c[m].mean())
            rec.append((flat['t'][m].mean(), psi, v['pf'], *raw, *cor, z[1], z[2], z[3], z[4]))
        T = np.array(rec, dtype=[(k, 'f8') for k in ('t', 'psi', 'pf', 'w0', 'e0', 'w1', 'e1', 'sys', 'chi', 'near', 'ok')])
        far = T['near'] == 0
        ref = np.median(T['chi'][far]) if far.sum() > 8 else np.median(T['chi'])
        T = T[(T['chi'] < 6 * ref) & (T['ok'] == 1)]            # the same visits for the raw and the corrected mass
        bad = np.where(T['near'] == 1, np.sqrt(np.clip(T['chi'] / ref, 1, None)), 1.)
        q, bend = parallax_vector(ra0, dec0, T['t']), 0.
        if pair['third']:                                       # bending by the companion, mass known well enough
            (x, y), (u, v) = track(pair['back'], ra0, dec0, T['t'], *q), track(pair['third'], ra0, dec0, T['t'], *q)
            bend = K * pair['third'][5] * pair['third'][2] * ((x - u) * np.sin(T['psi']) + (y - v) * np.cos(T['psi'])) / ((x - u)**2 + (y - v)**2)
        print(f"\n{pair['name']} in front of Gaia DR4 {pair['star']}")
        for label, w, e in (('Gaia positions as published', T['w0'], T['e0'] * bad), ("white dwarf's light removed", T['w1'], np.hypot(T['e1'] * bad, T['sys']))):
            m, em, extra, nv, dmin, z = weigh(w - bend, e, T, pair, (ra0, dec0, *q), n)
            more = f'; strongest of {n} fake tracks {abs(z).max():.1f} sigma, real one {abs(m / em):.1f}' if n else ''
            print(f'  {label:28s} {m:5.2f} +- {em:.2f} Suns  ({nv} visits, closest {dmin:.0f} mas, extra noise {extra:.3f} mas{more})')


if __name__ == '__main__':
    main()
