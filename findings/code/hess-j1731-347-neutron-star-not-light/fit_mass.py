#!/usr/bin/env python3
"""Mass and radius of XMMU J173203.3-344518 with calibration errors: the core of the second analysis.

Needs the public XMM-Newton data (spectra from extract_xmm.sh), numpy, scipy, astropy and emcee,
and, once, XSPEC with its Python module (the carbatm, nsx, nsatmos, xscat and TBabs models).

    python fit_mass.py tables                      # writes model_tables.npz with XSPEC, about a minute
    python fit_mass.py fit --spectra spectra       # the main result: 20 arcsec, 1 to 5 keV, 2.5 kpc
    python fit_mass.py fit --atmosphere nsx        # second carbon model
    python fit_mass.py fit --distance 1.8          # another distance (4.8% error)
    python fit_mass.py fit --set 2014              # the 2014 observation alone; --set all: with the others

The choices were written down before the first mass was fitted, see DECISION.md.
"""
import argparse
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TABLES = os.path.join(HERE, 'model_tables.npz')
GM = 1.476625                                     # km per Sun
GRID = '0.3 2.0 170 lin, 4.0 133 lin, 12.0 200 lin'   # photon energies, keV
OBS = ['0405680201', '0694030101', '0722090101']
CAMERAS = ('pn', 'mos1', 'mos2')

# dust: position of each sheet (0 us, 1 the star) and its strength (1 = xscat at NH 2.1e22), as measured in the images
LAYOUTS = {'three sheets': ([.92, .78, .30], [.16, .23, .52]),
           'two sheets': ([.89, .46], [.27, .53]),
           'even': (list(np.arange(.05, .98, .1)), [.099] * 10)}
# star next to the target (hot gas, kT 0.6 keV): share of its light inside the source circle
NEIGHBOUR = {50: .9, 40: .75, 37.5: .7, 20: 0.}
NEIGHBOUR_NORM, NEIGHBOUR_NH = 1.45e-4, 2.5


def logg(M, R):
    return np.log10(1.32712e26 * M / (R * 1e5) ** 2 / np.sqrt(np.maximum(1 - 2 * GM * M / R, 1e-9)))


# ---------------------------------------------------------------- model tables
def build_tables(path=TABLES):
    import xspec as X
    X.Xset.chatter = 0
    X.Xset.abund, X.Xset.xsect = 'wilm', 'vern'

    def start(expr):
        X.AllModels.clear()
        X.AllModels.setEnergies(GRID)
        return X.Model(expr)
    val = lambda m: np.array(m.values(0))
    out = {}
    m = start('TBabs*powerlaw')
    m.powerlaw.PhoIndex = 0
    m.TBabs.nH = 0
    f0 = val(m)
    m.TBabs.nH = 1
    out['absorption'] = -np.log(val(m) / f0)
    out['energy'] = np.array(m.energies(0))
    # dust: optical depth per 1e22 left after the light scattered back into a circle of radius r
    xs = [.05, .1, .15, .2, .25, .3, .35, .4, .45, .46, .5, .55, .6, .65, .7, .75, .78, .8, .85, .88, .89, .9, .92, .95, .98]
    rs = [1, 2, 3, 5, 7, 10, 15, 20, 30, 37.5, 40, 50, 60, 80, 100, 120, 150, 180, 210, 234.9]
    m = start('xscat*powerlaw')
    m.powerlaw.PhoIndex, m.xscat.DustModel, m.xscat.NH = 0, 1, 0
    f0, K = val(m), np.zeros((len(xs), len(rs), len(out['absorption'])))
    m.xscat.NH = 1
    for i, x in enumerate(xs):
        for j, r in enumerate(rs):
            m.xscat.Xpos, m.xscat.Rext = x, r
            K[i, j] = -np.log(val(m) / f0)
    out.update(dust=K, dust_x=xs, dust_r=rs)
    m = start('apec')
    m.setPars(.6, 1., 0., 1.)
    out['neighbour'] = val(m)
    # atmospheres, whole surface, at 2.5 kpc
    M, R = np.arange(.6, 2.801, .05), np.arange(6, 20.01, .25)
    for name, T in (('carbatm', np.arange(1., 3.601, .05)), ('nsx', np.arange(1., 3.601, .1))):
        m = start(name)
        C = np.zeros((len(T), len(M), len(R), len(out['absorption'])), np.float32)
        for a, t in enumerate(T):
            for b, mm in enumerate(M):
                for c, r in enumerate(R):
                    if r < 2.75 * GM * mm or not 13.65 <= logg(mm, r) <= 14.95:
                        continue
                    m.setPars(*((float(t), float(mm), float(r), 16.) if name == 'carbatm' else (float(np.log10(t * 1e6)), float(mm), float(r), 2.5, 6, 1.)))
                    C[a, b, c] = val(m)
        out[name], out[name + '_T'] = C, T
    out.update(M=M, R=R)
    # one fixed star of 1.4 Suns and 12 km (for fit_rivals.py), and blackbodies
    for name, T in (('carbatm', np.arange(1., 4.001, .05)), ('nsx', np.arange(1., 4.001, .05)), ('nsatmos', np.arange(1., 3.161, .06))):
        m = start(name)
        f = []
        for t in T:
            m.setPars(*{'carbatm': (float(t), 1.4, 12., 16.), 'nsx': (float(np.log10(t * 1e6)), 1.4, 12., 2.5, 6, 1.),
                        'nsatmos': (float(np.log10(t * 1e6)), 1.4, 12., 2.5, 1.)}[name])
            f.append(val(m))
        out['fixed_' + name], out['fixed_' + name + '_T'] = np.array(f), T
    m = start('bbodyrad')
    kT = np.geomspace(.08, 1., 60)
    f = []
    for t in kT:
        m.setPars(float(t), 1.)
        f.append(val(m))
    out['blackbody'], out['blackbody_kT'] = np.array(f), kT
    np.savez(path, **out)


