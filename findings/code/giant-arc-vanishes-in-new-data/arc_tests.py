"""Tests 1, 2 and 4 on the Giant Arc. usage: python arc_tests.py NAME, with NAME one of gas, gas_places, galaxies, earlier_test,
galaxy_places 0..7, join_places, other_desi, sdss_quasars, clusters, join_others, around_clouds, coverage, follow 0..4 SEED,
join_follow, newer_list"""

import sys
import numpy as np
from lib import *

LRG, LRG_RAN = "desi/LRG_NGC_clustering.dat.fits", "desi/LRG_NGC_{}_clustering.ran.fits"


def near_arc():
    ra, de, _, _ = arc_members()
    return vec(ra, de)


def randoms(files, lo=ZLO, hi=ZHI):
    return np.concatenate([read_cat(LRG_RAN.format(k), lo, hi) for k in files])


def gas():
    """Test 1: clouds found and expected in the arc's volume, for the discovery sightlines and for new ones."""
    P, rows, through = arc_parts(), [], []
    hull, tube = Shape(P), Shape(P, "tube")

    def crossing(sample, G):  # how many quasars shine through the volume, and how many set the average
        U = G["v"][G["T"].query_ball_point(hull.c, 2 * np.sin(hull.rad / 2))]
        k = [int((A.expect(U, np.ones(len(U)), np.zeros(len(U), int), G["zg"], G["H"]) > 1e-9).sum()) for A in (hull, tube)]
        through.append(dict(sample=sample, sightlines=len(G["v"]), through_hull=k[0], through_tube=k[1]))
        print(through[-1])

    def add(sample, volume, A, G):
        n, e = A.count(G)
        rows.append(dict(sample=sample, volume=volume, found=n, expected=round(e, 2)))
        print(f"{sample:45s} {volume:12s} {n:4d} found {e:7.1f} expected {n / e - 1:+.3f} +- {np.sqrt(max(n, 1)) / e:.3f} (counting)")

    Z = discovery_sightlines()
    crossing("discovery", Z)
    for v, A in (("hull", hull), ("tube", tube), ("main", Shape(P[:1])), ("appendage", Shape(P[1:]))):
        add("discovery", v, A, Z)
    for x in (0.6, 1.0):  # was the excess there in strong lines too, which faint quasars show just as well?
        Z = discovery_sightlines(ewmin=x)
        add(f"discovery, lines above {x} Angstrom", "hull", hull, Z)
        add(f"discovery, lines above {x} Angstrom", "tube", tube, Z)
    near = near_arc()
    G = new_sightlines(near=near)
    crossing("new", G)
    for v, A in (("hull", hull), ("tube", tube), ("main", Shape(P[:1])), ("appendage", Shape(P[1:]))):
        add("new", v, A, G)
    for r in (20, 40, 60, 80):
        add("new", f"tube {r} Mpc", Shape(P, "tube", r), G)
    for name, o in (
        ("new, DESI spectra only", dict(surveys="D")),
        ("new, SDSS spectra only", dict(surveys="S")),
        ("new, lines above 0.6 Angstrom", dict(ewmin=0.6)),
        ("new, lines above 1.0 Angstrom", dict(ewmin=1.0)),
        ("new, 8 quality classes", dict(nclass=8)),
        ("new, 40 quality classes", dict(nclass=40)),
    ):
        G = new_sightlines(near=near, verbose=False, **o)
        add(name, "hull", hull, G)
        add(name, "tube", tube, G)
    G = new_sightlines(near=None, verbose=False)
    add("new, no 60 arcsec exclusion", "hull", hull, G)
    G = new_sightlines(near=None, independent=False, verbose=False)
    add("all, discovery sightlines included", "hull", hull, G)
    add("all, discovery sightlines included", "tube", tube, G)
    G = new_sightlines(near=near, verbose=False)
    ra, de, z, main = arc_members()
    z[np.flatnonzero(~main & (np.abs(z - 0.8093) < 3e-4))[0]] = 0.8455  # see galaxies()
    X = PAPER.xyz(ra, de, z)
    for v in ("hull", "tube"):
        add("new, alternative member", v, Shape([X[main], X[~main]], v), G)
    import lib

    lib.PAPER = PLANCK  # all distances, of the volume and of the sightlines, in the other cosmology
    G = new_sightlines(near=near, verbose=False)
    for v in ("hull", "tube"):
        add("new, Planck cosmology", v, Shape(arc_parts(PLANCK), v), G)
    lib.PAPER = PAPER
    write_table("arc_gas.csv", rows)
    write_table("arc_sightlines.csv", through)


