"""How fast must a single contaminant move to mimic lensing in the centroids?"""
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import pandas as pd
from scipy.optimize import least_squares, brentq

HERE = Path(__file__).resolve().parent
EVENTS = dict(Arawnisia=(3518.2, 78.3, .64), Izanamisia=(2419.2, 107.6, .659))


def curve(table, p):
    t, n, e = table
    t0, te, u0, pn, pe = p[:5]
    tau = (t-t0)/te+pn*n+pe*e
    beta = u0-pn*e+pe*n
    r = tau*tau+beta*beta
    return (r+2)/np.sqrt(r*(r+4)), tau/(r+2), beta/(r+2)


def coords(table):
    return table[['t', 'sN', 'sE']].to_numpy().T


def light(name='Arawnisia', fs=.89, ground=False, fixed=None, cutoff=0):
    t, te, u = EVENTS[name]
    z = pd.read_csv(HERE/f'{name}_G.csv')
    z = z[z.t >= cutoff]
    m = abs(z.t-t) > 2.5*te
    f0 = z.flux[m].median()
    s = max(.005, 1.4826*(z.flux[m]/f0-1).abs().median())
    keep = ~m | ((z.flux-f0).abs() < 5*np.hypot(s*f0, z.error))
    z = z[keep]
    fg = z.flux.to_numpy()/f0
    eg = np.hypot(z.error.to_numpy()/f0, s*fg)
    c = coords(z)
    p0 = [t, te, u, 0, 0, 1.]
    lo = [t-80, 20, .02, -1, -1, .6]
    hi = [t+80, 450, 2, 1, 1, 1.4]
    bands = []
    if ground:
        q = pd.read_csv(HERE/'ZTF.csv')
        for code, b in q.groupby('filtercode'):
            m0 = b.mag.median()
            p0.extend([m0, .88])
            lo.extend([m0-.5, .01])
            hi.extend([m0+.5, 1.3])
            bands.append((code, coords(b), b.mag.to_numpy(),
                          np.hypot(.016, b.magerr.to_numpy())))

    def residual(p):
        amp = curve(c, p)[0]
        r = [(fg-p[5]*(1+fs*(amp-1)))/eg]
        for i, (_, x, m, e) in enumerate(bands):
            m0, f = p[6+2*i:8+2*i]
            r.append((m-m0+2.5*np.log10(1+f*(curve(x, p)[0]-1)))/e)
        return np.concatenate(r)

    sol = []
    for sign in [1, -1]:
        for arr in [p0, lo, hi]:
            arr[2] = abs(arr[2])*sign
        if sign == -1:
            hi[2], lo[2] = lo[2], hi[2]
        sol.append(least_squares(residual, p0, bounds=(lo, hi),
                                 loss='soft_l1' if ground else 'linear'))
    return min(sol, key=lambda s:s.cost) if fixed is None else sol[fixed]


def ls(X, y):
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    r = y-X@b
    return SimpleNamespace(c=r@r, b=b, V=np.linalg.inv(X.T@X), r=r)


def design(name, fs, p, alt='standard', cutoff=0):
    data = pd.read_csv(HERE/f'{name}_AL.csv')
    data = data[data.t >= cutoff]
    if alt == 'clean':
        data = data[(data.chi < 2) & (data.n >= 7)]
    t, a, pf, y, err = data[['t', 'psi', 'pf', 'y', 'e']].to_numpy().T
    a = np.deg2rad(a)
    dt = (t-p[0])/365.25
    j = np.c_[np.sin(a), np.cos(a)]
    x5 = np.c_[j, j*((t-2739.375)/365.25)[:, None], pf]
    h = np.c_[np.sin(3*a), np.cos(3*a), np.sin(5*a), np.cos(5*a)]
    X = np.c_[x5, h]
    t0, te, _ = EVENTS[name]
    o = abs(t-t0) > 2.2*te
    co = ls(X[o]/err[o, None], y[o]/err[o]).c
    infl = max(1., np.sqrt(co/(o.sum()-X.shape[1])))
    e = err*infl
    if alt == '5p':
        X = x5
    if alt == 'drift':
        X = np.c_[X, h*dt[:, None]]
    amp, tau, beta = curve(coords(data), p)
    total = 1+fs*(amp-1)
    fraction = (1-1/total)[:, None]
    static = np.c_[X, fraction*j]
    moving = np.c_[static, fraction*dt[:, None]*j]
    if alt == 'parallax':
        moving = np.c_[moving, fraction*pf[:, None]]
    images = [(tau[:, None]*j+k*beta[:, None]*j[:, ::-1]*[-1, 1])
              *(fs*amp/total)[:, None]/e[:, None] for k in (+1,-1)]
    return SimpleNamespace(t=t, y=y/e, e=e, U=static/e[:, None], W=moving/e[:, None],
                           L=images, infl=infl, fs=fs, p=p, alt=alt, name=name)


def compare(x, y, lsigs):
    z = ls(x, y)
    f = min([ls(np.c_[x, l], y) for l in lsigs], key=lambda r:r.c)
    return SimpleNamespace(null=z, full=f, delta=z.c-f.c)


def measurement(d):
    s = compare(d.U, d.y, d.L)
    w = compare(d.W, d.y, d.L)
    i = d.U.shape[1]-2
    v = w.null.b[i:i+4]
    C = w.null.V[i:i+4, i:i+4]
    mu = v[2:]/(1-d.fs)
    return SimpleNamespace(d=d, s=s, w=w, v=v, C=C, mu=mu, speed=np.linalg.norm(mu))


def ellipse(r, n=2048, prob=.95):
    # Two linear velocity coefficients, other columns profiled out.
    a = np.arange(n)*2*np.pi/n
    v = np.c_[np.sin(a), np.cos(a)]*np.sqrt(-2*np.log(1-prob))
    return r.mu+v@np.linalg.cholesky(r.C[2:, 2:]).T/(1-r.d.fs)


def profile(x, y, lim, i):
    # Convex least squares on a disk with a scalar Lagrange multiplier.
    T = x.T@x
    a = x.T@y
    penalty = np.zeros_like(T)
    penalty[i:i+2, i:i+2] = np.eye(2)
    def solution(lam):
        return np.linalg.solve(T+lam*penalty, a)
    def violation(lam):
        return np.linalg.norm(solution(lam)[i:i+2])-lim
    if lim == 0:
        return ls(np.delete(x, [i, i+1], axis=1), y).c
    b = solution(brentq(violation, 0., 1e10) if violation(0)>0 else 0.)
    return np.sum((y-x@b)**2)


def gain(r, limit):
    d = r.d
    def test(x):
        return profile(x, d.y, limit*(1-d.fs), d.U.shape[1])
    return test(d.W)-min(test(np.c_[d.W, l]) for l in d.L)


def evaluate(name='Arawnisia', fs=.89, ground=False, alt='standard', fixed=None, cutoff=0):
    p = light(name, fs, ground, fixed, cutoff).x
    return measurement(design(name, fs, p, alt, cutoff))
