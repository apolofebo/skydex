#!/usr/bin/env python3
"""Weigh bright nearby stars by the way they bend the light of a fainter star behind them, from public Gaia DR4 data,
with the glare of the bright star removed.

The problem: a bright star next to a faint one leaves a SLOPING background under the faint star's image. Gaia's fit
allows only a FLAT background (DR4 documentation, 3.3.7), so the faint star's position is pulled toward the bright star.
Gravity pushes it the other way, so uncorrected masses come out too small or negative.

Per star: fit each raw window (EPOCH_IMAGE) with star + sloping background, using the public line-spread library of
Marquart (Zenodo 25374000); compute, without noise, how far a flat-background fit of that model is shifted: the pull B;
subtract 0.90 B from Gaia's positions (EPOCH_ASTROMETRY); fit five motion parameters and the bending theta_E^2 / separation.

python3 glare.py                                  Proxima Centauri and its best background star
python3 glare.py --fakes 200                      the same, plus 200 fake lenses
python3 glare.py --pairs glare_pairs.csv --kind lens    every pair in the table (also: --kind control)
Control stars get the share of the predicted pull that is really in Gaia's positions, not a mass.
Needs numpy, astropy, requests. Files are kept in ./gaia_cache (about 1 MB per star).
"""
import argparse, csv, os, tarfile, time
import numpy as np, requests
from astropy.coordinates import get_body_barycentric
from astropy.io import fits
from astropy.time import Time

csv.field_size_limit(10**9)
CACHE = 'gaia_cache/'
GAIA = 'https://gea.esac.esa.int/data-server/data'
ZENODO = 'https://zenodo.org/api/records/25374000/files/gaia_dr4_pairs_c85a558.tar/content'
KAPPA = 0.90      # share of the predicted pull that is really in Gaia's positions (measured on single visits and control stars)
SYS = 0.15        # relative error given to the predicted pull
A_MIN = 2000.0    # mas: smallest along-scan distance to the bright star
K = 8.1440        # theta_E^2 [mas^2] = K * mass [Suns] * (parallax of lens - parallax of star) [mas]
# Zero point of the pull (small errors of the line-spread library that drift with time): cubic in (t-0.3)/3, t in years
# from 2017.5, for [window size in samples, telescope]; measured in windows without glare.
ZERO = {(18, 1): (0.02375, -0.05697, -0.06055, -0.03968),
        (18, 2): (-0.01823, 0.05096, 0.06442, 0.02287),
        (12, 1): (0.04488, -0.13065, -0.15114, -0.03627),
        (12, 2): (-0.03940, 0.16783, 0.10037, -0.05700)}

PROXIMA = dict(name='Proxima Centauri', lens=5853498713190525696, star=5853498713181091840, kind='lens',
               l_ra=217.38888872823364, l_dec=-62.67575450923386, l_plx=768.0238494578335, l_pmra=-3781.8649428218278, l_pmdec=769.617705503196, l_rv=-21.9, l_g=9.022,
               s_ra=217.38554628672512, s_dec=-62.674296924579345, s_plx=0.6402998941378358, s_pmra=-7.584362464429002, s_pmdec=-2.6956124060497473, s_g=15.717, s_bp_rp=1.5128)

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

def line_spread_library():
    """read one member of the Zenodo tar file with range requests (2.7 MB instead of the whole archive)"""
    path = CACHE + 'lsf_faint.fits'
    if not os.path.exists(path):
        get = lambda a, n: requests.get(ZENODO, headers={'Range': f'bytes={a}-{a + n - 1}'}, timeout=120).content
        pos = 0
        while True:
            h = tarfile.TarInfo.frombuf(get(pos, 512), 'utf-8', 'surrogateescape')
            if h.name.endswith('faint.fits'):
                open(path, 'wb').write(get(pos + 512, h.size))
                break
            pos += 512 + (h.size + 511) // 512 * 512
    return path

