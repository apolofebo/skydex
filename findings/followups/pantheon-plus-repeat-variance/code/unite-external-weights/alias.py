"""Test underscore handling on the exact supplied duplicate file and on a renamed pair."""

import numpy as np, pandas as pd
import scipy.linalg as la
from pathlib import Path
import tempfile
import warnings
from snanatests import synthetic


def alias_test(C, D, E, F, L, u, output):
    raw = pd.read_csv("input/Unite_duplicate_cid.cov", dtype={"CID1": str, "CID2": str})
    src = {
        (r.CID1, r.IDSURVEY1, r.CID2, r.IDSURVEY2): r.MU_COV for r in raw.itertuples()
    }
    full = {(r.CID, r.IDSURVEY): r.Index for r in u.itertuples()}
    direct = np.zeros_like(D)
    for (c, i, d, j), v in src.items():
        if (c, i) in full and (d, j) in full:
            direct[full[(c, i)], full[(d, j)]] = v
    assert np.array_equal(direct, direct.T)
    pairs = np.array(np.nonzero(np.triu(direct - D, 1))).T
    assert len(pairs) == 1
    i, j = pairs[0]
    print("changed keys", u.CID.values[[i, j]])
    key = u.CID + "_" + u.IDSURVEY.astype(str) + "_" + u.FIELD
    clean = ~np.any((abs(L) + abs(direct) + E + F) > 0, axis=0)
    clean[[i, j]] = False
    rec = []
    for seed in [1224, 75011, 1401]:
        A, B = np.array_split(
            np.random.default_rng(seed).permutation(np.flatnonzero(clean)), 2
        )
        W = C[np.ix_(A, B)]
        inv = la.pinv(W, atol=1.0e-8, rtol=0)
        background = (C[i, B] @ inv @ C[A, j] + C[j, B] @ inv @ C[A, i]) / 2
        rec.append(
            [
                seed,
                i,
                j,
                key.iloc[i],
                key.iloc[j],
                direct[i, j],
                C[i, j],
                background,
                C[i, j] - background,
            ]
        )
    pd.DataFrame(
        rec, columns="seed i j key_i key_j direct observed background residual".split()
    ).to_csv(output / "alias.csv", index=False, float_format="%.12g")
    rows = []
    for version in ["jul", "dec"]:
        env = synthetic(version, reader=True)
        with warnings.catch_warnings(), tempfile.TemporaryDirectory() as temp:
            warnings.simplefilter("ignore", FutureWarning)
            for mode in ["original", "renamed"]:
                key0 = key.iloc[[i, j]].copy()
                f = "input/Unite_duplicate_cid.cov"
                if mode == "renamed":
                    f = str(Path(temp) / "test.cov")
                    raw.replace("2005df_ANU", "2005dfANU").to_csv(f, index=False)
                    key0 = key0.str.replace("2005df_ANU", "2005dfANU")
                block = env["get_covsys_from_covfile"](
                    pd.DataFrame({"CIDstr": key0}), f
                )[0]
                rows.append([version, mode, direct[i, j], block[0, 1]])
    pd.DataFrame(rows, columns="version mode direct executable".split()).to_csv(
        output / "reader.csv", index=False, float_format="%.12g"
    )