def gas_places():
    """Natural scatter: the arc's volume on 800 random places."""
    P, rows, G = arc_parts(), [], new_sightlines(near=near_arc())
    for v in ("hull", "tube"):
        A = Shape(P, v)
        for seed in (1, 2):
            o = random_gas_places(A, G, 400, np.random.default_rng(100 + seed), 8000)
            rows += [
                dict(volume=v, found=int(k), expected=round(e, 3), deg_from_arc=round(d, 1), ra=round(a, 2), dec=round(b, 2))
                for k, e, d, a, b in o
            ]
            print(
                v,
                seed,
                len(o),
                f"mean {(o[:, 0] / o[:, 1]).mean() - 1:+.3f} scatter {(o[:, 0] / o[:, 1]).std():.3f} largest {(o[:, 0] / o[:, 1]).max() - 1:+.2f}",
            )
    write_table("gas_random_places.csv", rows)


def galaxies():
    """Test 2: DESI's luminous red galaxies in the arc's volume, with variants."""
    d, r, rows = read_cat(LRG, ZLO, ZHI), randoms(range(6)), []

    def add(variant, volume, F, A):
        w, e, n, m = F.excess(A)
        rows.append(dict(variant=variant, volume=volume, galaxies=n, weighted=round(w, 1), expected=round(e, 1), random_points=m))
        print(f"{variant:28s} {volume:14s} {n:5d} galaxies, weighted {w:7.1f}, expected {e:7.1f}, {w / e - 1:+.3f}")

    P, F = arc_parts(), Field(d, r, ZLO, ZHI)
    for v, A in (("hull", Shape(P)), ("tube", Shape(P, "tube")), ("main", Shape(P[:1])), ("appendage", Shape(P[1:]))):
        add("baseline", v, F, A)
    for R in (10, 20, 40, 50, 60, 80):
        add("baseline", f"tube {R} Mpc", F, Shape(P, "tube", R))
    for k in (0, 1):  # random file 0 and 1 alone
        add(f"random file {k} only", "hull", Field(d, randoms([k]), ZLO, ZHI), Shape(P))
    r = randoms(range(3))
    F, Q = Field(d, r, ZLO, ZHI, PLANCK), arc_parts(PLANCK)
    add("Planck cosmology", "hull", F, Shape(Q))
    add("Planck cosmology", "tube", F, Shape(Q, "tube"))
    d1, r1 = d.copy(), r.copy()
    d1["WEIGHT"], r1["WEIGHT"] = 1, 1
    F = Field(d1, r1, ZLO, ZHI)
    add("no weights", "hull", F, Shape(P))
    add("no weights", "tube", F, Shape(P, "tube"))
    # one quasar of the appendage has two clouds in the slice (z = 0.8093 and 0.8455): use the other one
    ra, de, z, main = arc_members()
    k = np.flatnonzero(~main & (np.abs(z - 0.8093) < 3e-4))[0]
    z[k] = 0.8455
    X = PAPER.xyz(ra, de, z)
    F, Q = Field(d, r, ZLO, ZHI), [X[main], X[~main]]
    add("alternative member", "hull", F, Shape(Q))
    add("alternative member", "tube", F, Shape(Q, "tube"))
    write_table("arc_galaxies.csv", rows)


def earlier_test():
    """Known check: the galaxy number of the earlier DESI test by R. Ou (Zenodo 10.5281/zenodo.23053471), with its own
    recipe: balls of 60 Mpc around the 45 linked clouds, Omega_m = 0.3, average taken outside RA 190-245, Dec 20-70."""
    C, A = Cosmo(70.0, 0.30), np.load(WORK / "zm_clouds.npz")
    s = (A["z"] > ZLO) & (A["z"] < ZHI)
    X = C.xyz(A["ra"][s], A["dec"][s], A["z"][s])
    lab, near = fof(X, 95.0), C.xyz([216.1], [39.2], [0.80])[0]
    big = [k for k in np.unique(lab) if (lab == k).sum() >= 30]
    X = X[lab == min(big, key=lambda k: np.linalg.norm(X[lab == k].mean(0) - near))]
    T, both = cKDTree(X), lambda name: np.concatenate([read_cat(name.replace("NGC", c), ZLO, ZHI) for c in ("NGC", "SGC")])
    d, r = both(LRG), both(LRG_RAN.format(0))
    inside = lambda t: np.isfinite(T.query(C.xyz(t["RA"], t["DEC"], t["Z"]), distance_upper_bound=60)[0])
    away = lambda t: (t["RA"] < 190) | (t["RA"] > 245) | (t["DEC"] < 20) | (t["DEC"] > 70)
    w = [float(t["WEIGHT"][f(t)].sum()) for f in (inside, away) for t in (d, r)]
    rows = [dict(who="R. Ou, version 5", clouds=45, galaxies=1922, random_points=11392, excess=0.092)]
    rows.append(
        dict(
            who="this code",
            clouds=len(X),
            galaxies=round(w[0]),
            random_points=round(w[1]),
            excess=round(w[0] / w[1] / (w[2] / w[3]) - 1, 3),
        )
    )
    print(rows)
    write_table("earlier_test.csv", rows)