class Library:
    """empirical along-scan line-spread function for (telescope, row, strip, gate, year, colour)"""
    def __init__(self):
        with fits.open(line_spread_library()) as h:
            hd = h[0].header
            x = h['X'].data.astype(float)
            self.x0, self.dx = x[0], x[1] - x[0]
            self.c0, self.lo, self.hi = hd['COL_C0'], hd['COL_MIN'] - hd['COL_CLIP'], hd['COL_MAX'] + hd['COL_CLIP']
            self.edges = [hd[f'YEDGE{i}'] for i in range(hd['NYEDGE'])]
            self.base, self.cor, self.cache = {}, {}, {}
            for r in h['BASE'].data:
                kind = str(r['KIND']).strip()
                key = (int(r['FOV']), int(r['ROW']), int(r['STRIP'])) if kind == 'ccd' else (int(r['STRIP']),) if kind == 'strip' else ()
                self.base[key] = r['PROFILE'].astype(float)
            for r in h['CORR'].data:
                self.cor[str(r['KIND']).strip(), str(r['ID']).strip()] = r['PROFILE'].astype(float)

    def __call__(self, fov, row, strip, gate, year, colour):
        gate = 4 if 0 < gate <= 5 else 7 if gate in (6, 7) else gate
        key = (fov, row, strip, gate, int(np.digitize(year, self.edges)))
        if key not in self.cache:
            p = self.base.get(key[:3], self.base.get((strip,), self.base.get(())))
            p = p + self.cor.get(('gate', str(gate)), 0) + self.cor.get(('time', str(key[4])), 0)
            self.cache[key] = p + (np.clip(colour, self.lo, self.hi) - self.c0) * self.cor['colour', 'D']
        return self.cache[key]

    def at(self, p, u):
        """profile p at offsets u (mas), linear interpolation, zero outside"""
        q = (u - self.x0) / self.dx
        i = np.clip(q.astype(int), 0, len(p) - 2)
        return np.where((q >= 0) & (q < len(p) - 1), p[i] + (p[i + 1] - p[i]) * (q - i), 0.)

def numbers(text):
    text = text.strip().strip('()')
    return np.array([np.nan if v.strip() in ('', 'NaN', 'null') else float(v) for v in text.split(',')]) if text else np.array([])

def read_positions(star):
    """Gaia's along-scan position w (mas), its error, scan angle and parallax factor for each visit and detector"""
    rows, origin = [], None
    for r in csv.DictReader(open(download(star, 'EPOCH_ASTROMETRY'))):
        origin = float(r['ra0']), float(r['dec0'])
        if '' in (r['obs_time_bary_corr'], r['centroid_pos_al'], r['parallax_factor_al']):
            continue
        t, w, e, psi = (numbers(r[c]) for c in ('obs_time_tcb', 'centroid_pos_al', 'centroid_pos_error_al', 'scan_pos_angle'))
        for j in range(2, len(w)):  # 0 = sky mapper, 1 = AF1 (blurrier): not used
            if np.isfinite(w[j]) and np.isfinite(e[j]):
                rows.append((int(r['transit_id']), j, (t[j] + float(r['obs_time_bary_corr'])) / 1e9 / 86400 / 365.25 - 7.5,
                             w[j], e[j], np.radians(psi[j]), float(r['parallax_factor_al']), r['multipeak'] == 'true'))
    names = 'visit ccd t w e psi pf multi'.split()
    return np.array(rows, dtype=list(zip(names, 'i8 i4 f8 f8 f8 f8 f8 ?'.split()))), origin

def read_windows(star):
    """raw samples, summed across scan, on Gaia's along-scan axis"""
    out = {}
    for r in csv.DictReader(open(download(star, 'EPOCH_IMAGE'))):
        v = int(r['transit_id'])
        rev = 204800 * ((v >> 17) & 0x3FFFFFFFFFF) / 21600e9       # spacecraft revolution from the visit number
        if rev < 1317:                                             # before the mirrors were first cleaned
            continue
        year = 2010.0 + (1666.4375 + (rev - 1078.3795) / 4) / 365.25
        na, nc = numbers(r['n_samp_al']).astype(int), numbers(r['n_samp_ac']).astype(int)
        start, size, gate, s = (numbers(r[c]) for c in ('sample_pos_al', 'sample_size_al', 'gates', 'af19_samples'))
        k = 0
        for i in range(1, len(na)):
            n = na[i] * nc[i]
            y = s[k:k + n]
            k += max(n, 0)
            if n <= 0 or len(y) < n or i >= len(start) or not np.isfinite(start[i]) or not np.isfinite(y).all():
                continue
            out[v, i] = dict(x=start[i] + size[i] * np.arange(na[i]), y=y.reshape(na[i], nc[i]).sum(1), fov=1 + ((v >> 15) & 3),
                             row=int(r['ccd_row']), gate=int(gate[i]) if np.isfinite(gate[i]) else 0, year=year)
    return out

