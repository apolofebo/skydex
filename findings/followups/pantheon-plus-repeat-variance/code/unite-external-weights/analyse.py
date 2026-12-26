"""Reproduce the external covariance isolation, release comparisons and cosmology fits."""

from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parent)
from fetch import fetch

fetch()
from experiment import *
from fits import scenario, hostvector
from snanatests import synthetic
from alias import alias_test
from itertools import combinations


def save(df, name):
    df.to_csv(out / (name + ".csv"), index=False, float_format="%.12g")
    print(name, len(df), flush=True)


def inputs():
    # Match SNANA's CID_IDSURVEY_FIELD conversion. All 2,884 keys must be unique.
    lookup = {
        "_".join((c + "_" + str(i) + "_" + f).split("_")[:2]): k
        for k, (c, i, f) in enumerate(zip(u.CID, u.IDSURVEY, u.FIELD))
    }
    assert len(lookup) == len(u) == len(hd) == 2884
    for col in ["CID", "IDSURVEY", "zHD", "zHEL", "MUERR", "MUERR_VPEC"]:
        assert (u[col] == hd[col]).all()
    names = [
        "Unite_duplicate_cid.cov",
        "mucovsys_vpec_unite_2MRS_STAT.cov",
        "mucovsys_vpec_unite_2M++ILOS_STAT.cov",
        "mucovsys_vpec_unite_2M++ILOS_OFFDIAG.cov",
    ]
    stats = []
    matrices = []
    for name in names:
        df = pd.read_csv(
            "input/" + name,
            dtype={"CID1": str, "CID2": str},
            float_precision="high",
            low_memory=False,
        )
        ix = (df.CID1 + "_" + df.IDSURVEY1.astype(str)).map(lookup)
        jx = (df.CID2 + "_" + df.IDSURVEY2.astype(str)).map(lookup)
        good = ix.notna() & jx.notna()
        C = np.zeros((len(u), len(u)))
        C[ix[good].to_numpy(int), jx[good].to_numpy(int)] = df.MU_COV[good].values
        assert np.array_equal(C, C.T)
        stats.append([name, len(df), good.sum(), np.count_nonzero(C)])
        matrices.append(C)
    save(pd.DataFrame(stats, columns="file entries mapped nonzero".split()), "sources")
    return matrices


def separate(C, D, E, F, L):
    z = u.zHD.to_numpy()
    clean = ~np.any((abs(L) + abs(D) + E + F) > 0, axis=0)
    ii = np.flatnonzero(~clean)
    assert clean.sum() == 1547
    i, j = np.triu_indices(len(ii), 1)
    I, J = ii[i], ii[j]
    ds, ls = D[I, J], L[I, J]
    v = (ls != 0) & (ds == 0)
    dup = (ds != 0) & (ls == 0)
    both = (ds != 0) & (ls != 0)
    blank = (ds == 0) & (ls == 0)
    tests = []
    for seed in [1224, 75011, 1401]:
        A, B = np.array_split(
            np.random.default_rng(seed).permutation(np.flatnonzero(clean)), 2
        )
        x, s, y = la.svd(C[np.ix_(A, B)], full_matrices=False)
        auto = int(np.count_nonzero(s > 1.0e-8))
        assert auto == 44
        for rank in [40, 43, auto, 46] if seed == 1224 else [auto]:
            P = (C[np.ix_(ii, B)] @ y[:rank].T / s[:rank]) @ (
                x[:, :rank].T @ C[np.ix_(A, ii)]
            )
            P = (P + P.T) * 0.5
            obs = C[I, J] - P[i, j]
            err = obs - ls - ds
            slope = lambda x, y: (x @ y) / (x @ x)
            tests.append(
                [
                    seed,
                    rank,
                    s[43],
                    s[44],
                    slope(ls[v], obs[v]),
                    slope(ds[dup], obs[dup]),
                    abs(err).max(),
                    np.sqrt(np.mean(err[v] ** 2)),
                ]
            )
            if seed != 1224 or rank != auto:
                continue
            save(
                pd.DataFrame({"mode": np.arange(1, len(s) + 1), "singular": s}),
                "spectrum",
            )
            tables = []
            for label, ix in [
                ("velocity", v),
                ("duplicate", dup),
                ("overlap", both),
                ("blank", blank),
            ]:
                a, b = ls[ix] + ds[ix], obs[ix]
                tables.append(
                    [
                        label,
                        len(a),
                        a @ a,
                        a @ b,
                        b @ b,
                        abs(a - b).max(),
                        np.sqrt(np.mean((a - b) ** 2)),
                        np.sqrt(np.mean((0.49 * ls[ix] + ds[ix] - b) ** 2)),
                    ]
                )
            save(
                pd.DataFrame(
                    tables,
                    columns="group n xx xy yy max_abs_error rms_unit rms_049".split(),
                ),
                "weights",
            )
            k = np.flatnonzero(v)
            rng = np.random.default_rng(2225)
            subset = np.unique(
                np.r_[
                    rng.choice(k, 720, replace=False),
                    k[np.argsort(-abs(ls[k]))[:80]],
                    np.flatnonzero(ds != 0),
                ]
            )
            save(
                pd.DataFrame(
                    dict(
                        i=I[subset],
                        j=J[subset],
                        velocity=ls[subset],
                        duplicate=ds[subset],
                        released=C[I[subset], J[subset]],
                        background=P[i[subset], j[subset]],
                        isolated=obs[subset],
                    )
                ),
                "examples",
            )
            a, b = ls[v], obs[v]
            null = []
            for trial in range(100):
                null.append(slope(rng.permutation(a), b))
            save(pd.DataFrame({"shuffled_slope": null}), "shuffles")
            # Recover the low-z diagonal independently of external off-diagonals.
            low = ii[z[ii] < 0.1]
            assert not np.any(u.LENSDMUERR.values[low])
            V = (
                C.diagonal()[ii]
                - P.diagonal()
                - u.MUERR.values[ii] ** 2
                + (0.055 * z[ii]) ** 2
            )
            d = pd.DataFrame(
                dict(
                    row=ii,
                    z=z[ii],
                    twoMRS=E.diagonal()[ii],
                    iLOS=F.diagonal()[ii],
                    inferred=V,
                )
            )
            d = d[d.z < 0.1]
            save(d, "diagonal")
            print(
                "low z joint slopes",
                np.linalg.lstsq(d[["twoMRS", "iLOS"]], d.inferred, rcond=None),
            )
            # Test omitted velocities only after isolating actual file contributions.
            Egs = [
                g
                for g in events(sky, u.PKMJD.values)
                if np.ptp(z[g]) == np.ptp(u.zHEL.values[g]) == 0
            ]
            sens = []
            for g in Egs:
                for g1, g2 in combinations(g, 2):
                    w = np.flatnonzero((I == g1) & (J == g2))
                    if len(w):
                        sens.append(
                            [
                                g1,
                                g2,
                                u.CID[g1],
                                u.CID[g2],
                                u.MUERR_VPEC[g1] * u.MUERR_VPEC[g2],
                                D[g1, g2],
                                L[g1, g2],
                                err[w[0]],
                            ]
                        )
            save(
                pd.DataFrame(
                    sens,
                    columns="i j name_1 name_2 hypothetical_velocity duplicate_file velocity_file residual".split(),
                ),
                "repeats",
            )
    save(
        pd.DataFrame(
            tests,
            columns="seed rank s44 s45 offdiagonal_slope duplicate_slope peak_residual velocity_rms".split(),
        ),
        "splits",
    )