def _places(F, H, T, rng, n, tag, rows):
    a, b = F.excess(H), F.excess(T)
    k = t = 0
    while k < n and t < 20 * n:
        t += 1
        u = F.rv[rng.integers(len(F.rv))]
        R = random_rot(H.c, u, rng)
        x = F.excess(H, R)
        if x[1] < 0.7 * a[1]:
            continue
        y = F.excess(T, R)
        k += 1
        far = np.degrees(np.arccos(np.clip(u @ H.c, -1, 1)))
        rows.append(
            dict(
                where=tag,
                hull=round(x[0], 1),
                hull_expected=round(x[1], 1),
                tube=round(y[0], 1),
                tube_expected=round(y[1], 1),
                deg_from_arc=round(far, 1),
            )
        )
    return a, b


def galaxy_places(part):
    """Natural scatter of the galaxies: the arc's place and 8 random places in each of 25 DESI mock universes, and
    160 random places in the data. part = 0..3 for the mocks, 4..7 for the data (run them side by side)."""
    P, rows, k = arc_parts(), [], int(part)
    H, T = Shape(P), Shape(P, "tube")
    if k < 4:
        r = np.concatenate([read_cat(f"mocks/0/LRG_NGC_{j}_clustering.ran.fits", ZLO, ZHI) for j in (0, 1)])
        import fitsio

        for m in range(k, 25, 4):
            d = fitsio.read(DATA / f"mocks/{m}/LRG_NGC_clustering.dat.fits", columns=COLS)
            a, b = _places(Field(d, r, ZLO, ZHI), H, T, np.random.default_rng(77 + m), 8, f"mock {m}, random place", rows)
            rows.append(
                dict(
                    where=f"mock {m}, at the arc",
                    hull=round(a[0], 1),
                    hull_expected=round(a[1], 1),
                    tube=round(b[0], 1),
                    tube_expected=round(b[1], 1),
                    deg_from_arc=0.0,
                )
            )
            print(rows[-1], flush=True)
    else:
        F = Field(read_cat(LRG, ZLO, ZHI), randoms([k - 4]), ZLO, ZHI)
        _places(F, H, T, np.random.default_rng(700 + k - 4), 40, "data, random place", rows)
    write_table(f"part_{k}.csv", rows)


def join_places():
    rows = [r for k in range(8) for r in read_table(f"part_{k}.csv")]
    write_table("galaxy_random_places.csv", rows)
    for k in range(8):
        (TABLES / f"part_{k}.csv").unlink()


def _scatter(f, H, U, rng, n, tries, e0):  # f(R) -> (hull found, hull expected, tube found, tube expected)
    o, t = [], 0
    while len(o) < n and t < tries:
        t += 1
        x = f(random_rot(H.c, U[rng.integers(len(U))], rng))
        if x[1] > 0.7 * e0:
            o.append((x[0] / x[1] - 1, x[2] / max(x[3], 1e-9) - 1))
    return np.array(o)


def _add(rows, tracer, n, x, o):
    rows.append(
        dict(tracer=tracer, objects=int(n), hull=round(float(x[0]), 1), hull_expected=round(float(x[1]), 1), hull_scatter=round(float(o[:, 0].std()), 3),
             tube=round(float(x[2]), 1), tube_expected=round(float(x[3]), 1), tube_scatter=round(float(o[:, 1].std()), 3), random_places=len(o))
    )  # fmt: skip
    print(rows[-1], flush=True)


