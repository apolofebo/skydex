# The volumes, rebuilt from the definitions, and their lensing templates: T(n) = int_V W(chi) dchi, for unit density contrast
import os, pathlib
import numpy as np, csv
from scipy.integrate import cumulative_trapezoid
from scipy.spatial import ConvexHull
from scipy.sparse.csgraph import minimum_spanning_tree

TAB = str(pathlib.Path(__file__).resolve().parents[2] / "tables") + "/"
C = 299792.458


class Cos:
    def __init__(s, H0=70.0, Om=0.27):
        s.H0, s.Om = H0, Om
        h = H0 / 100
        Or = 4.184e-5 / h**2  # radiation only matters for the distance to the CMB
        z = np.r_[np.linspace(0, 6, 60001)]
        s.z = z
        E = np.sqrt(Om * (1 + z) ** 3 + 1 - Om)  # same background as the definition of the volumes
        s.chi = cumulative_trapezoid(C / H0 / E, z, initial=0)
        a = np.linspace(0, np.log(1091.0), 200001)
        zz = np.exp(a) - 1
        Er = np.sqrt(Om * (1 + zz) ** 3 + Or * (1 + zz) ** 4 + 1 - Om - Or)
        s.chis = np.trapezoid(C / H0 / Er * (1 + zz), a)
        s.rho = 2.77536627e11 * h**2 * Om  # Msun per comoving Mpc^3
        s.W = 1.5 * Om * (H0 / C) ** 2 * (1 + z) * s.chi * (1 - s.chi / s.chis)  # d kappa / (delta d chi), per Mpc
        s.IW = cumulative_trapezoid(s.W, s.chi, initial=0)

    def d(s, z):
        return np.interp(z, s.z, s.chi)

    def zz(s, d):
        return np.interp(d, s.chi, s.z)

    def I(s, d):
        return np.interp(d, s.chi, s.IW)


def uv(ra, de):
    r, d = np.radians(ra), np.radians(de)
    return np.stack([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)], -1)


A = Cos()


def tab(n):
    with open(TAB + n) as f:
        return list(csv.DictReader(f))


def pos(T, cos=A):
    ra, de, z = (np.array([float(r[k]) for r in T]) for k in ("ra", "dec", "z"))
    return uv(ra, de) * cos.d(z)[:, None]


def fib(n=600):
    i = np.arange(n) + 0.5
    t = np.arccos(1 - 2 * i / n)
    p = np.pi * (1 + 5**0.5) * i
    return np.stack([np.cos(p) * np.sin(t), np.sin(p) * np.sin(t), np.cos(t)], 1)


class Hull:
    def __init__(s, X):
        D = np.sqrt(((X[:, None] - X[None]) ** 2).sum(2))
        t = minimum_spanning_tree(D)
        s.link = t.data.mean()
        s.r = s.link / 2
        s.p = (X[:, None] + s.r * fib()[None]).reshape(-1, 3)
        h = ConvexHull(s.p)
        s.vol = h.volume
        s.eq = h.equations
        s.X = X
        s.eq = np.unique(np.round(s.eq, 8), axis=0)

    def chord(s, U):  # entry and exit distance along unit vectors U
        nu = U @ s.eq[:, :3].T
        b = s.eq[:, 3]
        with np.errstate(all="ignore"):
            t = -b / nu
        a = np.where(nu < 0, t, -np.inf).max(1)
        e = np.where(nu > 0, t, np.inf).min(1)
        return a, np.where(e > a, e, a)

    def ins(s, Q):
        ok = np.ones(len(Q), bool)
        for i in range(0, len(s.eq), 100):
            k = np.flatnonzero(ok)
            ok[k] = (Q[k] @ s.eq[i : i + 100, :3].T + s.eq[i : i + 100, 3] <= 1e-9).all(1)
        return ok


