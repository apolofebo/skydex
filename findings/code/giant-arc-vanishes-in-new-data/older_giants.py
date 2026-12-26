"""Older giants and the control. usage: python older_giants.py quasar_groups | hercules | great_wall | join
Members of the quasar groups: Clowes et al. 2013 (Huge-LQG) and 2012 (U1.28, U1.11), tables of the papers."""

import re, sys
import numpy as np
from lib import *

BOX = (155, 173, -3, 24)  # sky around the quasar groups, left out of the calibration
hull_of = lambda *names: [
    PAPER.xyz(*(np.array([float(r[k]) for r in read_table("lqg_members.csv") if r["group"] in n]) for k in ("ra", "dec", "z")))
    for n in names
]


def structures():
    m, b = ("Huge-LQG, main part",), ("Huge-LQG, branch",)
    return {
        "Huge-LQG, main part and branch": (hull_of(m, b), 1.15, 1.40),
        "Huge-LQG, one volume": (hull_of(m + b), 1.15, 1.40),
        "U1.28": (hull_of(("U1.28",)), 1.16, 1.45),
        "U1.11": (hull_of(("U1.11",)), 0.98, 1.23),
    }


def quasar_groups():
    import fitsio, healpy as hp

    S, rows, done = structures(), [], {}

    def add(name, test, n, obs, exp, scatter):
        rows.append(
            dict(
                structure=name,
                test=test,
                objects=int(n),
                found=round(float(obs), 1),
                expected=round(float(exp), 1),
                scatter=round(float(scatter), 3),
            )
        )
        print(f"{name:32s} {test:34s} {obs:7.1f} found {exp:7.1f} expected {obs / exp - 1:+.3f} +- {scatter:.3f}", flush=True)

    q = fitsio.read(DATA / "sdss/dr7qso.fit.gz")  # the quasars behind the discovery: SDSS DR7, i <= 19.1
    z = q[[c for c in q.dtype.names if c.lower() in ("z", "redshift")][0]]
    im = q[[c for c in q.dtype.names if c.lower() in ("imag", "psfmag_i", "i_mag")][0]]
    bright = vec(q["RA"][im <= 19.1], q["DEC"][im <= 19.1])
    s = (im <= 19.1) & (q["RA"] > 100) & (q["RA"] < 270)
    ra, de, z = q["RA"][s], q["DEC"][s], z[s]
    v, rng = vec(ra, de), np.random.default_rng(2)
    px = hp.vec2pix(16, *v.T)
    m = np.bincount(px, minlength=hp.nside2npix(16))
    ok = m > 0.4 * np.median(m[m > 0])
    u = rng.normal(size=(6000000, 3))
    u /= np.linalg.norm(u, axis=1)[:, None]
    u = u[ok[hp.vec2pix(16, *u.T)]][:1500000]
    inside = lambda a, d: (a > BOX[0]) & (a < BOX[1]) & (d > BOX[2]) & (d < BOX[3])
    ub, vb = inside(*radec(u)), inside(ra, de)
    for name, (P, lo, hi) in S.items():
        w, A = (z > lo - 0.05) & (z < hi + 0.05) & ok[px], Shape(P)
        zr = rng.choice(z[w], len(u)) + rng.normal(0, 0.02, len(u))
        n = A.inside(v * PAPER.dc(z)[:, None]).sum()
        e = A.inside(u * PAPER.dc(zr)[:, None]).sum() * (w & ~vb).sum() / (~ub).sum()
        add(name, "discovery quasars", n, n, e, np.sqrt(n) / e)
    for name, (P, lo, hi) in S.items():
        if (lo, hi) not in done:
            done[lo, hi] = new_sightlines(zlo=lo, zhi=hi, independent=False, box=BOX, verbose=False)
        A = Shape(P)
        n, e = A.count(done[lo, hi])
        o = random_gas_places(A, done[lo, hi], 150, np.random.default_rng(4), 3000)
        add(name, "gas clouds", n, n, e, (o[:, 0] / o[:, 1]).std())
    for test, f in (("new DESI quasars", "QSO"), ("DESI star-forming galaxies", "ELG_LOPnotqso")):
        lo, hi = 0.98, 1.45
        d, r = read_cat(f"desi/{f}_NGC_clustering.dat.fits", lo, hi), read_cat(f"desi/{f}_NGC_0_clustering.ran.fits", lo, hi)
        if f == "QSO":  # leave out the quasars that made the discovery
            d = d[~np.isfinite(cKDTree(bright).query(vec(d["RA"], d["DEC"]), distance_upper_bound=np.radians(2 / 3600))[0])]
        for name, (P, lo, hi) in S.items():
            F, A, rng, o, t = Field(d, r, lo, hi), Shape(P), np.random.default_rng(6), [], 0
            x, e, n, _ = F.excess(A)
            while len(o) < 30 and t < 400:
                t += 1
                y = F.excess(A, random_rot(A.c, F.rv[rng.integers(len(F.rv))], rng))
                if y[1] > 0.7 * e:
                    o.append(y[0] / y[1] - 1)
            add(name, test, n, x, e, np.std(o))
    write_table("older_quasar_groups.csv", rows)


