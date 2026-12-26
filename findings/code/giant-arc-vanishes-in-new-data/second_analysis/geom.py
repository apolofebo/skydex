# geometry of the arc volume: own code
import csv, os
import numpy as np
from scipy.integrate import quad
from scipy.sparse.csgraph import minimum_spanning_tree
from scipy.spatial.distance import pdist, squareform
from scipy.spatial import ConvexHull

DATA = os.environ.get("ARC_DATA", "data") + "/"
WORK = os.environ.get("ARC_WORK", "work") + "/second/"
os.makedirs(WORK, exist_ok=True)
H0 = 70.0
OM = 0.27
C = 299792.458
_z = np.linspace(0, 1.2, 12001)
_e = 1 / np.sqrt(OM * (1 + _z) ** 3 + 1 - OM)
_dc = np.concatenate([[0], np.cumsum(0.5 * (_e[1:] + _e[:-1]) * np.diff(_z))]) * C / H0


def dc(z):
    return np.interp(z, _z, _dc)


def zofd(d):
    return np.interp(d, _dc, _z)


def unit(ra, dec):
    ra = np.radians(np.asarray(ra, float))
    dec = np.radians(np.asarray(dec, float))
    return np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], -1)


def xyz(ra, dec, z):
    return unit(ra, dec) * np.asarray(dc(z))[..., None]


def fib_sphere(n):
    i = np.arange(n) + 0.5
    ph = np.arccos(1 - 2 * i / n)
    th = np.pi * (1 + 5**0.5) * i
    return np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], -1)


def mst_edges(p):
    d = squareform(pdist(p))
    t = minimum_spanning_tree(d).toarray()
    return t[t > 0]


class Hull:
    def __init__(s, p, r, n=1500):
        # hull of spheres of radius r around points p. Exact support: polytope hull offset by r;
        # approximate with many points on each sphere (slightly inside) scaled to be volume-neutral
        sph = fib_sphere(n)
        q = (p[:, None, :] + r * sph[None]).reshape(-1, 3)
        h = ConvexHull(q)
        s.eq = h.equations
        s.vol = h.volume
        s.area = h.area
        s.verts = q[h.vertices]
        s.r = r

    def inside(s, x):
        x = np.atleast_2d(x)
        out = np.zeros(len(x), bool)
        lo = s.verts.min(0)
        hi = s.verts.max(0)
        c = np.where(np.all((x >= lo) & (x <= hi), axis=1))[0]
        for i in range(0, len(c), 20000):
            j = c[i : i + 20000]
            m = np.ones(len(j), bool)
            # progressive elimination
            for k in range(0, len(s.eq), 500):
                e = s.eq[k : k + 500]
                idx = np.where(m)[0]
                if len(idx) == 0:
                    break
                m[idx] = np.all(x[j[idx]] @ e[:, :3].T + e[:, 3] <= 1e-9, axis=1)
            out[j[m]] = True
        return out

    def chord(s, u):
        # u: unit vectors from origin (N,3). returns entry, exit distances along the ray (nan if miss)
        u = np.atleast_2d(u)
        lo = np.full(len(u), -np.inf)
        hi = np.full(len(u), np.inf)
        for k in range(0, len(s.eq), 500):
            e = s.eq[k : k + 500]
            a = u @ e[:, :3].T
            b = -e[:, 3]  # a*t<=b
            with np.errstate(divide="ignore", invalid="ignore"):
                t = b / a
            up = np.where(a > 0, t, np.inf).min(1)
            dn = np.where(a < 0, t, -np.inf).max(1)
            hi = np.minimum(hi, up)
            lo = np.maximum(lo, dn)
        miss = ~(hi > lo)
        lo[miss] = np.nan
        hi[miss] = np.nan
        return lo, hi


def load_arc(n=1500):
    T = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tables", "members.csv"))))
    ra, dec, z = (np.array([float(r[k]) for r in T]) for k in ("ra", "dec", "z"))
    main = np.array([r["part"] == "main" for r in T])
    p = xyz(ra, dec, z)
    hs = []
    for m in (main, ~main):
        e = mst_edges(p[m])
        r = 0.5 * e.mean()
        hs.append(Hull(p[m], r, n))
    return hs, (ra, dec, z, main, p)


def inside_arc(hs, x):
    return hs[0].inside(x) | hs[1].inside(x)


if __name__ == "__main__":
    hs, (ra, dec, z, main, p) = load_arc()
    for h, m in zip(hs, (main, ~main)):
        e = mst_edges(p[m])
        print("n", m.sum(), "edges", len(e), "mean", e.mean(), "r", h.r, "vol", h.vol, "facets", len(h.eq), "inside members", h.inside(p[m]).sum())
        d = np.linalg.norm(h.verts, axis=1)
        print(" z range of hull", zofd(d.min()), zofd(d.max()))
        v = h.verts / d[:, None]
        print(
            " ra",
            np.degrees(np.arctan2(v[:, 1], v[:, 0])).min() % 360,
            np.degrees(np.arctan2(v[:, 1], v[:, 0])).max() % 360,
            "dec",
            np.degrees(np.arcsin(v[:, 2])).min(),
            np.degrees(np.arcsin(v[:, 2])).max(),
        )
    # union volume by MC
    rng = np.random.default_rng(1)
    allv = np.vstack([h.verts for h in hs])
    lo = allv.min(0)
    hi = allv.max(0)
    x = lo + (hi - lo) * rng.random((400000, 3))
    a = hs[0].inside(x)
    b = hs[1].inside(x)
    V = np.prod(hi - lo)
    print("MC vols", a.mean() * V, b.mean() * V, "union", (a | b).mean() * V, "overlap", (a & b).mean() * V)
