"""The Giant Ring (Lopez & Clowes, MNRAS, 21 December 2026, arXiv 2604.17534) in DESI's galaxies, on the half that DESI
DR1 covers. usage: python giant_ring.py design | places 0..5 | join_places | galaxies | own_light

The ring is an elliptical shell, 40 Mpc wide, drawn in a plane that the paper calls the project plane, through the whole
redshift slice. The paper does not print where the plane points. It was recovered from the vector figures in the paper's
source: 47 of the arc's clouds, whose positions in space are known, fall on their plotted points to 0.02 Mpc, and the
shells below hold the same 94 and 95 clouds as in the paper. The paper gives the slice as 0.722 to 0.862, but the clouds
in its figures reach from 0.718 to 0.866 in the catalogue of Anand et al. (2021), with sharp edges. That is used here."""

import sys
import numpy as np
from lib import *

LOW, HIGH = 0.7178, 0.8663
LRG, RAN = "desi/LRG_NGC_clustering.dat.fits", "desi/LRG_NGC_{}_clustering.ran.fits"
# the two axes of the plane as unit vectors, and the shift of the origin in Mpc
FLAT = np.array([[0.619691, -0.782203, 0.064355], [0.538425, 0.483352, 0.690268]]), (0.0, 0.0)
TILTED = np.array([[0.630723, -0.772284, 0.075941], [0.580804, 0.534702, 0.613808]]), (4.987, 268.277)
RINGS = {  # plane; centre, half axes in Mpc, angle; clouds in the paper, and the number expected there (from its sigma)
    "predicted ring": (FLAT, 5.12, 52.15, 587.6, 442.0, 0.2782, 94, 67.1),
    "ring seen by eye": (TILTED, 120.0, 36.7, 530.0, 438.0, 0.304, 95, 62.9),
    "best-fitting ring": (TILTED, 40.0, 35.0, 570.0, 480.0, 0.0, 112, 71.9),
}


class Ring(Shape):
    kind = "ring"

    def __init__(s, plane, x, y, a, b, angle, *_, width=40.0, cut=None):
        (s.M, s.off), s.x, s.y, s.a, s.b, s.t, s.half, s.cut = plane, x, y, a, b, angle, width / 2, cut
        s.c = np.cross(*FLAT[0])
        s.dmin, s.dmax = PAPER.dc(LOW), PAPER.dc(HIGH)
        s.rad = np.arcsin((np.hypot(x, y) + a + 3 * s.half) / s.dmin)

    def flat(s, Q):  # coordinates in the plane
        return Q @ s.M.T + s.off

    def inside(s, Q):
        p, q = (s.flat(Q) - (s.x, s.y)).T
        p, q = p * np.cos(s.t) + q * np.sin(s.t), q * np.cos(s.t) - p * np.sin(s.t)
        d = np.linalg.norm(Q, axis=1)
        out = (np.hypot(p / (s.a + s.half), q / (s.b + s.half)) < 1) & (np.hypot(p / (s.a - s.half), q / (s.b - s.half)) > 1)
        out &= (d > s.dmin) & (d < s.dmax) & (Q @ s.c > 0)
        return out & ~s.cut.inside(Q) if s.cut else out


def regions():
    R = {k: Ring(*v) for k, v in RINGS.items()}
    R["predicted ring without the arc"] = Ring(*RINGS["predicted ring"], cut=Shape(arc_parts()))
    return R


def scattered(A, rng, n):  # n random points spread evenly through the slice around the ring
    z = 1 - rng.random(n) * (1 - np.cos(A.rad))
    t, e = rng.random(n) * 2 * np.pi, np.sqrt(1 - z**2)
    d = (A.dmin**3 + rng.random(n) * (A.dmax**3 - A.dmin**3)) ** (1 / 3)
    return np.stack([e * np.cos(t), e * np.sin(t), z], 1) @ np.stack([*FLAT[0], A.c]) * d[:, None]


def paper_clouds():  # positions in space of the clouds that the paper plots (read off its figure, matched to Anand et al.)
    T = read_table("ring_clouds.csv")
    return PAPER.xyz(*(np.array([float(r[k]) for r in T]) for k in ("ra", "dec", "z")))