def _uniform(rows, name, v, z, u, wt, rng, blur, places=100):
    """Tracers without published random points: random directions u with relative depth wt, redshifts drawn from the
    tracer itself. The normalisation comes from the slice more than 16 degrees away from the arc."""
    P = arc_parts()
    H, T = Shape(P), Shape(P, "tube")
    zr = np.clip(rng.choice(z, len(u)) + rng.normal(0, blur, len(u)), ZLO, ZHI)
    dx, rx = v * PAPER.dc(z)[:, None], u * PAPER.dc(zr)[:, None]
    far = lambda q: q @ H.c < np.cos(np.radians(16))
    fac = far(v).sum() / wt[far(u)].sum()

    def f(R=None):
        c = H.c if R is None else R @ H.c
        i, j = v @ c > np.cos(H.rad), u @ c > np.cos(H.rad)
        X, Y = dx[i], rx[j]
        if R is not None:
            X, Y = X @ R, Y @ R
        return tuple(k for A in (H, T) for k in (A.inside(X).sum(), wt[j][A.inside(Y)].sum() * fac))

    x = f()
    _add(rows, name, x[0], x, _scatter(f, H, u, rng, places, 12 * places, x[1]))


def _directions(rng, n):
    u = rng.normal(size=(n, 3))
    return u / np.linalg.norm(u, axis=1)[:, None]


def other_desi():
    """DESI's star-forming galaxies and quasars. DESI has them only beyond redshift 0.8, the far part of the arc."""
    P, rows = arc_parts(), []
    H, T = Shape(P), Shape(P, "tube")
    for name, f in (("DESI star-forming galaxies, z > 0.8", "ELG_LOPnotqso"), ("DESI quasars, z > 0.8", "QSO")):
        F = Field(
            read_cat(f"desi/{f}_NGC_clustering.dat.fits", 0.80, ZHI), read_cat(f"desi/{f}_NGC_0_clustering.ran.fits", 0.80, ZHI), 0.80, ZHI
        )
        g = lambda R=None: (*F.excess(H, R)[:2], *F.excess(T, R)[:2])
        x, rng = g(), np.random.default_rng(9)
        _add(rows, name, F.excess(H)[2], x, _scatter(g, H, F.rv, rng, 40, 1200, x[1]))
    write_table("other_1.csv", rows)


def sdss_quasars():
    """Added after the plan: the quasars that the authors show as support, all of them and with the authors' own
    brightness limits (their Fig. 14). Depth map from quasars of the same brightness at redshifts 0.9 to 2.2."""
    import fitsio, healpy as hp

    d = fitsio.read(DATA / "sdss/DR16Q_v4.fits", columns=["RA", "DEC", "Z", "PSFMAG", "EXTINCTION"])
    mag = d["PSFMAG"][:, 3] - d["EXTINCTION"][:, 3]
    k = (d["RA"] > 100) & (d["RA"] < 270) & (d["DEC"] > 28)
    v, z, mag, rows = vec(d["RA"][k], d["DEC"][k]), d["Z"][k], mag[k], []
    for name, limit, ns in (
        ("SDSS DR16 quasars, all", 99, 32),
        ("SDSS DR16 quasars, i <= 20.0", 20.0, 16),
        ("SDSS DR16 quasars, i <= 19.5", 19.5, 16),
    ):
        rng, s = np.random.default_rng(3), mag <= limit
        o = s & (z > 0.9) & (z < 2.2)
        m = np.bincount(hp.vec2pix(ns, *v[o].T), minlength=hp.nside2npix(ns)).astype(float)
        ok = m > 0.3 * np.median(m[m > 0])
        u = _directions(rng, 6000000)
        u = u[ok[hp.vec2pix(ns, *u.T)]]
        w = s & (z > ZLO) & (z < ZHI) & ok[hp.vec2pix(ns, *v.T)]
        _uniform(rows, name, v[w], z[w], u, m[hp.vec2pix(ns, *u.T)], rng, 0.005)
    write_table("other_2.csv", rows)


def clusters():
    """Added after the plan: galaxy clusters with photometric redshifts (Zou et al. 2021; spectroscopic where there is
    one), all of them and the poor ones that the authors single out (their Fig. 16)."""
    import healpy as hp

    L = [l.rstrip("\n").split("\t") for l in open(DATA / "other/zou.tsv") if l.strip() and l[0] != "#"][3:]
    f = lambda x: float(x) if x.strip() else np.nan
    ra, de, zp, zs, rich = np.array([[f(x) for x in r[:5]] for r in L]).T
    z, v, rows = np.where(np.isfinite(zs), zs, zp), vec(ra, de), []
    c = np.bincount(hp.vec2pix(16, *v.T), minlength=hp.nside2npix(16))
    ok = c > 0.4 * np.median(c[c > 0])

    def good(q):
        a, d = radec(q)
        return ok[hp.vec2pix(16, *q.T)] & (d > 32.5) & (d < 74) & (a > 112) & (a < 268)

    for name, s in (("photometric galaxy clusters, all", rich > -1), ("photometric galaxy clusters, richness <= 22.5", rich <= 22.5)):
        rng = np.random.default_rng(5)
        u = _directions(rng, 6000000)
        u = u[good(u)]
        w = s & good(v) & (z > ZLO) & (z < ZHI)
        _uniform(rows, name, v[w], z[w], u, np.ones(len(u)), rng, 0.004)
    write_table("other_3.csv", rows)