def dove(name):
    f = np.load("input/Dovekie_" + name + ".npz")
    N = f["nsn"].item()
    X = np.zeros((N, N))
    i, j = np.triu_indices(N)
    X[i, j] = X[j, i] = f["cov"]
    return la.inv(X)


def compare(L, E, F, D):
    h = pd.read_csv(
        "input/Dovekie_DES-Dovekie_HD.csv", comment="#", sep=r"\s+", dtype={"CID": str}
    )
    dvel = dove("VPEC") - dove("STATONLY")
    assert len(h) == len(dvel) == 1642
    Y = hd.reset_index().merge(
        h.reset_index(),
        on=["CID", "IDSURVEY"],
        suffixes=["_u", "_d"],
        validate="one_to_one",
    )
    assert (Y.zHD_u == Y.zHD_d).all()
    rows = []

    def match(label, i, j, vel):
        a, b = np.triu_indices(len(i), 1)
        x0, y0 = L[i[a], i[b]], vel[j[a], j[b]]
        sel = x0 != 0
        x, y = x0[sel], y0[sel]
        e = (E.diagonal() + F.diagonal())[i]
        v = vel.diagonal()[j]
        rows.append(
            [
                label,
                len(i),
                len(x),
                sum(abs(x - y) < 1.0e-7),
                sum(abs(0.49 * x - y) < 1.0e-7),
                np.median(y / x),
                sum(e > 0),
                sum((abs(v - e) < 1.0e-7) & (e > 0)),
                np.median(v[e > 0] / e[e > 0]),
            ]
        )

    match("Dovekie", Y.index_u.values, Y.index_d.values, dvel)
    pc = np.fromstring(
        Path("input/Pantheon+SH0ES_122221_VPEC.cov").read_text(), sep=" "
    )[1:].reshape(len(d), len(d)) - cov("STATONLY")
    i, j = np.array(list(cross().items())).T
    ok = (abs(u.zHD.values[i] - d.zHD.values[j]) < 1.0e-6) & ~cal[j]
    for key in ["file", "meyers", "lantesion"]:
        match("Pantheon+ " + key, i[ok], mapping(key)[j[ok]], pc)
    save(
        pd.DataFrame(
            rows,
            columns="release shared_rows offdiagonal_nonzero match_unit match_049 median_ratio diagonal_nonzero diagonal_match diagonal_median_ratio".split(),
        ),
        "crosschecks",
    )


def main():
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        save(
            pd.DataFrame(
                synthetic("jul") + synthetic("dec"),
                columns="source file_scale global_scale documented observed".split(),
            ),
            "software",
        )
    D, E, F, L = inputs()
    U = unite_cov()
    separate(U, D, E, F, L)
    compare(L, E, F, D)
    alias_test(U, D, E, F, L, u, out)
    z = hd.zHD.values
    h = hd.zHEL.values
    gs = [g for g in events(sky, u.PKMJD.values) if np.ptp(z[g]) == np.ptp(h[g]) == 0]
    save(scenario(U, E + F + L, hostvector(hd, gs), z, h, hd.MU.values, gs), "fits")


if __name__ == "__main__":
    main()