class Tables:
    def __init__(s, path=TABLES):
        s.z = np.load(path)
        s.E = s.z['energy']
        s.width, s.mid = np.diff(s.E), .5 * (s.E[1:] + s.E[:-1])
        s.sig = s.z['absorption']
        s.x, s.r, s.K = s.z['dust_x'], s.z['dust_r'], s.z['dust']
        s.neighbour = s.z['neighbour'] * NEIGHBOUR_NORM * np.exp(-NEIGHBOUR_NH * s.sig)
        s.cache = {}

    def circle(s, x, r):
        """light lost from a circle of radius r (optical depth per 1e22) for one sheet at x"""
        i = np.clip(np.searchsorted(s.x, x), 1, len(s.x) - 1)
        j = np.clip(np.searchsorted(s.r, r), 1, len(s.r) - 1)
        u, v = (x - s.x[i - 1]) / (s.x[i] - s.x[i - 1]), (r - s.r[j - 1]) / (s.r[j] - s.r[j - 1])
        return (1 - u) * ((1 - v) * s.K[i - 1, j - 1] + v * s.K[i - 1, j]) + u * ((1 - v) * s.K[i, j - 1] + v * s.K[i, j])

    def dust(s, layout, r, background):
        """loss from the source circle, plus the glow that the background region wrongly takes off"""
        tot = np.zeros(len(s.mid))
        for x, w in zip(*LAYOUTS[layout]):
            k = s.circle(x, r).copy()
            if background[0] == 'ring':
                k += (s.circle(x, background[1]) - s.circle(x, background[2])) * r * r / (background[2] ** 2 - background[1] ** 2)
            else:                                 # a circle whose centre is background[1] away
                a, b = min(background[1] - 25, 205), min(background[1], 234.9)
                k += (s.circle(x, a) - s.circle(x, b)) / (b * b - a * a) * r * r
            tot += 2.1 * w * k
        return tot

    def atmosphere(s, name, T, M, R):
        if name not in s.cache:
            s.cache[name] = np.log(np.maximum(s.z[name], 1e-30)).astype(np.float32), s.z[name + '_T'], s.z['M'], s.z['R']
        L, *axes = s.cache[name]
        ix, w = [], []
        for g, v in zip(axes, (T, M, R)):
            q = (v - g[0]) / (g[1] - g[0])
            i = int(np.clip(q, 0, len(g) - 2))
            ix.append(i)
            w.append(q - i)
        i, j, k = ix
        q = L[i:i + 2, j:j + 2, k:k + 2]
        for a in w:
            q = q[0] * (1 - a) + q[1] * a
        return np.exp(q)