def join_others():
    write_table("arc_other_tracers.csv", [r for k in (1, 2, 3) for r in read_table(f"other_{k}.csv")])
    for k in (1, 2, 3):
        (TABLES / f"other_{k}.csv").unlink()


def around_clouds():
    """Test 4: do DESI's red galaxies gather around ordinary gas clouds? Spheres around every new cloud in the slice."""
    import healpy as hp

    rad, lo, hi = np.array([10.0, 20.0, 31.0, 45.0, 60.0, 80.0, 100.0]), 0.70, 0.905
    F = Field(read_cat(LRG, lo, hi), read_cat(LRG_RAN.format(0), lo, hi), lo, hi)
    G, rng, rows = new_sightlines(near=near_arc()), np.random.default_rng(5), []
    trees = (cKDTree(F.dx), F.dw), (cKDTree(F.rx), F.rw)

    def counts(P):
        out = []
        for T, w in trees:
            o = np.zeros((len(P), len(rad)))
            for k, r in enumerate(rad):
                for s in range(0, len(P), 1000):
                    L = T.query_ball_point(P[s : s + 1000], r, workers=2)
                    m = np.array([len(x) for x in L])
                    if m.sum():
                        c = np.concatenate([np.asarray(x, int) for x in L if len(x)])
                        o[s : s + 1000, k] = np.bincount(np.repeat(np.arange(len(L)), m), weights=w[c], minlength=len(L))
            out.append(o)
        return out

    v, z = G["v"][G["ap"]], G["az"]
    for name, zz in (("clouds", z), ("control: redshifts shuffled among the clouds", rng.permutation(z))):
        a, b = counts(v * PAPER.dc(zz)[:, None])
        ok = b[:, 4] > 0.5 * np.median(b[:, 4][b[:, 4] > 0])  # where DESI has enough coverage
        px = hp.vec2pix(8, *v[ok].T)  # errors by leaving out one patch of sky at a time
        A, B = (np.array([x[ok][px == q].sum(0) for q in np.unique(px)]) for x in (a, b))
        n, d = len(A), A.sum(0) / B.sum(0) - 1
        J = (A.sum(0) - A) / (B.sum(0) - B) - 1
        e = np.sqrt((n - 1) / n * ((J - J.mean(0)) ** 2).sum(0))
        for r, x, y in zip(rad, d, e):
            rows.append(dict(around=name, positions=int(ok.sum()), radius_mpc=int(r), galaxy_excess=round(x, 4), error=round(y, 4)))
            print(rows[-1])
    write_table("galaxies_around_clouds.csv", rows)


def coverage():
    """How much of the arc has DESI's galaxy survey seen? Pixels of 0.013 square degrees with some 35 random points each;
    larger pixels count as covered when only their edge is, and give too high a share."""
    import healpy as hp

    r, ns, rows = randoms(range(6)), 512, []
    n = np.bincount(hp.vec2pix(ns, *vec(r["RA"], r["DEC"]).T), minlength=hp.nside2npix(ns))
    typical, P, rng = np.median(n[n > 0]), arc_parts(), np.random.default_rng(1)
    for v in ("hull", "tube"):
        A = Shape(P, v)
        Q = rng.uniform(A.pts.min(0) - 40, A.pts.max(0) + 40, (3000000, 3))
        c = n[hp.vec2pix(ns, *Q[A.inside(Q)].T)]
        rows.append(
            dict(
                what=f"share of the {v} volume",
                with_any_data=round((c > 0).mean(), 3),
                with_a_third_of_usual_depth=round((c > typical / 3).mean(), 3),
            )
        )
    c = n[hp.vec2pix(ns, *np.concatenate(P).T)]
    rows.append(dict(what="clouds (of 55)", with_any_data=int((c > 0).sum()), with_a_third_of_usual_depth=int((c > typical / 3).sum())))
    print(rows)
    write_table("coverage.csv", rows)
    A, rows = Shape(P), []  # the gas inside and outside the part that DESI's galaxies cover
    for name, G in (("discovery", discovery_sightlines()), ("new", new_sightlines(near=near_arc(), verbose=False))):
        q, s = (np.array(G[k].query_ball_point(A.c, 2 * np.sin(A.rad / 2)), int) for k in ("T", "aT"))
        e = A.expect(G["v"][q], G["lam"][q], G["sv"][q], G["zg"], G["H"])
        a = G["v"][G["ap"][s]][A.inside(G["ax"][s])]
        x, y = (n[hp.vec2pix(ns, *u.T)] > 0 for u in (a, G["v"][q]))
        rows.append(
            dict(
                sample=name,
                found_covered=int(x.sum()),
                expected_covered=round(e[y].sum(), 1),
                found_rest=int((~x).sum()),
                expected_rest=round(e[~y].sum(), 1),
            )
        )
    print(rows)
    write_table("gas_by_coverage.csv", rows)


