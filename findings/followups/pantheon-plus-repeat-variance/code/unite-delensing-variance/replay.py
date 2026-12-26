"""Offline checks of the unchanged-distance covariance block and the released profiles."""

from pathlib import Path
import os

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import sys
import numpy as np
import pandas as pd


def load(root):
    u = pd.read_csv(root / "events.csv", dtype={"CID": str})
    assert len(u) == 2884
    t = u[(u.zHD > 0.2) & (u.LENSDMU == 0)].copy()
    assert (t.LENSDMUERR == 0).all()
    S = np.zeros((len(t), len(t)))
    a, b = np.triu_indices(len(t))
    S[a, b] = S[b, a] = pd.read_csv(root / "unchanged.csv").upper
    np.testing.assert_allclose(S.diagonal(), t.total_variance)
    np.linalg.cholesky(S)
    return u, t, S


def certificate(t, S):
    # Signed residual after removing independent statistical variances.
    # Perturb the rounded inputs in the direction most favorable to retaining them.
    e, z = t.MUERR.to_numpy(), t.zHD.to_numpy()
    rows = []
    for de, dz in [(0, 0), (-0.000005, 0.000005)]:
        V = S - np.diag((e + de) ** 2)
        w = 0.055 * (z + dz)
        minimum = -np.linalg.eigvalsh(V / np.outer(w, w))[0]
        for f in [0, 0.5, 0.99, 1]:
            eig = np.linalg.eigvalsh(V + np.diag(f * w * w))
            rows.append(
                dict(
                    rounding=de != 0,
                    fraction=f,
                    negative=(eig < -1.0e-8).sum(),
                    minimum_eig=eig[0],
                    required_fraction=minimum,
                    smaller_total=(S.diagonal() < (e + de) ** 2).sum(),
                )
            )
    return pd.DataFrame(rows)


def estimates(root):
    profiles = pd.read_csv(root / "profiles.csv").set_index("omega")
    rows = []
    for label, y in profiles.items():
        i = np.argmin(y.to_numpy())
        local = y.iloc[i - 2 : i + 3]
        origin = y.index[i]
        p = np.polynomial.Polynomial.fit(
            local.index.values - origin, local.values, 4
        ).convert()
        shift = min(p.deriv().roots(), key=abs).real
        assert abs(shift) < 0.00051
        rows.append([label, origin + shift, np.sqrt(2 / p.deriv(2)(shift)), p(shift)])
    return pd.DataFrame(rows, columns=["test", "omega", "se", "chi2"]).set_index("test")


def replay(root):
    u, t, S = load(root)
    report = certificate(t, S)
    print(report.to_string(index=False))
    assert len(t) == 206 and report.smaller_total.iloc[0] == 87
    assert report.negative.iloc[0] == 181 and report.negative.iloc[3] == 0
    rng = np.random.default_rng(1588)
    counts = []
    for _ in range(100):
        correction = (0.055 * rng.permutation(t.zHD)) ** 2
        counts.append(
            np.count_nonzero(
                np.linalg.eigvalsh(S + np.diag(correction - t.MUERR**2)) < -1e-8
            )
        )
    print(
        "negative eigenvalues with shuffled redshifts, min / median / max",
        np.percentile(counts, [0, 50, 100]),
    )
    assert min(counts) > 0
    print("uncorrected by survey", t.IDSURVEY.value_counts().to_dict())
    print("maximum change across splits", u.fold_range.max())
    v = u[u.LENSDMU == 0]
    print("zero shifts and SNLS subset", len(v), sum(v.IDSURVEY == 4))
    assert (u.loc[u.IDSURVEY == 4, "LENSDMU"] == 0).all()
    print("replacement range among 206", t.replacement.min(), t.replacement.max())
    print(
        "positive estimated uncertainty with nonzero metadata",
        len(u[u.LENSDMUERR > 0]),
        "max absolute variance discrepancy",
        abs((u.replacement - u.LENSDMUERR**2)[u.LENSDMUERR > 0]).max(),
    )
    m = u[(u.LENSDMU != 0) & (u.LENSDMUERR == 0)]
    print(
        "shift but no metadata error", len(m), "above 1e-7", sum(m.replacement > 1e-7)
    )
    print("maximum inferred replacement", m.loc[m.replacement.idxmax()].to_dict())
    print("thresholds, unchanged / total smaller / maximum abs. inferred replacement")
    for cut in [0.1, 0.2, 0.3, 0.5]:
        k = v[v.zHD > cut]
        print(cut, len(k), sum(k.total_variance < k.MUERR**2), abs(k.replacement).max())
    print(
        "median and maximum increase in total standard error (%)",
        np.percentile(
            (np.sqrt(1 + (0.055 * t.zHD) ** 2 / t.total_variance) - 1) * 100, [50, 100]
        ),
    )
    t = t.assign(sigma=np.sqrt(t.total_variance))
    print(t[t.CID.isin(["Aphrodite", "Primo"])].to_string(index=False))
    a = estimates(root)
    print(a.to_string(float_format=lambda x: f"{x:.8f}"))
    print(
        "pre-delensing fixed-covariance improvement",
        a.chi2.pre_before - a.chi2.pre_after,
    )
    print("restore 206 delta Omega", a.omega.restore206_after - a.omega.published_after)
    for row in pd.read_csv(root / "chains.csv").itertuples():
        test = "published_after" if row.fit == "published" else "pre_before"
        delta = a.chi2[test] + row.normalization - row.minus2loglike
        print(row.fit, "model minus chain minimum", delta)
        assert abs(delta) < 0.01 and abs(a.omega[test] - row.omega_at_best) < 0.0001
    for center, d in pd.read_csv(root / "prediction.csv").groupby("linearization"):
        e = d.eigenvalue
        y = d.squared_residual
        assert len(y) == 206 and e.min() > 0
        old = y.sum()
        new = (y / (1 + e)).sum()
        determinant = np.log1p(e).sum()
        change = new - old + determinant
        print(
            "Conditional test at",
            center,
            "released and restored quadratic forms, logdet change, net change in -2 log p:",
            old,
            new,
            determinant,
            change,
        )
        assert -1.42 < change < -1.41
    folds = pd.read_csv(root / "folds.csv")
    assert len(folds[folds["rank"] == 44]) == 9
    print(
        "worst omitted-pair residual by rank", folds.groupby("rank").max_offdiag.max()
    )


if __name__ == "__main__":
    replay(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent)