# ---------------------------------------------------------------- spectra
def read_response(rmf, arf, E):
    """effective area times redistribution on the common energy grid"""
    from astropy.io import fits
    with fits.open(rmf) as h:
        m = [x for x in h if x.name in ('MATRIX', 'SPECRESP MATRIX')][0]
        d, eb = m.data, h['EBOUNDS'].data
        M = np.zeros((len(d), len(eb)), np.float32)
        first = int(eb['CHANNEL'][0])
        for i in range(len(d)):
            k, row = 0, np.asarray(d['MATRIX'][i])
            for a, n in zip(np.atleast_1d(d['F_CHAN'][i])[:d['N_GRP'][i]], np.atleast_1d(d['N_CHAN'][i])):
                M[i, int(a) - first:int(a) - first + int(n)] = row[k:k + int(n)]
                k += int(n)
        lo, hi = d['ENERG_LO'].astype(float), d['ENERG_HI'].astype(float)
        e0, e1 = eb['E_MIN'].astype(float), eb['E_MAX'].astype(float)
    with fits.open(arf) as h:
        a = h['SPECRESP'].data
        A = np.interp(.5 * (lo + hi), .5 * (a['ENERG_LO'] + a['ENERG_HI']), a['SPECRESP'].astype(float))
    ov = np.minimum(hi[:, None], E[None, 1:]) - np.maximum(lo[:, None], E[None, :-1])
    return (np.maximum(ov, 0) / np.diff(E)[None]).T @ (M * A[:, None]), e0, e1


class Spectrum:
    """bins of at least 30 counts and a third of the energy resolution"""

    def __init__(s, folder, obs, camera, radius, emin, emax, E):
        from astropy.io import fits
        p = os.path.join(folder, '%s_%s_%g' % (obs, camera, radius))
        with fits.open(p + '_src.pha') as h, fits.open(p + '_bkg.pha') as g:
            h, g = h['SPECTRUM'], g['SPECTRUM']
            c, b = h.data['COUNTS'].astype(float), g.data['COUNTS'].astype(float)
            s.exposure = h.header['EXPOSURE']
            s.scale = s.exposure * h.header['BACKSCAL'] / (g.header['EXPOSURE'] * g.header['BACKSCAL'])
        F, e0, e1 = read_response(p + '.rmf', p + '.arf', E)
        s.obs, s.camera, s.radius, s.small_window = obs, camera, radius, obs == '0722190201'
        res = lambda e: 1e-3 * np.sqrt((65 ** 2 + 55 ** 2 * e) if camera == 'pn' else (45 ** 2 + 50 ** 2 * e))
        mid = .5 * (e0 + e1)
        i, end = np.searchsorted(mid, emin), np.searchsorted(mid, emax)
        ed = [i]
        while i < end:
            j = i + 1
            while j < end and (e1[j - 1] - e0[i] < res(mid[i]) / 3 or c[i:j].sum() < 30):
                j += 1
            if j >= end:
                if c[i:end].sum() < 30 and len(ed) > 1:
                    ed[-1] = end
                else:
                    ed.append(end)
                break
            ed.append(j)
            i = j
        ed = np.array(ed)
        add = lambda v: np.diff(np.r_[0, np.cumsum(v)][ed])
        s.counts, s.back = add(c), s.scale * add(b)
        s.back_var = s.scale ** 2 * np.maximum(add(b), 1.)
        cum = np.concatenate([np.zeros((len(F), 1)), np.cumsum(F.astype(float), 1)], 1) * s.exposure
        fold = lambda q: (cum[:, q[1:]] - cum[:, q[:-1]]).T
        s.F = fold(ed)
        ch = e1[100] - e0[100]
        n = max(1, int(round(.005 / ch)))
        s.dF = (fold(np.clip(ed - n, 0, len(c))) - fold(np.clip(ed + n, 0, len(c)))) / 2 * .005 / (n * ch)  # change for +5 eV
        s.energy = .5 * (e0[ed[:-1]] + e1[ed[1:] - 1])

    def background_region(s):
        return ('circle', 173.) if s.small_window else ('circle', 235.) if s.camera == 'pn' else ('ring', 90., 200.)