def follow(slice_number, seed, n=150, seconds=100):
    """Control, added after the look on the advice of our own critic: can new sightlines see real matter in volumes this large?
    The arc's volume, moved to one of five redshift slices, on random places that DESI covers: gas clouds against red galaxies."""
    import time
    from other_groups import SLICES

    (zl, zh), rng, rows, start = SLICES[int(slice_number)], np.random.default_rng([int(seed), int(slice_number)]), [], time.time()
    ra, de, z, main = arc_members()
    X = PAPER.xyz(ra, de, zl + (z - ZLO) * (zh - zl) / (ZHI - ZLO))
    A = Shape([X[main], X[~main]])
    F = Field(read_cat(LRG, zl, zh), read_cat(LRG_RAN.format(0), zl, zh), zl, zh)
    f = Fast(A, new_sightlines(zl, zh, near=near_arc(), verbose=False))
    e0, full = f.count()[1], F.excess(A)[1]
    while len(rows) < int(n) and time.time() - start < float(seconds):
        u = F.rv[rng.integers(len(F.rv))]
        if u @ A.c > np.cos(np.radians(8)):
            continue
        R = random_rot(A.c, u, rng)
        k, e = f.count(R)
        if e < 0.6 * e0:
            continue
        a, b, *_ = F.excess(A, R)
        if b < 0.9 * full:
            continue
        r, d = (round(float(q[0]), 1) for q in radec(u))
        rows.append(dict(z_low=zl, ra=r, dec=d, gas=k, gas_expected=round(e, 2), galaxies=round(a, 1), galaxies_expected=round(b, 1)))
    write_table(f"follow_{slice_number}_{seed}.csv", rows)


def join_follow():
    parts = sorted(TABLES.glob("follow_*.csv"))
    write_table("gas_follows_galaxies.csv", [r for p in parts for r in read_table(p.name)])
    for p in parts:
        p.unlink()


def newer_list():
    """Added after the look. The authors find the arc again in the newer SDSS list (arXiv 2402.07591), and so do we. Which quasars show
    it there: those that were searched for the discovery, or the others?"""
    F, arc, rows = Field(read_cat(LRG, ZLO, ZHI), randoms(range(2)), ZLO, ZHI), Shape(arc_parts()), []
    for name in ("all quasars", "searched for the discovery", "not searched for the discovery"):
        G = newer_sightlines(which=name)
        X, (r, d) = G["ax"], radec(G["ax"])
        Y = X[(r > 196) & (r < 234) & (d > 33) & (d < 56)]  # the field of that paper
        lab = fof(Y, 75.8)
        big = Y[lab == np.bincount(lab).argmax()]
        c = [round(float(q[0]), 1) for q in radec(big.mean(0))]
        w, x, *_ = F.excess(Shape([big]))  # DESI's red galaxies in that group
        far = np.linalg.norm(big[:, None] - big[None], axis=2).max()
        n, e = arc.count(G)
        rows.append(
            dict(quasars=name, sightlines=len(G["v"]), found_in_arc=n, expected_in_arc=round(e, 1), largest_group=len(big), group_ra=c[0],
                 group_dec=c[1], group_length_mpc=round(far), galaxies_in_group=round(w, 1), galaxies_expected=round(x, 1))
        )  # fmt: skip
        print(rows[-1])
    write_table("newer_list.csv", rows)


if __name__ == "__main__":
    WORK.mkdir(exist_ok=True)
    globals()[sys.argv[1]](*sys.argv[2:])
