"""Shared tools: distances, the authors' volumes, sightline counts and galaxy counts.

ARC_DATA = folder with the public catalogues (see download.sh), ARC_WORK = folder for intermediate files.
"""

import csv, os, pathlib
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.spatial import cKDTree, ConvexHull
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components, minimum_spanning_tree

HERE = pathlib.Path(__file__).resolve().parent
TABLES = HERE / "tables"
DATA = pathlib.Path(os.environ.get("ARC_DATA", "data"))
WORK = pathlib.Path(os.environ.get("ARC_WORK", "work"))
ZLO, ZHI = 0.742, 0.862  # redshift slice of the Giant Arc
ARC_BOX = (195, 232, 31, 47)  # RA and Dec range around the arc, left out of every calibration
COLS = ["RA", "DEC", "Z", "WEIGHT", "PHOTSYS"]


# ---------------------------------------------------------------- small helpers
class Cosmo:
    def __init__(s, H0, Om):
        s.z = np.linspace(0, 6, 60001)
        E = np.sqrt(Om * (1 + s.z) ** 3 + 1 - Om)
        s.d = cumulative_trapezoid(299792.458 / H0 / E, s.z, initial=0)

    def dc(s, z):  # comoving distance in Mpc
        return np.interp(z, s.z, s.d)

    def zof(s, d):
        return np.interp(d, s.d, s.z)

    def xyz(s, ra, dec, z):
        return vec(np.asarray(ra, float), np.asarray(dec, float)) * s.dc(np.asarray(z, float))[:, None]


def vec(ra, dec):  # unit vectors
    r, d = np.radians(ra), np.radians(dec)
    return np.stack([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)], 1)


def radec(v):
    v = np.atleast_2d(v)
    return np.degrees(np.arctan2(v[:, 1], v[:, 0])) % 360, np.degrees(np.arcsin(v[:, 2] / np.linalg.norm(v, axis=1)))


PAPER = Cosmo(70.0, 0.27)  # cosmology of Lopez, Clowes & Williger 2022
PLANCK = Cosmo(67.36, 0.3153)


def read_table(name):
    with open(TABLES / name) as f:
        return list(csv.DictReader(f))


def write_table(name, rows):
    TABLES.mkdir(exist_ok=True)
    with open(TABLES / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("wrote", name, len(rows), "rows")


def read_cat(name, lo, hi, cols=COLS):
    """One DESI clustering or random catalogue, cut to a redshift range, read in pieces and kept in ARC_WORK."""
    import fitsio

    keep = WORK / f"{name.removesuffix('.fits').replace('/', '_')}_{lo:.3f}_{hi:.3f}.npy"
    if keep.exists():
        return np.load(keep)
    h = fitsio.FITS(str(DATA / name))[1]
    n, out = h.get_nrows(), []
    for a in range(0, n, 2500000):
        d = h.read(columns=cols, rows=np.arange(a, min(n, a + 2500000)))
        out.append(d[(d["Z"] > lo) & (d["Z"] < hi)])
    out = np.concatenate(out)
    WORK.mkdir(exist_ok=True)
    np.save(keep, out)
    return out


# ---------------------------------------------------------------- the authors' volumes
def mst(X):  # minimum spanning tree: pairs and lengths
    D = np.linalg.norm(X[:, None] - X[None], axis=2)
    m = minimum_spanning_tree(csr_matrix(D)).tocoo()
    return np.stack([m.row, m.col], 1), m.data


def fof(X, L):  # single linkage at length L
    p = cKDTree(X).query_pairs(L, output_type="ndarray")
    n = len(X)
    return connected_components(csr_matrix((np.ones(len(p)), (p[:, 0], p[:, 1])), shape=(n, n)), directed=False)[1]


def sphere(n=400):
    i = np.arange(n) + 0.5
    ph, th = np.arccos(1 - 2 * i / n), np.pi * (1 + 5**0.5) * i
    return np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1)


class Hull:
    """Convex hull of spheres around the members, radius = half the mean tree link (the paper's CHMS volume)."""

    def __init__(s, X):
        s.X = X
        s.pairs, s.e = mst(X)
        s.r = s.e.mean() / 2
        s.pts = (X[:, None] + s.r * sphere()[None]).reshape(-1, 3)
        h = ConvexHull(s.pts)
        s.vol = h.volume
        s.eq = np.unique(np.round(h.equations, 9), axis=0)

    def inside(s, Q):
        out = np.ones(len(Q), bool)
        for i in range(0, len(s.eq), 64):
            k = np.flatnonzero(out)
            if not len(k):
                break
            out[k] = (Q[k] @ s.eq[i : i + 64, :3].T + s.eq[i : i + 64, 3] <= 0).all(1)
        return out


