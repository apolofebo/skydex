"""Single luminous lens and unrelated moving star. See README for conventions."""

from types import SimpleNamespace
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parent
PEAK = 3524.7613


def curve(table, p):
    t, n, e = table
    t0, te, u0, pn, pe = p[:5]
    tau = (t - t0) / te + pn * n + pe * e
    beta = u0 - pn * e + pe * n
    r = tau * tau + beta * beta
    return (r + 2) / np.sqrt(r * (r + 4)), tau / (r + 2), beta / (r + 2)


def coords(table):
    return table[["t", "sN", "sE"]].to_numpy().T


def ls(X, y):
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    r = y - X @ b
    return SimpleNamespace(c=r @ r, b=b, V=np.linalg.inv(X.T @ X), r=r)


def robust(X, y, steps=5):
    n = len(X)
    w = np.ones(n)
    for j in range(steps):
        param = np.linalg.lstsq(X * w[:, None], y * w, rcond=1e-8)[0]
        resid = y - X @ param
        sig = np.median(abs(resid)) * 1.4826
        w = 1 / np.sqrt(1 + (resid / (2.5 * sig)) ** 2)
    return param, resid


def harmonics(g):
    h = 2 * np.deg2rad(g.theta.values)
    t = ((g.t.values - PEAK) / 1461) ** 2
    mat = np.array([np.ones(len(t)), np.sin(h), np.cos(h)]).T
    return np.c_[mat, mat * t[:, None]]


def basis(g, y):
    X = harmonics(g)
    c, r = robust(X, y)
    wt = 1 / np.sqrt(1 + (r / (2.5 * 1.4826 * np.median(abs(r)))) ** 2)
    return (np.linalg.pinv(X * wt[:, None]) * wt)[3:]


def geom(d, h):
    t = d.t.values
    j = np.deg2rad(d[h].values)
    return t, np.array([np.sin(j), np.cos(j)]).T, d[["sE", "sN"]].values


a = pd.read_csv(ROOT / "gaia_al.csv")
r_pf = a.pf.values
gs = pd.read_csv(ROOT / "scans.csv")
B = basis(gs, gs.net.values)
Y = B @ gs.net.values
v0 = pd.read_csv(ROOT / "width_controls.csv")[["constant", "sin", "cos"]].to_numpy()
W = np.linalg.inv(np.linalg.cholesky(np.cov(v0.T)))
GA = geom(a, "psi")
GW = geom(gs, "theta")


def obs(ge, p):
    t, j, q = ge
    t0, te, u0, pn, pe = p[:5]
    P = np.hypot(pn, pe)
    u = np.array([pe, pn]) / max(P, 1e-9)
    D = -(((t - t0) / te)[:, None] * u + u0 * np.array([-u[1], u[0]]) + q * P)
    r = (D**2).sum(axis=1)
    A = (r + 2) / np.sqrt(r * (r + 4))
    return r, A, (j * D).sum(axis=1)


def width(p, fs, th, k=1.25):
    r, A, z = obs(GW, p)
    f = fs * A / (fs * A + 1 - fs)
    var = f * (1 - f) * z * z * (1 + 1 / (r + 2)) ** 2 + f * (r + 4) / (r + 2) ** 2 * z * z / r
    return k * var * (th / 58.932) ** 2


def make_phot(drop=(-1000, -900)):
    z = pd.read_csv(ROOT / "gaia_g.csv")
    m = abs(z.t - 3518.2) > 2.5 * 78.3
    f0 = z.flux[m].median()
    s = max(0.005, 1.4826 * (z.flux[m] / f0 - 1).abs().median())
    z = z[~m | ((z.flux - f0).abs() < 5 * np.hypot(s * f0, z.error))]
    z = z[~z.t.between(*drop)]
    fg = z.flux.to_numpy() / f0
    eg = np.hypot(z.error.to_numpy() / f0, s * fg)
    c = coords(z)
    q = pd.read_csv(ROOT / "ztf.csv")
    q = q[~q.t.between(*drop)]
    bands = [
        (coords(z), z.mag.to_numpy(), np.hypot(0.016, z.magerr.to_numpy()))
        for k, z in q.groupby("filtercode")
    ]

    def phot(p, fs, ground=1):
        amp = curve(c, p)[0]
        r = [(fg - p[5] * (1 + fs * (amp - 1))) / eg]
        for i, (co, m, e) in enumerate(bands):
            m0, f = p[6 + 2 * i : 8 + 2 * i]
            r.append(ground * (m - m0 + 2.5 * np.log10(1 + f * (curve(co, p)[0] - 1))) / e)
        x = np.concatenate(r)
        return x * np.sqrt(2 / (1 + np.hypot(1, x)))

    return phot


phot = make_phot()