class Hulls:
    def __init__(s, parts):
        s.H = [Hull(p) for p in parts]
        P = np.concatenate([h.p for h in s.H])
        u = P / np.linalg.norm(P, axis=1)[:, None]
        X = np.concatenate([h.X for h in s.H])
        x = X / np.linalg.norm(X, axis=1)[:, None]
        c = x.mean(0)
        s.c = c / np.linalg.norm(c)
        s.rad = np.arccos((u @ s.c).min())
        s.P = P

    def los(s, U, cos=A):  # int W dchi through the union, chunked
        out = np.zeros(len(U))
        L = np.zeros(len(U))
        k = np.flatnonzero(U @ s.c > np.cos(s.rad + 0.01))
        for q in np.array_split(k, max(1, len(k) // 4000)):
            iv = [h.chord(U[q]) for h in s.H]
            f = lambda a, b: np.where(b > a, cos.I(np.maximum(b, 0)) - cos.I(np.maximum(a, 0)), 0)
            g = lambda a, b: np.where(b > a, b - a, 0)
            t = sum(f(a, b) for a, b in iv)
            l = sum(g(a, b) for a, b in iv)
            if len(iv) == 2:
                a = np.maximum(iv[0][0], iv[1][0])
                b = np.minimum(iv[0][1], iv[1][1])
                has = (iv[0][1] > iv[0][0]) & (iv[1][1] > iv[1][0])
                t -= np.where(has, f(a, b), 0)
                l -= np.where(has, g(a, b), 0)
            out[q] = t
            L[q] = l
        return out, L

    def ins(s, Q):
        return np.any([h.ins(Q) for h in s.H], 0)


class Band:  # elliptical band in a plane, through a redshift slice
    def __init__(s, M, off, x, y, a, b, ang, width, z0, z1, w):
        s.M, s.off, s.x, s.y, s.a, s.b, s.t, s.h = np.array(M), np.array(off, float), x, y, a, b, ang, width / 2
        s.d0, s.d1 = A.d(z0), A.d(z1)
        s.w = np.array(w) / np.linalg.norm(w)
        C0 = s.w
        s.c = C0
        s.rad = np.arcsin(min(1, (np.hypot(x, y) + np.hypot(*s.off) + a + 2 * s.h) / s.d0))

    def ins(s, Q):
        p = Q @ s.M.T + s.off - (s.x, s.y)
        c, n = np.cos(s.t), np.sin(s.t)
        u = p[:, 0] * c + p[:, 1] * n
        v = -p[:, 0] * n + p[:, 1] * c
        d = np.linalg.norm(Q, axis=1)
        o = (u / (s.a + s.h)) ** 2 + (v / (s.b + s.h)) ** 2 < 1
        i = (u / (s.a - s.h)) ** 2 + (v / (s.b - s.h)) ** 2 > 1
        return o & i & (d > s.d0) & (d < s.d1) & (Q @ s.w > 0)

    def los(s, U, cos=A, step=3.0):
        n = int((s.d1 - s.d0) / step)
        e = np.linspace(s.d0, s.d1, n + 1)
        m = 0.5 * (e[1:] + e[:-1])
        w = np.diff(cos.I(e))
        dl = np.diff(e)
        out = np.zeros(len(U))
        L = np.zeros(len(U))
        k = np.flatnonzero(U @ s.c > np.cos(s.rad))
        for q in np.array_split(k, max(1, len(k) // 4000)):
            I = s.ins((U[q][:, None] * m[None, :, None]).reshape(-1, 3)).reshape(len(q), -1)
            out[q] = I @ w
            L[q] = I @ dl
        return out, L


def volumes():
    V = {}
    T = tab("members.csv")
    m = [r for r in T if r["part"] == "main"]
    a = [r for r in T if r["part"] != "main"]
    V["Giant Arc"] = Hulls([pos(m), pos(a)])
    G = tab("lqg_members.csv")
    g = lambda n: pos([r for r in G if r["group"] == n])
    V["Huge-LQG"] = Hulls([g("Huge-LQG, main part"), g("Huge-LQG, branch")])
    V["U1.28"] = Hulls([g("U1.28")])
    V["U1.11"] = Hulls([g("U1.11")])
    X = pos(tab("big_ring_members.csv"))
    c = X.mean(0)
    w = c / np.linalg.norm(c)
    u = X[0] - c
    u -= w * (u @ w)
    u /= np.linalg.norm(u)
    v = np.cross(w, u)
    V["Big Ring"] = Band([u, v], -np.array([c @ u, c @ v]), -20.4, 18.9, 184.0, 162.4, np.radians(51.6), 59.0, 0.742, 0.862, w)
    M = [[0.619691, -0.782203, 0.064355], [0.538425, 0.483352, 0.690268]]
    V["Giant Ring"] = Band(M, (0, 0), 5.12, 52.15, 587.6, 442.0, 0.2782, 40.0, 0.7178, 0.8663, np.cross(*M))
    return V


CLAIM = {"Giant Arc": 1.30, "Huge-LQG": 1.12, "U1.28": 0.83, "U1.11": 0.55, "Big Ring": 0.75, "Giant Ring": 0.40}
if __name__ == "__main__":
    print("chi* %.0f Mpc, rho_m %.4e" % (A.chis, A.rho), "slice", A.d(0.742), A.d(0.862))
    X = pos(tab("big_ring_members.csv"))
    T = tab("big_ring_members.csv")
    c = X.mean(0)
    w = c / np.linalg.norm(c)
    u = X[0] - c
    u -= w * (u @ w)
    u /= np.linalg.norm(u)
    v = np.cross(w, u)
    print(
        "big ring u,v check", [(round(float(x @ u), 1), r["u_mpc"], round(float(x @ v), 1), r["v_mpc"]) for x, r in zip(X - c * 0, T)][:4]
    )
    from numpy import degrees as D

    for n, s in volumes().items():
        c = s.c
        ra, de = D(np.arctan2(c[1], c[0])) % 360, D(np.arcsin(c[2]))
        # volume by Monte Carlo inside the cap
        r = np.random.default_rng(3)
        N = 2000000
        mu = 1 - r.random(N) * (1 - np.cos(s.rad))
        ph = r.random(N) * 2 * np.pi
        se = np.sqrt(1 - mu**2)
        if isinstance(s, Hulls):
            d0, d1 = np.linalg.norm(s.P, axis=1).min(), np.linalg.norm(s.P, axis=1).max()
        else:
            d0, d1 = s.d0, s.d1
        dd = (d0**3 + r.random(N) * (d1**3 - d0**3)) ** (1 / 3)
        e = np.cross([0, 0, 1.0], c)
        e /= np.linalg.norm(e)
        B = np.stack([e, np.cross(c, e), c])
        Q = (np.stack([se * np.cos(ph), se * np.sin(ph), mu], 1) @ B) * dd[:, None]
        f = s.ins(Q).mean()
        cap = 2 * np.pi * (1 - np.cos(s.rad)) * (d1**3 - d0**3) / 3
        vol = f * cap
        ex = [(round(h.link, 1), "%.3e" % h.vol, len(h.X)) for h in s.H] if isinstance(s, Hulls) else ""
        print(
            f"{n:12s} centre RA {ra:.2f} Dec {de:.2f} radius {D(s.rad):.1f} deg  z {A.zz(d0):.3f}-{A.zz(d1):.3f}  V {vol:.4e} Mpc3 (+-{vol*np.sqrt((1-f)/f/N):.1e})  mass excess at claim {CLAIM[n]*vol*A.rho:.3e}",
            ex,
            flush=True,
        )