def design():
    """How much of the ring can DESI's galaxies test, and how strong is the paper's own excess in that part?
    No DESI galaxy is read here, only the random points that mark where DESI has looked. new_clouds_expected: gas clouds
    that DESI quasars outside SDSS DR16, the sample behind the ring, should show there. Too few for a test."""
    import healpy as hp

    ns, P, rows = 512, paper_clouds(), []
    G = new_sightlines(LOW, HIGH, surveys="D", independent="DR16Q", box=(180, 250, 28, 64))
    n = np.zeros(hp.nside2npix(ns), np.int32)
    for k in range(4):
        r = read_cat(RAN.format(k), LOW, HIGH)
        n += np.bincount(hp.vec2pix(ns, *vec(r["RA"], r["DEC"]).T), minlength=len(n)).astype(np.int32)
    seen = lambda q: n[hp.vec2pix(ns, *(q / np.linalg.norm(q, axis=1)[:, None]).T)] > 0
    whole = None
    for name, A in regions().items():
        U = scattered(A, np.random.default_rng(1), 4000000)
        i, j = A.inside(U), A.inside(P)
        c = seen(U[i])
        if name in RINGS:
            expected = RINGS[name][-1]
            whole = i.sum() if whole is None else whole
        else:
            expected = RINGS["predicted ring"][-1] * i.sum() / whole
        q = np.array(G["T"].query_ball_point(A.c, 2 * np.sin(A.rad / 2)), int)
        rows.append(
            dict(
                region=name,
                clouds=int(j.sum()),
                clouds_expected=round(expected, 1),
                share_seen_by_desi=round(c.mean(), 3),
                clouds_there=int(seen(P[j]).sum()),
                expected_there=round(expected * c.mean(), 1),
                new_clouds_expected=round(A.expect(G["v"][q], G["lam"][q], G["sv"][q], G["zg"], G["H"]).sum(), 1),
            )
        )
        print(rows[-1])
    write_table("ring_design.csv", rows)


def places(part):
    """Natural scatter. 0..4: the ring's own place and three random places in each of 25 simulated DESI universes.
    5: 40 random places in the data."""
    import fitsio

    R, rows, part = regions(), [], int(part)

    def look(F, tag, n, rng):
        for k, A in R.items():
            home = F.excess(A)
            if part < 5:
                rows.append(
                    dict(where=f"{tag}, at the ring", region=k, found=round(home[0], 1), expected=round(home[1], 1), deg_from_ring=0.0)
                )
            m = t = 0
            while m < n and t < 40 * n:
                t += 1
                u = F.rv[rng.integers(len(F.rv))]
                x = F.excess(A, random_rot(A.c, u, rng))
                if x[1] > 0.7 * home[1]:
                    m += 1
                    far = round(np.degrees(np.arccos(np.clip(u @ A.c, -1, 1))), 1)
                    rows.append(
                        dict(where=f"{tag}, random place", region=k, found=round(x[0], 1), expected=round(x[1], 1), deg_from_ring=far)
                    )

    if part < 5:
        r = read_cat("mocks/0/LRG_NGC_0_clustering.ran.fits", LOW, HIGH)
        for m in range(part, 25, 5):
            d = fitsio.read(DATA / f"mocks/{m}/LRG_NGC_clustering.dat.fits", columns=COLS)
            look(Field(d, r, LOW, HIGH), f"mock {m}", 3, np.random.default_rng(500 + m))
    else:
        look(Field(read_cat(LRG, LOW, HIGH), read_cat(RAN.format(0), LOW, HIGH), LOW, HIGH), "data", 40, np.random.default_rng(55))
    write_table(f"ring_part_{part}.csv", rows)


def join_places():
    write_table("ring_random_places.csv", [r for k in range(6) for r in read_table(f"ring_part_{k}.csv")])
    for k in range(6):
        (TABLES / f"ring_part_{k}.csv").unlink()


def galaxies():
    """The count: DESI's luminous red galaxies in each ring, then variants of the predicted one."""
    d, rows = read_cat(LRG, LOW, HIGH), []

    def add(variant, region, F, A):
        w, e, n, m = F.excess(A)
        rows.append(dict(variant=variant, region=region, galaxies=n, weighted=round(w, 1), expected=round(e, 1), random_points=m))
        print(f"{variant:32s} {region:32s} {n:5d} galaxies, weighted {w:7.1f}, expected {e:7.1f}, {w / e - 1:+.3f}", flush=True)

    first = "predicted ring"
    for v, k in (("random files 2 and 3", (2, 3)), ("main", (0, 1))):
        F = Field(d, np.concatenate([read_cat(RAN.format(j), LOW, HIGH) for j in k]), LOW, HIGH)
        for name, A in regions().items():
            add(v, name, F, A)
    for w in (20, 80):
        add(f"shell {w} Mpc wide", first, F, Ring(*RINGS[first], width=w))
    A = Ring(*RINGS[first])
    A.dmin, A.dmax = PAPER.dc(0.722), PAPER.dc(0.862)
    add("depth as printed in the paper", first, F, A)
    write_table("ring_galaxies.csv", rows)


def own_light():
    """Added after the look: the rings in the SDSS list in which they were found. How much of their excess is the Giant Arc's, and how much
    comes from quasars that had been searched for the arc before?"""
    from weigh import big_ring

    R, rows = dict(regions(), **{"Big Ring": big_ring()}), []
    for which in ("all quasars", "searched for the discovery", "not searched for the discovery"):
        G = newer_sightlines(LOW, HIGH, box=(185, 245, 28, 66), which=which)
        for name, A in R.items():
            n, e = A.count(G)
            rows.append(dict(quasars=which, region=name, found=n, expected=round(e, 1)))
            print(rows[-1], f"{n / e - 1:+.2f} +- {e ** -0.5:.2f}")
    write_table("rings_own_light.csv", rows)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
