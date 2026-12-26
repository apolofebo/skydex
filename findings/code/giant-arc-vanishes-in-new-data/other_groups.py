"""Test 5: every large group that the 95 Mpc recipe finds in five redshift slices, looked at again in new sightlines and in
DESI galaxies; and how many such groups pure chance makes. usage: python other_groups.py groups ZLO ZHI | chance ZLO ZHI SEED N | join"""

import sys
import numpy as np
from lib import *

SLICES = ((0.502, 0.622), (0.622, 0.742), (0.742, 0.862), (0.862, 0.982), (0.982, 1.100))
RHO0 = 504 / 841e6  # clouds per Mpc3 in the paper's field, for which the authors chose 95 Mpc


def north(G):  # clouds of the northern galactic sky
    ra, de = radec(G["v"][G["ap"]])
    return (ra > 90) & (ra < 300)


def linking(n, zl, zh, area=7900.0):  # 95 Mpc, scaled to the density of clouds in the slice as the authors do
    V = 4 * np.pi / 3 * (PAPER.dc(zh) ** 3 - PAPER.dc(zl) ** 3) * area / 41253
    return 95 * (RHO0 / (n / V)) ** (1 / 3)


def find_groups(zl, zh, nmin=20):  # clouds, their directions, their group numbers, and the numbers of the large groups
    G = discovery_sightlines(zl, zh)
    N = north(G)
    X, w = G["ax"][N], G["v"][G["ap"]][N]
    L = linking(N.sum(), zl, zh)
    lab = fof(X, L)
    u, c = np.unique(lab, return_counts=True)
    return G, N, L, X, w, lab, [u[k] for k in np.argsort(-c) if c[k] >= nmin]


def groups(zl, zh, nmin=20):
    zl, zh = float(zl), float(zh)
    G, N, L, X, w, lab, big = find_groups(zl, zh, nmin)
    print(f"{zl:.3f}-{zh:.3f}: {N.sum()} clouds, linking length {L:.1f} Mpc, {len(big)} groups of {nmin} or more")
    F = Field(read_cat("desi/LRG_NGC_clustering.dat.fits", zl, zh), read_cat("desi/LRG_NGC_0_clustering.ran.fits", zl, zh), zl, zh)
    new = new_sightlines(zlo=zl, zhi=zh, near=w[np.isin(lab, big)], verbose=False)
    # typical density of expected galaxies where DESI is deep, to see how much of a volume it covers
    import healpy as hp

    m = np.bincount(hp.vec2pix(32, *F.rv.T), weights=F.rw, minlength=hp.nside2npix(32))
    deep = np.percentile(m[m > 0], 75) * hp.nside2npix(32) / (4 * np.pi / 3 * (PAPER.dc(zh) ** 3 - PAPER.dc(zl) ** 3))
    rows = []
    for g in big:
        Y = X[lab == g]
        A, T = Shape([Y]), Shape([Y], "tube")
        (n, e), (n2, e2), (D, E, *_), (D2, E2, *_) = A.count(G), A.count(new), F.excess(A), F.excess(T)
        ra, de = (float(q[0]) for q in radec(A.c))
        rows.append(
            dict(z_low=zl, z_high=zh, clouds=len(Y), ra=round(ra, 1), dec=round(de, 1), length_mpc=round(np.linalg.norm(Y[:, None] - Y[None], axis=2).max()), volume_mpc3=f"{A.V[0].vol:.3g}",
                 discovery_found=n, discovery_expected=round(e, 2), new_found=n2, new_expected=round(e2, 2),
                 galaxies_hull=round(D, 1), galaxies_hull_expected=round(E, 1), galaxies_tube=round(D2, 1), galaxies_tube_expected=round(E2, 1),
                 galaxy_depth=round(E / (deep * A.V[0].vol), 2), giant_arc="yes" if zl == ZLO and abs(ra - 216.3) < 1 and abs(de - 39.2) < 1 else "")
        )  # fmt: skip
    write_table(f"groups_{zl:.3f}.csv", rows)


def chance(zl, zh, seed, n):
    """Random clouds (no structure at all) on the real discovery sightlines, linked in the same way."""
    zl, zh, seed, n = float(zl), float(zh), int(seed), int(n)
    G, rng = discovery_sightlines(zl, zh), np.random.default_rng(seed)
    N = north(G)
    L = linking(N.sum(), zl, zh)
    ra, _ = radec(G["v"])
    k = (ra > 90) & (ra < 300)
    V, sv, lam = G["v"][k], G["sv"][k], G["lam"][k] * (N.sum() / G["lam"][k].sum())

    def stats(X):
        lab, big = fof(X, L), []
        u, c = np.unique(lab, return_counts=True)
        for g in u[c >= 40]:
            Y = X[lab == g]
            A = Shape([Y])
            i = np.array(G["T"].query_ball_point(A.c, 2 * np.sin(A.rad / 2)), int)
            e = A.expect(G["v"][i], G["lam"][i], G["sv"][i], G["zg"], G["H"]).sum()
            big.append((len(Y), A.inside(X).sum() / e - 1, np.linalg.norm(Y[:, None] - Y[None], axis=2).max()))
        return dict(
            groups_20=int((c >= 20).sum()),
            groups_40=int((c >= 40).sum()),
            largest=int(c.max()),
            like_the_arc=sum(a >= 44 and x >= 1.21 for a, x, _ in big),  # as many clouds and as dense (its main part: 44 and +1.22)
            and_as_long=sum(a >= 44 and x >= 1.21 and d >= 742 for a, x, d in big),  # and as long (main part, Mpc)
        )

    rows = [dict(z_low=zl, sky="real", **stats(G["ax"][N]))]
    for s in range(n):
        i = np.repeat(np.arange(len(V)), rng.poisson(lam))
        z, x = np.zeros(len(i)), rng.random(len(i))
        for q, H in enumerate(G["H"]):
            z[sv[i] == q] = np.interp(x[sv[i] == q], H, G["zg"])
        rows.append(dict(z_low=zl, sky=f"chance {seed}-{s}", **stats(V[i] * PAPER.dc(z)[:, None])))
    write_table(f"chance_{zl:.3f}_{seed}.csv", rows)


def join():
    parts = [f"groups_{zl:.3f}.csv" for zl, _ in SLICES]
    write_table("groups.csv", [r for p in parts for r in read_table(p)])
    skies = sorted(p.name for p in TABLES.glob("chance_0*.csv"))
    write_table("chance_skies.csv", [r for k, p in enumerate(skies) for r in read_table(p) if r["sky"] != "real" or p.endswith("_1.csv")])
    for p in parts + skies:
        (TABLES / p).unlink()


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