# ---------------------------------------------------------------- the glare in one window
def fit_window(q, lib, p, dp, c):
    """maximum likelihood fit (photon noise): flux, centre, constant and slope. Returns centre, flux, background, chi2/dof"""
    x, y = q['x'], q['y']
    W = 1 / np.sqrt(np.clip(y, 1, None) + 16)
    F = max(y.max() - np.median(y), 10) / 0.35
    for it in range(25):
        A = np.c_[lib.at(p, x - c), -F * lib.at(dp, x - c), np.ones(len(x)), (x - x.mean()) / 300]
        N = (A * W[:, None]).T @ (A * W[:, None])
        if not np.isfinite(N).all() or np.linalg.cond(N) > 1e15:
            return None
        s = np.linalg.solve(N, (A * W[:, None]).T @ (y * W))
        d = np.clip(s[1], -40, 40)
        F, c = max(s[0], 1.), c + d
        W = 1 / np.sqrt(np.clip(A @ s - A[:, 1] * s[1], 5, None) + 16)
        if abs(d) < 1e-4 and it > 2:
            break
    return c, s[0], s[2] + s[3] * (x - x.mean()) / 300, (((y - A @ s) * W) ** 2).sum() / (len(x) - 4)

def pull(q, lib, p, dp, c, F, bg):
    """shift (mas) of a fit with a flat background when the true background is bg: no noise involved"""
    x, d, b = q['x'], 0., max(np.median(bg), 0)
    y = F * lib.at(p, x - c) + bg
    for _ in range(6):
        L = lib.at(p, x - c - d)
        A = np.c_[L, -F * lib.at(dp, x - c - d), np.ones(len(x))]
        N = A.T @ (A / (np.clip(F * L + b, 5, None) + 16)[:, None])
        if not np.isfinite(N).all() or np.linalg.cond(N) > 1e14:
            return np.nan
        s = np.linalg.solve(N, A.T @ (y / (np.clip(F * L + b, 5, None) + 16)))
        d, b = d + s[1], max(s[2], 0)
        if abs(d) > 60 or abs(s[1]) < 1e-5:
            break
    return d if abs(d) < 60 else np.nan

# ---------------------------------------------------------------- geometry
def parallax_factors(ra, dec, t):
    T = Time(2017.5 + np.round(t, 6), format='jyear', scale='tcb')
    e, s = (get_body_barycentric(b, T).xyz.to_value('au') for b in ('earth', 'sun'))
    x, y, z = e + 0.01 * (e - s)                                   # Gaia sits 1 percent farther out than Earth
    a, d = np.radians(ra), np.radians(dec)
    return x * np.sin(a) - y * np.cos(a), x * np.cos(a) * np.sin(d) + y * np.sin(a) * np.sin(d) - z * np.cos(d)

def lens_path(o, origin, t):
    """bright star's position east and north of the origin (mas), epoch 2017.5 + t"""
    a, d, a0, d0 = map(np.radians, (o['l_ra'], o['l_dec'], *origin))
    c = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a - a0)
    R, (pe, pn) = np.degrees(1) * 3.6e6, parallax_factors(*origin, t)
    f = 1 - t * o['l_rv'] * o['l_plx'] / 977792.2                  # perspective change of the proper motion
    return (np.cos(d) * np.sin(a - a0) / c * R + o['l_pmra'] * t * f + o['l_plx'] * pe,
            (np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a - a0)) / c * R + o['l_pmdec'] * t * f + o['l_plx'] * pn)

def star_path(p, origin, t):
    pe, pn = parallax_factors(*origin, t)
    return p[0] + p[2] * t + p[4] * pe, p[1] + p[3] * t + p[4] * pn