class Tube:
    """Everything within r of the tree links."""

    def __init__(s, X, r=None, step=4.0):
        s.X = X
        s.pairs, s.e = mst(X)
        s.r = r or s.e.mean() / 2
        P = [X]
        for (a, b), L in zip(s.pairs, s.e):
            t = np.linspace(0, 1, max(2, int(np.ceil(L / step)) + 1))[:, None]
            P.append(X[a] * (1 - t) + X[b] * t)
        s.path = np.concatenate(P)
        s.T = cKDTree(s.path)

    def inside(s, Q):
        return s.T.query(Q, distance_upper_bound=s.r)[0] <= s.r


def interval(eq, U):  # rays from the observer through a convex body: entry and exit distance
    nu = U @ eq[:, :3].T
    d = -eq[:, 3][None]
    with np.errstate(divide="ignore", invalid="ignore"):
        t = d / nu
    return np.where(nu < 0, t, -np.inf).max(1), np.where(nu > 0, t, np.inf).min(1)


class Shape:
    """One or more volumes that move over the sky together."""

    def __init__(s, parts, kind="hull", r=None):
        s.kind = kind
        s.V = [Hull(X) if kind == "hull" else Tube(X, r) for X in parts]
        A = np.concatenate(parts)
        c = (A / np.linalg.norm(A, axis=1)[:, None]).mean(0)
        s.c = c / np.linalg.norm(c)
        s.pts = np.concatenate([v.pts if kind == "hull" else v.path for v in s.V])
        u = s.pts / np.linalg.norm(s.pts, axis=1)[:, None]
        pad = 0.002 if kind == "hull" else 1.1 * s.V[0].r / 2500
        s.rad = np.arccos(np.clip(u @ s.c, -1, 1)).max() + pad
        s.dmin, s.dmax = np.linalg.norm(s.pts, axis=1).min() - 60, np.linalg.norm(s.pts, axis=1).max() + 60

    def inside(s, Q):
        out = np.zeros(len(Q), bool)
        for v in s.V:
            out |= v.inside(Q)
        return out

    def expect(s, U, lam, sv, zg, H):
        """Expected clouds per sightline: its yield times the share of the slice that lies inside the volume."""
        if s.kind == "hull":
            D, e = PAPER.dc(zg), np.zeros(len(U))
            iv = [interval(v.eq, U) for v in s.V]
            F = lambda t, k: np.interp(t, D, H[k])
            for k in range(len(H)):
                m = sv == k
                tot = np.zeros(m.sum())
                L = [(lo[m], hi[m]) for lo, hi in iv]
                for lo, hi in L:
                    tot += np.where(hi > lo, F(np.maximum(hi, D[0]), k) - F(np.maximum(lo, D[0]), k), 0)
                for i in range(len(L)):  # do not count overlaps twice
                    for j in range(i):
                        lo, hi = np.maximum(L[i][0], L[j][0]), np.minimum(L[i][1], L[j][1])
                        ok = (hi > lo) & (L[i][1] > L[i][0]) & (L[j][1] > L[j][0])
                        tot -= np.where(ok, F(hi, k) - F(lo, k), 0)
                e[m] = tot
            return e * lam
        z = 0.5 * (zg[1:] + zg[:-1])[1::3]
        e = np.zeros(len(U))
        I = s.inside((U[:, None] * PAPER.dc(z)[None, :, None]).reshape(-1, 3)).reshape(len(U), -1)
        edges = np.r_[zg[0], 0.5 * (z[1:] + z[:-1]), zg[-1]]
        for k in range(len(H)):
            m = sv == k
            e[m] = (I[m] * np.diff(np.interp(edges, zg, H[k]))).sum(1)
        return e * lam

    def count(s, G, R=None):
        """Clouds found and expected inside the volume, turned by R to another place on the sky."""
        c = s.c if R is None else R @ s.c
        rad = 2 * np.sin(s.rad / 2)
        i, j = np.array(G["T"].query_ball_point(c, rad), int), np.array(G["aT"].query_ball_point(c, rad), int)
        U, Q = G["v"][i], G["ax"][j]
        if R is not None:
            U, Q = U @ R, Q @ R
        return int(s.inside(Q).sum()), float(s.expect(U, G["lam"][i], G["sv"][i], G["zg"], G["H"]).sum())