# ---------------------------------------------------------------- likelihood
class Likelihood:
    """Normal likelihood with the variance taken from the model. Calibration errors enter as extra covariance:
    per camera a level (4%), a smooth wiggle through the knots and an energy shift of 5 eV; per spectrum the
    background level (4%); for all cameras together a level (5%) and a tilt (4% per factor e in energy)."""
    KNOTS = (np.array([1., 1.25, 1.6, 2.1, 2.8, 3.7, 5.]), np.array([.06, .03, .03, .03, .03, .03, .03]))
    WIDE = (np.array([.5, .75, 1., 1.25, 1.6, 2.1, 2.8, 3.7, 5., 8.]), np.array([.10, .08, .06, .03, .03, .03, .03, .03, .03, .05]))

    def __init__(s, spectra, tables, layout='three sheets', calibration='full', knots=None):
        s.t, s.cal, s.knots = tables, calibration, knots or s.KNOTS
        s.groups, s.sp = {}, []
        for x in spectra:
            s.groups.setdefault((x.radius, x.background_region()), []).append(x)
        s.parts = []
        for (r, bg), g in s.groups.items():
            K = tables.dust(layout, r, bg) / sum(LAYOUTS['three sheets'][1])
            F = np.vstack([x.F for x in g])
            s.parts.append((K, F, F @ (tables.neighbour * NEIGHBOUR[r])))
            s.sp += g
        cat = lambda n: np.concatenate([getattr(x, n) for x in s.sp])
        s.net, s.back, s.back_var = cat('counts') - cat('back'), cat('back'), cat('back_var')
        s.energy, s.dF = cat('energy'), np.vstack([x.dF for x in s.sp])
        s.camera = np.concatenate([[x.camera + ('_sw' if x.small_window else '')] * len(x.counts) for x in s.sp])
        s.index = np.concatenate([[i] * len(x.counts) for i, x in enumerate(s.sp)])
        s.n = len(s.net)
        s.set_calibration(None)

    def fluxes(s, flux, nh, strength):
        f = flux * np.exp(-nh * s.t.sig)
        return [f * np.exp(-strength * K) for K, _, _ in s.parts]

    def model(s, *p):
        return np.concatenate([F @ f + nb for (_, F, nb), f in zip(s.parts, s.fluxes(*p))])

    def set_calibration(s, p):
        """linear calibration errors; p = parameters of model(), needed for the energy shift"""
        s.B = s.BB = None
        if s.cal == 'none':
            return
        if s.cal == 'scale':                      # only a free level of 5% per spectrum
            s.B = np.array([(s.index == i) * .05 for i in range(len(s.sp))]).T
            s.BB = np.zeros((s.n, 0))
            return
        kn, ks = s.knots
        le, lk, col = np.log(np.clip(s.energy, kn[0], kn[-1])), np.log(kn), []
        for c in sorted(set(s.camera)):
            q = (s.camera == c) * 1.
            col.append(.04 * q)
            col += [q * np.interp(le, lk, np.eye(len(kn))[i]) * ks[i] for i in range(len(kn))]
            if p is not None:
                d, n = [], 0
                for (_, F, _), f in zip(s.parts, s.fluxes(*p)):
                    d.append(s.dF[n:n + len(F)] @ f)
                    n += len(F)
                col.append(q * np.concatenate(d) / np.maximum(s.model(*p), 1e-3))
        col += [.05 * np.ones(s.n), .04 * np.log(s.energy / 2.2)]
        s.B = np.array(col).T
        s.BB = np.array([(s.index == i) * .04 * s.back for i in range(len(s.sp))]).T

    def chi2(s, *p):
        """chi-square with calibration errors, ln det of the covariance, chi-square without calibration errors"""
        m = s.model(*p)
        v = np.maximum(m, 1e-3) + s.back + s.back_var
        r = s.net - m
        c0, ld = (r * r / v).sum(), np.log(v).sum()
        if s.B is None:
            return c0, ld, c0
        U = np.hstack([m[:, None] * s.B, s.BB])
        L = np.linalg.cholesky(np.eye(U.shape[1]) + U.T @ (U / v[:, None]))
        y = np.linalg.solve(L, U.T @ (r / v))
        return c0 - y @ y, ld + 2 * np.log(np.diag(L)).sum(), c0