# ---------------------------------------------------------------- one row per visit
def visit_table(o, lib):
    R, origin = read_positions(o['star'])
    win = read_windows(o['star'])
    s0 = [(o['s_ra'] - origin[0]) * 3.6e6 * np.cos(np.radians(origin[1])), (o['s_dec'] - origin[1]) * 3.6e6, o['s_pmra'], o['s_pmdec'], o['s_plx']]
    X, Y = lens_path(o, origin, R['t'])
    x, y = star_path(s0, origin, R['t'])
    along = (X - x) * np.sin(R['psi']) + (Y - y) * np.cos(R['psi'])
    B, chi, fov = np.full(len(R), np.nan), np.full(len(R), np.nan), np.zeros(len(R), int)
    for k, r in enumerate(R):
        q = win.get((r['visit'], r['ccd']))
        if q is None:
            continue
        p = lib(q['fov'], q['row'], int(r['ccd']), q['gate'], q['year'], o['s_bp_rp'])
        dp = np.gradient(p, lib.dx)
        f = fit_window(q, lib, p, dp, r['w'])
        if f is not None and f[1] > 0:
            B[k], chi[k], fov[k] = pull(q, lib, p, dp, *f[:3]), f[3], q['fov']
    out, ok = [], np.isfinite(B) & (abs(B) < 6)
    for v in np.unique(R['visit'][ok]):
        m = ok & (R['visit'] == v)
        if m.sum() < 4:
            continue
        w, s = R['w'][m], np.maximum(R['e'][m], 1e-3)
        dev = abs(w - np.median(w))
        g = np.where(m)[0][dev < 5 * np.maximum(1.4826 * np.median(dev), s)]
        if len(g) < 4:
            continue
        w, W = R['w'][g], 1 / np.maximum(R['e'][g], 1e-3) ** 2
        mean = (w * W).sum() / W.sum()
        half = [np.where(m & (R['ccd'] % 2 == h))[0] for h in (0, 1)]          # pull from even and from odd detectors
        b = [np.average(B[h], weights=1 / np.maximum(R['e'][h], 1e-3) ** 2) if len(h) > 1 else np.nan for h in half]
        scatter = ((w - mean) ** 2 * W).sum() / (len(g) - 1)
        out.append((R['t'][g].mean(), mean, max(np.sqrt(max(scatter, 1) / W.sum()), 0.02), np.arctan2(np.sin(R['psi'][g]).mean(), np.cos(R['psi'][g]).mean()),
                    R['pf'][g[0]], (B[g] * W).sum() / W.sum(), B[g].std(ddof=1) / np.sqrt(len(g)), np.median(chi[g]), along[g].mean(), fov[g[0]], R['multi'][g[0]], *b))
    T = np.array(out, dtype=list(zip('t w e psi pf B eB chi along fov multi B0 B1'.split(), 'f8 f8 f8 f8 f8 f8 f8 f8 f8 i4 ? f8 f8'.split())))
    size = 18 if 13 <= o['s_g'] < 16 else 12
    for f in (1, 2):
        for c in ('B', 'B0', 'B1'):
            T[c] -= np.where(T['fov'] == f, np.polyval(ZERO[size, f][::-1], (T['t'] - 0.3) / 3), 0)
    return T, origin

# ---------------------------------------------------------------- motion + bending
def fit_star(o, T, origin, kappa, fake=None, extra=None, bending=True):
    """five motion parameters and theta_E^2, with extra scatter so that chi2/dof = 1 and clipping at 4.5 sigma"""
    use = ~T['multi'] & (abs(T['along']) > A_MIN)
    y = T['w'] - kappa * T['B']
    e = np.hypot(T['e'], kappa * T['eB']) * np.sqrt(np.clip(T['chi'] / np.median(T['chi'][use]), 1, 50))
    e = np.hypot(e, SYS * T['B'] * (kappa > 0))
    s, c, t = np.sin(T['psi']), np.cos(T['psi']), T['t']
    p = np.zeros(5)
    for _ in range(4):                                             # the separation needs the star's fitted path
        tt = t + (fake['dt'] if fake else 0)
        (sx, sy), (lx, ly) = star_path(p, origin, tt), lens_path(o, origin, tt)
        x, z = sx - lx, sy - ly                                    # from the lens to the star
        if fake:                                                   # same path, mirrored, turned and shifted in time
            z = z * fake['mirror']
            x, z = np.cos(fake['turn']) * x - np.sin(fake['turn']) * z, np.sin(fake['turn']) * x + np.cos(fake['turn']) * z
        D = np.hypot(x, z)
        bend = (x * s + z * c) / D ** 2                            # along-scan shift per unit theta_E^2
        A = np.c_[s, c, s * t, c * t, T['pf'], bend] if bending else np.c_[s, c, s * t, c * t, T['pf']]
        if extra is not None:
            A = np.c_[A, extra]
        for _ in range(12):
            def solve(j):
                W = 1 / np.hypot(e[use], j)
                C = np.linalg.inv((A[use] * W[:, None]).T @ (A[use] * W[:, None]))
                q = C @ (A[use].T @ (y[use] * W ** 2))
                r = y[use] - A[use] @ q
                return q, C, r, ((r * W) ** 2).sum() / (use.sum() - A.shape[1])
            (q, C, r, chi), j, lo, hi = solve(0.), 0., 0., 10.
            if chi > 1:
                for _ in range(26):
                    j = (lo + hi) / 2
                    q, C, r, chi = solve(j)
                    lo, hi = (j, hi) if chi > 1 else (lo, j)
            off = abs(r) / np.hypot(e[use], j)
            if off.max() < 4.5:
                break
            use[np.where(use)[0][np.argmax(off)]] = False
        p = q[:5]
    n = 5
    return dict(theta2=q[n] if bending else 0., err=np.sqrt(C[n, n]) if bending else 0., scatter=j, n=int(use.sum()), nearest=D[use].min() / 1e3, bend=bend,
                use=use, weight=1 / np.hypot(e, j), base=A[:, :5])