class Fast:
    """Same as Shape.count, with the expected number read off a fine grid. Good for thousands of placements."""

    def __init__(s, A, G):
        s.A, s.G = A, G
        e = np.cross([0, 0, 1.0], A.c)
        e /= np.linalg.norm(e)
        s.B = np.stack([e, np.cross(A.c, e), A.c], 1)
        step = 0.05 if A.kind == "hull" else 0.1
        L = np.tan(A.rad) * 1.02
        n = int(np.ceil(2 * L / np.radians(step)))
        s.g = np.linspace(-L, L, n)
        x, y = np.meshgrid(s.g, s.g, indexing="ij")
        U = np.stack([x.ravel(), y.ravel(), np.ones(x.size)], 1)
        U = U / np.linalg.norm(U, axis=1)[:, None] @ s.B.T
        s.W = [A.expect(U, np.ones(len(U)), np.full(len(U), k), G["zg"], G["H"]).reshape(n, n) for k in range(len(G["H"]))]
        s.rad = 2 * np.sin(A.rad / 2)

    def expect(s, U, lam, sv):
        q = U @ s.B
        h, n = s.g[1] - s.g[0], len(s.g) - 1
        fx, fy = (q[:, 0] / q[:, 2] - s.g[0]) / h, (q[:, 1] / q[:, 2] - s.g[0]) / h
        i, j = np.floor(fx).astype(int), np.floor(fy).astype(int)
        ok = (i >= 0) & (j >= 0) & (i < n) & (j < n) & (q[:, 2] > 0)
        i, j = np.where(ok, i, 0), np.where(ok, j, 0)
        a, b, e = fx - i, fy - j, np.zeros(len(U))
        for k, W in enumerate(s.W):
            m = (sv == k) & ok
            p, r, x, y = i[m], j[m], a[m], b[m]
            e[m] = W[p, r] * (1 - x) * (1 - y) + W[p + 1, r] * x * (1 - y) + W[p, r + 1] * (1 - x) * y + W[p + 1, r + 1] * x * y
        return e * lam

    def count(s, R=None):
        G, c = s.G, s.A.c if R is None else R @ s.A.c
        i, j = np.array(G["T"].query_ball_point(c, s.rad), int), np.array(G["aT"].query_ball_point(c, s.rad), int)
        if not len(i):
            return 0, 0.0
        U, Q = G["v"][i], G["ax"][j]
        if R is not None:
            U, Q = U @ R, Q @ R
        return (int(s.A.inside(Q).sum()) if len(j) else 0), float(s.expect(U, G["lam"][i], G["sv"][i]).sum())


def random_rot(c, target, rng):
    """Rotation that takes direction c to target with a random position angle."""
    a = rng.uniform(0, 2 * np.pi)

    def frame(z):
        e = np.cross([0, 0, 1.0], z)
        e /= np.linalg.norm(e)
        return np.stack([e, np.cross(z, e), z], 1)

    return frame(target) @ np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]) @ frame(c).T


def random_gas_places(A, G, n, rng, tries, floor=0.7):
    """The volume dropped on n random places with at least 70% of the expected clouds it has at home."""
    f = Fast(A, G)
    e0, out, t = f.count()[1], [], 0
    while len(out) < n and t < tries:
        t += 1
        u = G["v"][rng.integers(len(G["v"]))] + rng.normal(0, 0.02, 3)
        u /= np.linalg.norm(u)
        k, e = f.count(random_rot(A.c, u, rng))
        if e >= floor * e0:
            out.append((k, e, np.degrees(np.arccos(np.clip(u @ A.c, -1, 1))), *radec(u)))
    return np.array([[float(np.ravel(x)[0]) for x in o] for o in out])


# ---------------------------------------------------------------- the arc
def arc_members():
    T = read_table("members.csv")
    ra, de, z = (np.array([float(r[k]) for r in T]) for k in ("ra", "dec", "z"))
    main = np.array([r["part"] == "main" for r in T])
    return ra, de, z, main


def arc_parts(cosmo=PAPER):
    ra, de, z, main = arc_members()
    X = cosmo.xyz(ra, de, z)
    return [X[main], X[~main]]