def hercules():
    """Hercules-Corona Borealis: the circle that held 14 of 31 gamma-ray bursts at 1.6 < z < 2.1, rebuilt from GRBweb.
    Density of DESI quasars and gas clouds inside the circle against the rest of the northern sky."""
    import healpy as hp

    B = []
    for l in open(DATA / "other/Summary_table.txt", errors="replace"):
        t = re.split(r"\s{2,}", l.strip())
        if l.startswith("  GRB"):
            try:
                y = int(t[0][3:9])
                B.append(((1900 if y // 10000 > 90 else 2000) * 10000 + y, float(t[3]), float(t[4]), float(t[11])))
            except (ValueError, IndexError):
                pass
    B = np.array(B)
    s = (B[:, 0] <= 20120731) & (B[:, 3] >= 1.6) & (B[:, 3] <= 2.1)
    v, g = vec(B[s, 1], B[s, 2]), np.random.default_rng(0).normal(size=(200000, 3))
    g /= np.linalg.norm(g, axis=1)[:, None]
    k = (g @ v.T > 1 - 2 * 0.1125).sum(1)  # circle of 11.25% of the sky, radius 39.2 degrees
    c = g[k == k.max()].mean(0)
    c /= np.linalg.norm(c)
    a, d = (float(x[0]) for x in radec(c))
    print(f"bursts at 1.6-2.1 up to July 2012: {s.sum()}, best circle holds {k.max()}, centre RA {a:.1f} Dec {d:.1f}")
    rows, cut = [], np.cos(np.radians(39.2))

    def add(name, v, o, e, px):  # errors by leaving out one patch of sky at a time
        i = v @ c > cut
        T = np.array(
            [[o[(px == q) & i].sum(), e[(px == q) & i].sum(), o[(px == q) & ~i].sum(), e[(px == q) & ~i].sum()] for q in np.unique(px)]
        )
        r = lambda t: (t[0] / t[1]) / (t[2] / t[3]) - 1
        S, n = T.sum(0), len(T)
        J = np.array([r(S - T[k]) for k in range(n)])
        rows.append(
            dict(
                test=name,
                inside=round(float(S[0]), 1),
                inside_expected=round(float(S[1]), 1),
                outside=round(float(S[2]), 1),
                outside_expected=round(float(S[3]), 1),
                excess=round(float(r(S)), 4),
                error=round(float(np.sqrt((n - 1) / n * ((J - J.mean()) ** 2).sum())), 4),
            )
        )
        print(rows[-1], flush=True)

    lo, hi = 1.6, 2.1
    F = Field(read_cat("desi/QSO_NGC_clustering.dat.fits", lo, hi), read_cat("desi/QSO_NGC_0_clustering.ran.fits", lo, hi), lo, hi)
    n = np.degrees(np.arcsin(F.dv[:, 2])) > 32.375  # same imaging survey inside and outside
    v = np.concatenate([F.dv[n], F.rv[F.nr]])
    o, e = np.r_[F.dw[n], np.zeros(F.nr.sum())], np.r_[np.zeros(n.sum()), F.rw[F.nr]]
    add("DESI quasars", v, o, e, hp.vec2pix(8, *v.T))
    G = new_sightlines(zlo=lo, zhi=hi, independent=False, box=(0, 0, 0, 0))
    o = np.bincount(G["ap"], minlength=len(G["v"])).astype(float)
    b = np.arcsin(G["v"] @ vec(np.array([192.8595]), np.array([27.1283]))[0])
    for k, t in enumerate(G["tags"]):
        s = (G["sv"] == k) & (b > np.radians(25))
        add(f"gas clouds, {t} spectra", G["v"][s], o[s], G["lam"][s], hp.vec2pix(4, *G["v"][s].T))
    write_table("hercules_corona_borealis.csv", rows)


def great_wall(places=25):
    """Control: the Sloan Great Wall, found with the same linking in SDSS galaxy groups, counted in DESI galaxies."""
    L = [l.rstrip("\n").split("\t") for l in open(DATA / "other/tempel17.tsv", errors="replace") if l.strip() and l[0] != "#"]
    R = [r for r in L[3:] if len(r) == len(L[0])]
    ra, de, z, ng = (np.array([float(r[L[0].index(k)]) for r in R]) for k in ("RAJ2000", "DEJ2000", "zcmb", "Ngal"))
    lo, hi = 0.055, 0.100
    s = (z > lo) & (z < hi) & (ng >= 10) & (ra > 100) & (ra < 270)
    X = PAPER.xyz(ra[s], de[s], z[s])
    n = s.sum() / (4 * np.pi / 3 * (PAPER.dc(hi) ** 3 - PAPER.dc(lo) ** 3) * 7200 / 41253)
    lab = fof(X, 0.80 * n ** (-1 / 3))  # same link in units of the mean spacing as 95 Mpc for the clouds
    at = lambda a, d, zz: lab[np.argmin(np.linalg.norm(X - PAPER.xyz([a], [d], [zz]), axis=1))]
    P = [X[lab == g] for g in np.unique([at(202.0, -1.5, 0.083), at(184.0, 3.0, 0.077)])]
    F = Field(
        read_cat("desi/BGS_BRIGHT_NGC_clustering.dat.fits", 0.03, 0.13),
        read_cat("desi/BGS_BRIGHT_NGC_0_clustering.ran.fits", 0.03, 0.13),
        0.03,
        0.13,
    )
    A, T, rng, o, t = Shape(P), Shape(P, "tube"), np.random.default_rng(8), [], 0
    x, y = F.excess(A), F.excess(T)
    while len(o) < int(places) and t < 600:
        t += 1
        q = F.excess(A, random_rot(A.c, F.rv[rng.integers(len(F.rv))], rng))
        if q[1] > 0.7 * x[1]:
            o.append(q[0] / q[1] - 1)
    rows = [
        dict(volume=v, sdss_groups=sum(map(len, P)), galaxies=q[2], weighted=round(q[0], 1), expected=round(q[1], 1), scatter=e)
        for v, q, e in (("hull", x, round(float(np.std(o)), 3)), ("tube", y, ""))
    ]
    print(rows, "volume", sum(v.vol for v in A.V))
    write_table("sloan_great_wall.csv", rows)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
