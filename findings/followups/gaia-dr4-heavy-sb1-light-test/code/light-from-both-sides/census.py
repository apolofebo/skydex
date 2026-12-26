"""Audit all parent systems. Refit signed TESS/Gaia associations from published times."""

import numpy as np
import pandas as pd
from pathlib import Path
import replay as r
from physics import ratio

catalogs = {
    "candidates": (
        25327250,
        "gaia_dr4_compact_triple_candidates_catalog_v2.0.0.csv",
        339,
    ),
    "supported": (25597508, "triples_catalog.csv", 476),
    "fits": (25597508, "ltte_all_fits.csv", 5247),
    "epochs": (25597508, "timing_all.csv.gz", None),
}


def get(name):
    key, f, n = catalogs[name]
    data = pd.read_csv(
        f
        if Path(f).exists()
        else f"https://zenodo.org/api/records/{key}/files/{f}/content",
        compression="gzip" if f.endswith(".gz") else None,
    )
    if n:
        assert len(data) == n
    return data.rename(columns={"gaia_dr4_source_id": "source_id"})


def extract():
    all_ids = r.targets()[["source_id"]]
    for k, cols in [
        ("candidates", "P_eb_days prior_art_status"),
        ("supported", "tic A sigma_A robust validated grade"),
        ("fits", "A sA n_chunks fail"),
        ("epochs", "t dt err seg t0 t1"),
    ]:
        all_ids.merge(get(k), on="source_id")[["source_id"] + cols.split()].to_csv(
            k + ".csv", index=False
        )


def offsets(g, obs, unit=False):
    # Project out intercept and a linear clock before comparing the delay shape.
    r.G = g
    x = obs.t.to_numpy()
    w = np.ones_like(x) if unit else 1 / (86400 * obs.err.to_numpy())
    y = obs.dt.to_numpy() * 86400 * w
    z = np.column_stack([np.ones(len(x)), x - x.mean()]) * w[:, None]
    Q = np.linalg.qr(z)[0]
    resid = lambda a: a - Q @ (Q.T @ a)
    D = resid(r.delay(x[:, None], np.arange(4096) / 4096) * w[:, None])
    Y = resid(y)
    u = Y @ D / np.linalg.norm(D, axis=0)
    return (
        (Y @ D[:, 0]) / (D[:, 0] @ D[:, 0]),
        u[0] / np.linalg.norm(Y),
        np.mean(u <= u[0]),
        np.mean(u < 0),
    )


def main():
    a = r.targets()
    assert len(a) == 204 and (a.flag_k3 == (ratio(a, 3) < 1)).all()
    a["R3_adjusted"] = ratio(a, 3, True)
    for name in ["candidates", "fits", "supported"]:
        a = a.merge(
            pd.read_csv(name + ".csv", dtype={"tic": "Int64"}),
            on="source_id",
            how="left",
            validate="1:1",
            suffixes=("", "_catalog"),
        )
    a = a[
        [
            "source_id",
            "tic",
            "phot_variable_best_class",
            "mass_function_solar",
            "ratio",
            "maximum_k3",
            "R3_adjusted",
            "flag_k3",
            "P_eb_days",
            "n_chunks",
            "A",
            "sA",
            "fail",
            "grade",
            "robust",
            "validated",
        ]
    ]
    a.to_csv("crossmatch.csv", index=False)
    for flag, row in a.groupby("flag_k3"):
        print(
            "flag?",
            flag,
            len(row),
            sum(row.phot_variable_best_class == "ECL"),
            row[["P_eb_days", "A", "grade"]].count(),
        )
    rows = []
    for sid, g in pd.read_csv("epochs.csv").groupby("source_id"):
        d = r.targets().query("source_id==@sid").iloc[0]
        ref = a[a.source_id == sid].iloc[0]
        assert len(g) == ref.n_chunks
        k, c, p, s = offsets(d, g)
        ku, cu, pu, su = offsets(d, g, True)
        rows.append(
            dict(
                source_id=sid,
                flag=d.flag_k3,
                A=ref.A,
                refit=k,
                correlation=c,
                phase_rank=p,
                p_negative=s,
                unit_scale=ku,
                unit_rank=pu,
            )
        )
    df = pd.DataFrame(rows)
    df.to_csv("phase.csv", index=False)
    print(df.round(4).to_string(index=False))
    for flag, d in df.groupby("flag"):
        print(
            "flag?",
            flag,
            "negative",
            sum(d.refit < 0),
            "phase expectation",
            d.p_negative.sum(),
            "top decile",
            sum(d.phase_rank <= 0.1),
            "unweighted",
            sum(d.unit_rank <= 0.1),
        )
    print(a[a.grade.notna()].to_string(index=False))


if __name__ == "__main__":
    import sys

    if "--extract" in sys.argv:
        extract()
    main()