# ---------------------------------------------------------------- gas clouds in quasar sightlines
def _classes(Q, p, cal, n):  # sightlines in n quality classes with equal numbers of clouds; yield measured where cal is true
    ed = np.r_[-np.inf, np.quantile(np.sort(Q[p]), np.linspace(0, 1, n + 1)[1:-1]), np.inf]
    c = np.digitize(Q, ed) - 1
    rate = np.bincount(c[p][cal[p]], minlength=n) / np.maximum(np.bincount(c[cal], minlength=n), 1)
    return rate[c]


def _shape(z, lo, hi):  # cumulative redshift distribution of the clouds, smoothed over 0.02
    g = np.linspace(lo, hi, 241)
    h = np.histogram(z, bins=g)[0].astype(float)
    hs = np.convolve(np.pad(h, 20, mode="reflect"), np.ones(41) / 41, "valid")
    return g, np.r_[0, np.cumsum(hs)] / hs.sum()


def _in_box(ra, de, b):
    return (ra > b[0]) & (ra < b[1]) & (de > b[2]) & (de < b[3])


def _package(v, lam, sv, p, z, g, H, tags):
    G = dict(v=v, lam=lam, sv=sv, ap=p, az=z, zg=g, H=H, tags=tags)
    G["T"], G["aT"] = cKDTree(v), cKDTree(v[p])
    G["ax"] = v[p] * PAPER.dc(z)[:, None]
    return G


def reaches(zq, z):
    """The SDSS lists were searched only down to the quasar's own C IV line, at 1560 Angstrom in its rest frame. Beyond a certain quasar
    redshift a spectrum can therefore not show a magnesium line (2796 Angstrom) at redshift z. DESI's list has no such limit."""
    return zq < 1.79 * (1 + z) - 1


def repeat_field(v):
    """The SDSS reverberation-mapping field: some 60 visits to the same quasars, and many times the usual number of clouds in the
    catalogues. It is left out everywhere."""
    return v @ vec(np.array([213.704]), np.array([53.083]))[0] > np.cos(np.radians(1.7))


def new_sightlines(zlo=ZLO, zhi=ZHI, ewmin=0.0, box=ARC_BOX, surveys="DS", independent=True, near=None, nclass=20, verbose=True):
    """DESI and SDSS DR16 quasars behind the slice, one spectrum each, with the clouds found in them.

    independent: leave out every quasar that Zhu & Menard searched ("DR16Q": every quasar in SDSS DR16). near: directions of the group members; sightlines
    within 60 arcsec of one are left out. The yield per sightline is measured by spectrum quality outside the box.
    """
    import pandas as pd

    P, S, M, A = (pd.read_pickle(WORK / f"{n}.pkl") for n in ("desi_quasars", "sdss_quasars", "desi_clouds", "sdss_clouds"))

    def clouds(t, zc, ec):  # one entry per quasar within dz = 0.003
        k = (t.parent >= 0) & (t[zc] >= zlo) & (t[zc] <= zhi) & (t[ec] >= ewmin)
        t = pd.DataFrame(dict(p=t.parent[k].values, z=t[zc][k].values)).sort_values(["p", "z"])
        return t[np.r_[True, (np.diff(t.p.values) != 0) | (np.diff(t.z.values) > 0.003)]]

    aD, aS = clouds(M, "Z_MGII", "EW_2796"), clouds(A, "Z_ABS", "REST_EW_MGII_2796")
    qD = np.nan_to_num((0.5 * (P.FLUX_G + P.FLUX_R) * np.sqrt(P.TSNR2_LYA)).values, nan=0.0)
    qS = S.SN_MEDIAN_ALL.values
    uD, uS = ((z > zhi + 0.02) & (z < 3.0) for z in (P.ZMED.values, S.Z.values))
    uS &= reaches(S.Z.values, zlo)

    def smooth_yield(q, u, p, n=60):  # only used to choose which spectrum serves a quasar that has two
        ed = np.unique(np.quantile(q[u], np.linspace(0, 1, n + 1)))
        ed[0], ed[-1] = -np.inf, np.inf
        b, m = np.digitize(q, ed) - 1, len(ed) - 1
        return np.maximum.accumulate(np.bincount(b[p][u[p]], minlength=m) / np.bincount(b[u], minlength=m))[b]

    yD, yS = smooth_yield(qD, uD, aD.p.values), smooth_yield(qS, uS, aS.p.values)
    useD, useS = uD & ("D" in surveys), uS & ("S" in surveys)
    if surveys == "DS":
        i = np.flatnonzero((S.DESI.values >= 0) & uS)
        j = S.DESI.values[i]
        better, k = yS[i] > yD[j], useD[j]
        useS[i[k & ~better]] = False
        useD[j[better]] = False
    if independent:
        useD &= ~P.ZM.values
        useS &= ~S.ZM.values
    if independent == "DR16Q":
        useD[S.DESI.values[S.DESI.values >= 0]] = False
        useS[:] = False
    vD, vS = vec(P.TARGET_RA.values, P.TARGET_DEC.values), vec(S.RA.values, S.DEC.values)
    if near is not None:
        T, r = cKDTree(near), 2 * np.sin(np.radians(60 / 3600) / 2)
        useD &= ~np.isfinite(T.query(vD, distance_upper_bound=r)[0])
        useS &= ~np.isfinite(T.query(vS, distance_upper_bound=r)[0])
    useD &= ~repeat_field(vD)
    useS &= ~repeat_field(vS)
    parts = []
    for tag, use, v, ra, de, q, a in (
        ("DESI", useD, vD, P.TARGET_RA.values, P.TARGET_DEC.values, qD, aD),
        ("SDSS", useS, vS, S.RA.values, S.DEC.values, qS, aS),
    ):
        ii = np.flatnonzero(use)
        if not len(ii):
            continue
        idx = np.full(len(use), -1)
        idx[ii] = np.arange(len(ii))
        a = a[use[a.p.values]]
        p, cal = idx[a.p.values], ~_in_box(ra[ii], de[ii], box)
        g, H = _shape(a.z.values[cal[p]], zlo, zhi)
        parts.append((tag, v[ii], _classes(q[ii], p, cal, nclass), p, a.z.values, g, H))
        if verbose:
            print(f"  {tag}: {len(ii)} sightlines, {len(p)} clouds in the slice")
    off = np.cumsum([0] + [len(t[1]) for t in parts])
    return _package(
        np.concatenate([t[1] for t in parts]),
        np.concatenate([t[2] for t in parts]),
        np.concatenate([np.full(len(t[1]), k) for k, t in enumerate(parts)]),
        np.concatenate([t[3] + off[k] for k, t in enumerate(parts)]),
        np.concatenate([t[4] for t in parts]),
        parts[0][5],
        [t[6] for t in parts],
        [t[0] for t in parts],
    )


