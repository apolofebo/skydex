"""Reconstruct the variance change and check it against the two Unite chains."""

import os

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import linalg
from fetch import fetch
from predict import run as predict


def load(cache):
    u = pd.read_csv(cache / "Unite_COSMO_HD_Metadata.csv", dtype={"CID": str})
    h = pd.read_csv(
        cache / "Unite_COSMO_HD.txt", comment="#", sep=r"\s+", dtype={"CID": str}
    )
    for col in ["CID", "IDSURVEY", "MUERR", "zHD", "zHEL"]:
        assert (u[col] == h[col]).all()
    assert np.max(abs(u.MU - h.MU)) <= 5.01e-6
    assert np.max(abs(u.MU - u.MU_BEFOREDELENS + u.LENSDMU)) < 5.01e-9
    with np.load(cache / "Unite_COSMO_covtot_inv_000.npz") as data:
        n = int(data[data.files[0]].item())
        assert n == len(u) == 2884
        w = np.zeros((n, n))
        i, j = np.triu_indices(n)
        w[i, j] = w[j, i] = data[data.files[1]]
    # The file contains precision, so invert before any subsetting.
    C = linalg.cho_solve(linalg.cho_factor(w), np.eye(n))
    assert np.max(abs(C @ w - np.eye(n))) < 1e-8
    return u, h, (C + C.T) / 2


def remove_external(u, C, cache):
    # Match the production-style key splitting tested in the earlier follow-up.
    lookup = {
        "_".join(f"{cid}_{survey}_{field}".split("_")[:2]): k
        for k, (cid, survey, field) in enumerate(zip(u.CID, u.IDSURVEY, u.FIELD))
    }
    assert len(lookup) == len(u)
    m = C.copy()
    sizes = []
    for name in [
        "Unite_duplicate_cid",
        "mucovsys_vpec_unite_2MRS_STAT",
        "mucovsys_vpec_unite_2M++ILOS_STAT",
        "mucovsys_vpec_unite_2M++ILOS_OFFDIAG",
    ]:
        f = pd.read_csv(
            cache / (name + ".cov"), dtype={"CID1": str, "CID2": str}, low_memory=False
        )
        i, j = [
            (f["CID" + k] + "_" + f["IDSURVEY" + k].astype(str)).map(lookup)
            for k in ["1", "2"]
        ]
        ok = i.notna() & j.notna()
        a, b = i[ok].to_numpy(int), j[ok].to_numpy(int)
        sizes.append((name, len(f), len(a), np.count_nonzero(f.MU_COV[ok])))
        m[a, b] -= f.MU_COV[ok].values
    assert np.max(abs(m - m.T)) < 1e-10
    return m, pd.DataFrame(sizes, columns=["file", "entries", "mapped", "nonzero"])


def reconstruct(m, seed):
    # If the off-diagonal background is F F^T and both reference groups span
    # its columns, m[g,b] pinv(m[a,b]) m[a,g] recovers even the g diagonal.
    folds = np.array_split(np.random.default_rng(seed).permutation(len(m)), 3)
    result = np.empty(len(m))
    tests = []
    for k, g in enumerate(folds):
        a, b = folds[k - 1], folds[k - 2]
        x, s, y = linalg.svd(m[np.ix_(a, b)], full_matrices=False)
        rank = int(np.sum(s > 1e-8))
        left = m[np.ix_(g, b)]
        right = m[np.ix_(a, g)]
        for r in [rank - 1, rank] if seed == 1476 else [rank]:
            pred = (left @ y[:r].T / s[:r]) @ (x[:, :r].T @ right)
            i, j = np.triu_indices(len(g), 1)
            err = (m[np.ix_(g, g)] - pred)[i, j]
            tests.append(
                [
                    seed,
                    k,
                    r,
                    s[rank - 1],
                    s[rank],
                    max(abs(err)),
                    np.sqrt(np.mean(err**2)),
                ]
            )
            if r == rank:
                result[g] = np.diag(pred)
    columns = [
        "seed",
        "fold",
        "rank",
        "last_retained",
        "next",
        "max_offdiag",
        "rms_offdiag",
    ]
    return result, pd.DataFrame(tests, columns=columns)