def make_ast(alt="standard", mask=None):
    t, j, q = GA
    dt = (t - 2739.375) / 365.25
    h = np.deg2rad(a.psi.values)
    X = np.c_[j, j * dt[:, None], r_pf]
    har = np.c_[np.sin(3 * h), np.cos(3 * h), np.sin(5 * h), np.cos(5 * h)]
    if alt != "5p":
        X = np.c_[X, har]
    if alt == "drift":
        X = np.c_[X, har * dt[:, None]]
    if alt == "step":
        X = np.c_[X, (t >= 3258.0) * 1.0]
    if mask is None:
        mask = np.ones(len(t), bool)
    if alt == "clean":
        mask = mask & (a.n.values >= 7) & (a.chi.values < 2.0)
    y = a.y.values[mask]
    e = a.e.values[mask]
    X = X[mask]
    pre = abs(t[mask] - 3518.2) > 2.2 * 78.3
    prefit = ls(X[pre] / e[pre, None], y[pre] / e[pre])
    infl = max(1.0, np.sqrt(prefit.c / (pre.sum() - X.shape[1])))
    e = e * infl
    col = X[:, 4]
    Xm = np.delete(X, 4, axis=1) / e[:, None]
    Q = np.linalg.qr(Xm)[0]

    def ast(p, fs, th, ps, bias=0, add=0):
        r, A, z = obs(GA, p)
        f = fs * A / (fs * A + 1 - fs)
        centroid = (f * (1 + 1 / (r + 2)) - fs) * z * th + add
        P = np.hypot(p[3], p[4])
        z = (y - centroid[mask] - (ps + (1 - fs) * P * th + bias) * col) / e
        return z - Q @ (Q.T @ z)

    return ast


ast = make_ast()


def evaluate(p, fs, ast=ast, k=1.25, bias=0, ground=1, sw=1, return_components=False, mat=B, ref=Y, wt=W):
    th, ps = p[-2:]
    bg = phot(p, fs, ground)
    al = ast(p, fs, th, ps, bias)
    widths = mat @ width(p, fs, th, k)
    img = wt @ (ref - widths)
    if return_components:
        return bg @ bg, al @ al, img @ img, widths
    return np.r_[bg, al, sw * img]


def solver(p0, fs, lo_source=0, **kwargs):
    s = np.sign(p0[2])
    lo = np.array(
        [3440, 20, 0.004 if s > 0 else -2, -2, -2, 0.6, 15, 0.002, 13, 0.002, 14, 0.002, 0.01, lo_source]
    )
    hi = np.array([3600, 1500, 2 if s > 0 else -0.004, 2, 2, 1.4, 22, 1.3, 20, 1.3, 21, 1.3, 100, 5])
    sol = least_squares(
        evaluate,
        np.clip(p0, lo, hi),
        bounds=(lo, hi),
        args=(fs,),
        kwargs=kwargs,
        ftol=1e-8,
        max_nfev=500,
        x_scale="jac",
    )
    p = sol.x
    ph, al, im, w = evaluate(p, fs, **kwargs, return_components=True)
    P = np.hypot(*p[3:5])
    return sol, np.array([p[1], P, p[-2], p[-1], ph, al, im, 2 * sol.cost, *w * 1000])


def alternative(p, fs, ast=ast, k=1.25, bias=0, ground=1, sw=1, details=False, mat=B, ref=Y):
    t0 = p[0]
    b0, b1, mu0, mu1, pm = p[-5:]

    def projected(ge):
        t, j, q = ge
        r, A, _ = obs(ge, p)
        f = fs * A / (fs * A + 1 - fs)
        sep = j[:, 0] * (b0 + mu0 * (t - t0) / 365.25) + j[:, 1] * (b1 + mu1 * (t - t0) / 365.25)
        return sep, f

    sep, f = projected(GW)
    shape = k * f * (1 - f) * (sep / 58.932) ** 2
    w = mat @ shape
    img = W @ (ref - w)
    sep, f = projected(GA)
    d = (f - fs) * sep
    al = ast(p, fs, 0, pm, bias, d)
    bg = phot(p, fs, ground)
    if details:
        return [bg @ bg, al @ al, img @ img, *w * 1000]
    return np.r_[bg, al, img * sw]


def runalt(sol0, fs, s=1, **kwargs):
    sgn = np.sign(sol0[2])
    lo = np.array(
        [
            3440,
            20,
            0.004 if sgn > 0 else -2,
            -2,
            -2,
            0.6,
            15,
            0.002,
            13,
            0.002,
            14,
            0.002,
            -40,
            -40,
            -150,
            -150,
            0,
        ]
    )
    hi = np.array(
        [3600, 1500, 2 if sgn > 0 else -0.004, 2, 2, 1.4, 22, 1.3, 20, 1.3, 21, 1.3, 40, 40, 150, 150, 5]
    )
    p0 = np.r_[sol0[:12], -1.2 / (1 - fs), 0.8 / (1 - fs), s * 6, s * 8, 0.24]
    res = least_squares(
        alternative, p0, args=(fs,), kwargs=kwargs, bounds=(lo, hi), ftol=1e-8, max_nfev=300, x_scale="jac"
    )
    p = res.x
    return res, np.r_[2 * res.cost, alternative(p, fs, **kwargs, details=True), p[-5:]]
