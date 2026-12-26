"""Cross-check APOGEE DR17 hot extreme-RV spectra with two published catalogs."""

import os
from pathlib import Path

import pandas as pd
import requests
import sys


def fetch(source):
    url = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
    res = requests.get(
        url, params={"-source": source, "-out.max": "unlimited"}, timeout=90
    )
    res.raise_for_status()
    import io

    rows = pd.read_csv(io.BytesIO(res.content), sep="\t", comment="#", dtype=str).iloc[
        2:
    ]
    return rows.apply(lambda x: x.str.strip())


def query(t):
    be = fetch("J/AJ/149/7/tablea1")
    c = fetch("J/ApJ/942/22/table2")
    print("catalog rows", len(be), len(c))
    assert len(be) == 261 and len(c) == 9733 and be["2MASS"].is_unique
    a = t[["APOGEE", "visit"]].copy()
    a["ABE"] = a.APOGEE.map(dict(zip("2M" + be["2MASS"], be.ABE)))
    a["Campbell_any"] = a.APOGEE.isin(c.ID)
    for key in ["Plate", "MJD", "Fiber"]:
        c[key] = c[key].astype(int)
    a[["Plate", "MJD", "Fiber"]] = a.visit.str.extract(
        r"-(\d+)-(\d+)-(\d+)\.fits"
    ).astype(int)
    c = c.rename(columns={"ID": "APOGEE"})
    cols = [
        "APOGEE",
        "Plate",
        "MJD",
        "Fiber",
        "RVelBr-NN",
        "NN-Good",
        "NN-Det",
        "NN-Dble",
        "NN-Neb",
        "EWBr11-auto",
    ]
    x = a.merge(c[cols], on=cols[:4], how="left", validate="1:1")
    x.to_csv("prior_matches.csv", index=False)


def main():
    os.chdir(Path(__file__).resolve().parent)
    t = pd.read_csv("first.csv").query("group=='test'").copy()
    last = pd.read_csv("last.csv")
    t["repeat"] = (t.countE >= 4) & t.APOGEE.isin(last[last.countE >= 4].APOGEE)
    good = t.e_HRV < 1
    repeated = good & (t.Nvis > 1)
    clean = repeated & (t.s_HRV < 1)
    print(
        "N after VERR < 1, NVISITS > 1, VSCATTER < 1",
        good.sum(),
        repeated.sum(),
        clean.sum(),
    )
    if "--fetch" in sys.argv:
        query(t)
    a = t.merge(
        pd.read_csv("prior_matches.csv"), on=["APOGEE", "visit"], validate="1:1"
    )
    assert len(a) == 352
    for mask in [a.APOGEE.notna(), a.countE >= 4, a["repeat"]]:
        d = a[mask]
        b = d.ABE.notna()
        c = d.Campbell_any
        print(
            "n, ABE, Campbell any, either, same visit",
            len(d),
            b.sum(),
            c.sum(),
            (b | c).sum(),
            d["EWBr11-auto"].notna().sum(),
        )
        for j in [d, d[d["NN-Good"] == 1]]:
            x = j[j["RVelBr-NN"].notna()]
            print(
                "n, peak within 120, VHELIO1 off >300, both, median absolute diffs, double, narrow",
                len(x),
                (abs(x.peak - x["RVelBr-NN"]) <= 120).sum(),
                (abs(x.v1 - x["RVelBr-NN"]) > 300).sum(),
                (
                    (abs(x.peak - x["RVelBr-NN"]) <= 120)
                    & (abs(x.v1 - x["RVelBr-NN"]) > 300)
                ).sum(),
                abs(x.peak - x["RVelBr-NN"]).median(),
                abs(x.v1 - x["RVelBr-NN"]).median(),
                x["NN-Dble"].sum(),
                x["NN-Neb"].sum(),
            )


if __name__ == "__main__":
    main()