def _two_parts(v, zq, q, p, z, cal, zlo, zhi, tag):
    """Quasars whose spectra reach through the whole slice, and those that reach only its far part, each with their own yields."""
    whole = reaches(zq, zlo)
    lam, sv, H = np.zeros(len(v)), np.where(whole, 0, 1), []
    for k, n in ((0, 20), (1, 5)):
        i = np.flatnonzero(sv == k)
        idx = np.full(len(v), -1)
        idx[i] = np.arange(len(i))
        c = sv[p] == k
        lam[i] = _classes(q[i], idx[p[c]], cal[i], n)
        g, h = _shape(z[c], zlo, zhi)
        H.append(h)
    return _package(v, lam, sv, p, z, g, H, [tag, tag + ", far part only"])


def discovery_sightlines(zlo=ZLO, zhi=ZHI, box=ARC_BOX, ewmin=0.0):
    """The quasars that Zhu & Menard searched and the clouds they found: the data behind the Giant Arc."""
    Q, A = np.load(WORK / "zm_quasars.npz"), np.load(WORK / "zm_clouds.npz")
    v = vec(Q["ra"], Q["dec"])
    s = (A["z"] >= zlo) & (A["z"] <= zhi) & (A["ew"] >= ewmin)
    d, p = cKDTree(v).query(vec(A["ra"][s], A["dec"][s]), distance_upper_bound=np.radians(1.5 / 3600))
    ok = np.isfinite(d)
    p = np.where(ok, p, 0)
    use = (Q["zq"] > zhi) & reaches(Q["zq"], zhi) & ~repeat_field(v)
    ok &= use[p]
    z, p = A["z"][s][ok], p[ok]
    p = (np.cumsum(use) - 1)[p]
    cal = ~_in_box(Q["ra"][use], Q["dec"][use], box)
    return _two_parts(v[use], Q["zq"][use], Q["sn"][use], p, z, cal, zlo, zhi, "ZM")