def pull_share(o, lib):
    """control stars: how much of the predicted pull is really in Gaia's positions? Returns numerator and denominator.
    The product of the pulls from even and odd detectors keeps the noise of the prediction out."""
    T, origin = visit_table(o, lib)
    f = fit_star(o, T, origin, KAPPA, bending=False)
    u, W = f['use'] & np.isfinite(T['B0'] + T['B1']), f['weight']
    Q = np.linalg.qr((f['base'] * W[:, None])[u])[0]
    y, b0, b1 = (v - Q @ (Q.T @ v) for v in ((T[c] * W)[u] for c in ('w', 'B0', 'B1')))
    n, d = (b0 @ y + b1 @ y) / 2, b0 @ b1
    print(f"  measured / predicted pull {n / d:5.2f} +- {abs(d) ** -0.5:.2f}   visits {f['n']}   typical pull {T['B'][f['use']].std():.2f} mas")
    return n, d

def weigh(o, lib, fakes=0):
    T, origin = visit_table(o, lib)
    scale, res = K * (o['l_plx'] - o['s_plx']), {}
    for name, kappa in (('raw', 0.), ('corrected', KAPPA if o['s_g'] >= 13 else 0.)):
        f = res[name] = fit_star(o, T, origin, kappa)
        print(f"  {name:9s} mass {f['theta2'] / scale:7.3f} +- {f['err'] / scale:.3f} Suns   visits {f['n']}   closest {f['nearest']:.2f} arcsec   extra scatter {f['scatter']:.3f} mas")
    if fakes:
        rng, z = np.random.default_rng(1), []
        for _ in range(fakes):                                     # the real bending is fitted along with each fake one
            fk = dict(turn=np.radians(rng.uniform(30, 330)), dt=rng.uniform(-1, 1), mirror=rng.choice([-1, 1]))
            f = fit_star(o, T, origin, KAPPA, fake=fk, extra=res['corrected']['bend'])
            z.append(f['theta2'] / f['err'])
        spread = np.subtract(*np.percentile(z, [84, 16])) / 2
        print(f"  {fakes} fake lenses scatter {spread:.2f} times their errors, so the honest error is +- {res['corrected']['err'] / scale * max(1, spread):.3f} Suns")
    return res

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--pairs', help='table of pairs (glare_pairs.csv)')
    ap.add_argument('--kind', default='lens', choices=['lens', 'control'])
    ap.add_argument('--fakes', type=int, default=0)
    a = ap.parse_args()
    os.makedirs(CACHE, exist_ok=True)
    lib, todo = Library(), [PROXIMA]
    if a.pairs:
        text = ('name', 'kind')
        todo = [{k: v if k in text else int(v) if k in ('lens', 'star') else float(v or 0) for k, v in r.items()} for r in csv.DictReader(open(a.pairs)) if r['kind'] == a.kind]
    share = []
    for o in todo:
        print(f"{o['name']}, faint star Gaia DR4 {o['star']} (G {o['s_g']:.1f})", flush=True)
        if o['kind'] == 'control':
            share.append(pull_share(o, lib))
        else:
            weigh(o, lib, a.fakes)
    if share:
        n, d = np.sum(share, axis=0)
        print(f'all {len(share)} control stars: measured / predicted pull {n / d:.2f} +- {d ** -0.5:.2f}')

if __name__ == '__main__':
    main()