class Star:
    """parameters: temperature MK, mass Suns, radius km, absorption 1e22, distance kpc, dust strength"""
    START = [(t, m, r) for m, r in ((.9, 10.), (1.5, 11.5), (2.1, 13.5)) for t in (1.7, 2.2)]

    def __init__(s, like, atmosphere='carbatm', distance=2.5, error=.12):
        s.l, s.a, s.D, s.sD = like, atmosphere, distance, error

    def pars(s, x):
        return s.l.t.atmosphere(s.a, *x[:3]) * (2.5 / x[4]) ** 2, x[3], x[5]

    def lnp(s, x):
        T, M, R, nh, D, d = x
        if not (1 <= T <= 3.6 and .6 <= M <= 2.8 and 6 <= R <= 20 and .5 <= nh <= 4 and .4 <= d <= 1.6 and D > .3 and R >= 2.9 * GM * M and 13.7 <= logg(M, R) <= 14.9):
            return -np.inf
        c, ld, _ = s.l.chi2(*s.pars(x))
        p = -.5 * (c + ld) - .5 * ((D - s.D) / s.sD) ** 2 - .5 * ((d - .9) / (.10 if d < .9 else .15)) ** 2
        return p if np.isfinite(p) else -np.inf

    def best(s, starts=None):
        from scipy.optimize import minimize
        f = lambda x: -max(s.lnp(x), -1e12)
        run = lambda x: minimize(f, x, method='Nelder-Mead', options=dict(maxiter=1500, xatol=1e-3, fatol=1e-2, adaptive=True))
        o = min((run(x) for x in (starts or [[*q, 2., s.D, .9] for q in s.START])), key=lambda o: o.fun)
        return run(o.x).x

    def sample(s, walkers=64, steps=3500, burn=700, seed=1):
        import emcee
        x = s.best()
        s.l.set_calibration(s.pars(x))            # energy shift around the best star, then fixed
        s.x = x = s.best([x])
        rng = np.random.default_rng(seed)
        np.random.seed(seed)
        p = []
        while len(p) < walkers:
            q = x + rng.normal(size=6) * [.05, .15, .5, .05, s.sD / 2, .05]
            if np.isfinite(s.lnp(q)):
                p.append(q)
        k = emcee.EnsembleSampler(walkers, 6, s.lnp, moves=[(emcee.moves.DEMove(), .7), (emcee.moves.DESnookerMove(), .15), (emcee.moves.StretchMove(), .15)])
        k.run_mcmc(np.array(p), steps)
        return k.get_chain(discard=burn, flat=True)


def load(folder, tables, which='main', radius=20, emin=1., emax=5.):
    get = lambda o, c: Spectrum(folder, o, c, radius, emin, emax, tables.E)
    out = []
    if which in ('main', 'all'):
        out += [get(o, c) for o in OBS for c in CAMERAS if (o, c) != ('0722090101', 'mos1')]   # that MOS1 chip is dead
    if which in ('2014', 'all'):
        out.append(get('0722190201', 'pn'))
    return out


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('what', choices=['tables', 'fit'])
    a.add_argument('--spectra', default='spectra')
    a.add_argument('--atmosphere', default='carbatm', choices=['carbatm', 'nsx'])
    a.add_argument('--distance', type=float, default=2.5)
    a.add_argument('--set', default='main', choices=['main', '2014', 'all'])
    a.add_argument('--radius', type=float, default=20, help='source circle, arcsec: 20 or 50')
    a.add_argument('--layout', default='three sheets', choices=list(LAYOUTS))
    a.add_argument('--calibration', default='full', choices=['full', 'none'])
    a.add_argument('--steps', type=int, default=3500)
    o = a.parse_args()
    if o.what == 'tables':
        build_tables()
        raise SystemExit
    t = Tables()
    like = Likelihood(load(o.spectra, t, o.set, o.radius), t, o.layout, o.calibration)
    star = Star(like, o.atmosphere, o.distance, .048 * o.distance)
    ch = star.sample(steps=o.steps, burn=o.steps // 5)
    c = like.chi2(*star.pars(star.x))
    print('bins %d, chi-square %.1f (%.1f without calibration errors), best T M R NH D dust' % (like.n, c[0], c[2]), np.round(star.x, 3))
    for n, v in zip(('temperature MK', 'mass Suns', 'radius km', 'NH 1e22', 'distance kpc', 'dust strength'), ch.T):
        print('%-15s %.2f  68%% %.2f to %.2f  95%% %.2f to %.2f' % (n, *np.percentile(v, [50, 16, 84, 2.5, 97.5])))
    print('P(M < 1.0) = %.3f  P(M < 1.17) = %.3f' % ((ch[:, 1] < 1).mean(), (ch[:, 1] < 1.17).mean()))