def newer_sightlines(zlo=ZLO, zhi=ZHI, box=ARC_BOX, which="all quasars"):
    """The newer SDSS list, in which the two rings were found: clouds of Anand et al. (2021) in quasars of SDSS DR16, with the limits of
    the Big Ring paper (arXiv 2402.07591): i <= 20.5, both lines at a signal-to-noise of at least 4 and 2, quasars of at least 4.
    which: all quasars, those that Zhu & Menard had searched before, or the others."""
    import fitsio, pandas as pd

    S, A = (pd.read_pickle(WORK / f"{n}.pkl") for n in ("sdss_quasars", "sdss_clouds"))
    i = fitsio.read(DATA / "sdss/DR16Q_v4.fits", columns=["PSFMAG"])["PSFMAG"][:, 3]
    a = fitsio.read(DATA / "anand/SDSS_DR16_QSO_based_MgII_Absorber_Catalog.fits")
    s1, s2 = (a[f"REST_EW_MGII_{k}"] / a[f"ERR_REST_EW_MGII_{k}"] for k in (2796, 2803))
    v, old, parent, z = vec(S.RA.values, S.DEC.values), S.ZM.values, A.parent.values, A.Z_ABS.values
    use = (S.Z.values > zhi) & reaches(S.Z.values, zhi) & (i <= 20.5) & (S.SN_MEDIAN_ALL.values >= 4) & ~repeat_field(v)
    use &= {"all quasars": True, "searched for the discovery": old, "not searched for the discovery": ~old}[which]
    k = np.flatnonzero((parent >= 0) & (z >= zlo) & (z <= zhi) & (s1 >= 4) & (s2 >= 2) & use[parent])
    k = k[np.lexsort((z[k], parent[k]))]
    k = k[np.r_[True, (np.diff(parent[k]) != 0) | (np.diff(z[k]) > 0.003)]]  # repeat visits: one entry per quasar within 0.003
    ii = np.flatnonzero(use)
    p, z = np.searchsorted(ii, parent[k]), z[k]
    cal = ~_in_box(S.RA.values[ii], S.DEC.values[ii], box)
    return _two_parts(v[ii], S.Z.values[ii], S.SN_MEDIAN_ALL.values[ii], p, z, cal, zlo, zhi, "SDSS")


# ---------------------------------------------------------------- galaxies against random points
def is_north(d):
    return (d["PHOTSYS"] == b"N") | (d["PHOTSYS"] == "N")


class Field:
    """Galaxies and random points of one redshift slice. Randoms are scaled to the data in steps of 0.01 in redshift,
    separately for the two imaging surveys."""

    def __init__(s, d, r, lo, hi, cosmo=PAPER):
        d, r = d[(d["Z"] > lo) & (d["Z"] < hi)], r[(r["Z"] > lo) & (r["Z"] < hi)]
        s.rw = np.zeros(len(r))
        nd, s.nr = is_north(d), is_north(r)
        e = np.arange(lo, hi + 0.005, 0.01)
        for a, b in ((nd, s.nr), (~nd, ~s.nr)):
            if a.sum() and b.sum():
                x = np.histogram(d["Z"][a], bins=e, weights=d["WEIGHT"][a])[0]
                y = np.histogram(r["Z"][b], bins=e, weights=r["WEIGHT"][b])[0]
                f = np.where(y > 0, x / np.maximum(y, 1e-9), 0)
                s.rw[b] = r["WEIGHT"][b] * f[np.clip(np.digitize(r["Z"][b], e) - 1, 0, len(e) - 2)]
        s.dw = d["WEIGHT"].astype(float)
        s.dv, s.rv = vec(d["RA"], d["DEC"]), vec(r["RA"], r["DEC"])
        s.dd, s.rd = cosmo.dc(d["Z"]), cosmo.dc(r["Z"])
        s.dx, s.rx = s.dv * s.dd[:, None], s.rv * s.rd[:, None]

    def excess(s, A, R=None):
        """Weighted galaxies, expected number, raw galaxies and raw random points inside volume A."""
        c, k = A.c if R is None else R @ A.c, np.cos(min(A.rad, np.pi))
        i = np.flatnonzero((s.dv @ c > k) & (s.dd > A.dmin) & (s.dd < A.dmax))
        j = np.flatnonzero((s.rv @ c > k) & (s.rd > A.dmin) & (s.rd < A.dmax))
        X, Y = s.dx[i], s.rx[j]
        if R is not None:
            X, Y = X @ R, Y @ R
        a = A.inside(X) if len(X) else np.zeros(0, bool)
        b = A.inside(Y) if len(Y) else np.zeros(0, bool)
        return float(s.dw[i][a].sum()), float(s.rw[j][b].sum()), int(a.sum()), int(b.sum())