def profile(C, u, distances):
    # SN-only flat LCDM. Tabulate the profiled curve on a grid and interpolate
    # the five points nearest each minimum. The additive scale is arbitrary.
    om = np.arange(240, 381) * 0.001
    z = u.zHD.values
    x, w = np.polynomial.legendre.leggauss(32)
    t = (1 + z[:, None] * (1 + x) / 2) ** 3 - 1
    scale = (1 + u.zHEL.values) * z * 0.5
    curve = np.column_stack(
        [5 * np.log10(scale * ((1 + p * t) ** (-0.5) @ w)) for p in om]
    )
    L = linalg.cholesky(C, lower=True)
    white = lambda a: linalg.solve_triangular(L, a, lower=True)
    h = white(np.ones(len(u)))
    norm = h @ h
    results = {"omega": om}
    for key, y in distances.items():
        r = white(y[:, None] - curve)
        r -= np.outer(h, h @ r / norm)
        results[key] = (r * r).sum(axis=0)
    return pd.DataFrame(results), np.log(norm / (2 * np.pi))


def run(cache, out):
    fetch(cache)
    out.mkdir(parents=True, exist_ok=True)
    u, h, C = load(cache)
    m, external = remove_external(u, C, cache)
    external.to_csv(out / "external.csv", index=False)
    grids = []
    candidates = []
    for seed in [1476, 8101, 220]:
        b, stats = reconstruct(m, seed)
        grids.append(stats)
        candidates.append(b)
    tests = pd.concat(grids, ignore_index=True)
    tests.to_csv(out / "folds.csv", index=False)
    print(tests.round(11).to_string(index=False), flush=True)
    old = (0.055 * u.zHD.values) ** 2
    inferred = m.diagonal() - candidates[0] - u.MUERR.values**2 + old
    events = u[["CID", "IDSURVEY", "zHD", "LENSDMU", "LENSDMUERR", "MUERR"]].copy()
    events["total_variance"] = C.diagonal()
    events["replacement"] = inferred
    events["fold_range"] = np.ptp(candidates, axis=0)
    events.to_csv(out / "events.csv", index=False, float_format="%.12g")
    sel = (u.zHD > 0.2) & (u.LENSDMU == 0)
    assert not u.LENSDMUERR[sel].any()
    assert (u.MU[sel] == u.MU_BEFOREDELENS[sel]).all()
    sub = C[np.ix_(sel, sel)]
    pd.DataFrame({"upper": sub[np.triu_indices(len(sub))]}).to_csv(
        out / "unchanged.csv", index=False, float_format="%.12g"
    )
    fields = u[u.CID.isin(["Aphrodite", "Primo"])]
    fields[["CID", "SN_RA", "SN_DEC", "zHD"]].to_csv(out / "positions.csv", index=False)
    # Reconstruct the pre-delensing covariance by undoing the inferred diagonal update.
    # Other tests retain the released distances. The scale tests are sensitivities.
    curves = []
    norms = {}
    before = u.MU_BEFOREDELENS.values
    after = h.MU.values
    for label, shift, models in [
        ("published", old * 0, dict(after=after)),
        ("pre", old - inferred, dict(before=before, after=u.MU.values)),
        ("metadata", old - u.LENSDMUERR.values**2, dict(before=before)),
        ("restore206", old * sel, dict(after=after)),
        ("restoreSNLS", old * (u.IDSURVEY == 4), dict(after=after)),
        ("restoreAllZero", old * (u.LENSDMU == 0), dict(after=after)),
    ]:
        p, norm = profile(C + np.diag(shift), u, models)
        norms[label] = norm
        curves.append(p.set_index("omega").add_prefix(label + "_"))
    pd.concat(curves, axis=1).to_csv(out / "profiles.csv", float_format="%.12g")
    chain = []
    for label, tail in [("published", ""), ("pre", "_prelens")]:
        a = np.loadtxt(cache / f"flcdm_sn{tail}_naut.txt")
        like = a[:, -1] - a[:, -2]
        j = np.argmax(like)
        chain.append([label, len(a), a[j, 0], -2 * like[j], norms[label]])
    pd.DataFrame(
        chain,
        columns=["fit", "rows", "omega_at_best", "minus2loglike", "normalization"],
    ).to_csv(out / "chains.csv", index=False, float_format="%.12g")
    predict(cache, out)
    print("done", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("cache", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    run(args.cache, args.out)
