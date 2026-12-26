"""Sensitivity checks added after the validation result."""

import pandas as pd
import numpy as np
from scipy.stats import spearmanr, rankdata
from analysis import partial
from physics import proj


def main():
    x = pd.read_csv("catalog.csv")
    v = x[(x["sample"] == "validation") & x.rho.notna()]
    print(
        "partial+P,e,Teff",
        partial(v, ["K", "n_days", "period", "eccentricity", "teff"]),
    )
    print("flag and escapes", pd.crosstab(v.Rmax < 1, v.p_width < 0.05 / len(v)))
    d = pd.read_csv("daily.csv")
    rng = np.random.default_rng(6179)
    for r in x[(x.p_width > 0.0002) & (x.p_width < 0.0011)].itertuples():
        z = d[d.source_id == r.source_id]
        a, b = rankdata(z.offset), rankdata(z.vbroad)
        count = 0
        for i in range(200):
            count += (rng.permuted(np.tile(a, (10000, 1)), axis=1) @ b >= a @ b).sum()
        print("near threshold", r.source_id, r.sample, r.p_width, (count + 1) / 2000001)
    p = pd.read_csv("parents.csv")
    w = pd.read_csv("widths.csv")
    w["day"] = np.floor(w.mjd)
    for rule in ["last", "median", "first"]:
        if rule == "median":
            q = w.groupby(["source_id", "day"], as_index=False).median()
        else:
            q = w.drop_duplicates(["source_id", "day"], keep=rule)
        q = q.merge(p, on="source_id")
        q["offset"] = abs(proj(q).ravel() - q.center_of_mass_velocity)
        rows = []
        for s, g in q.groupby("source_id"):
            if s in v.source_id.values:
                rows.append((s, spearmanr(g.vbroad, g.offset).statistic))
        merged = v.merge(
            pd.DataFrame(rows, columns=["source_id", "alt"]), on="source_id"
        )
        print(rule, len(merged), spearmanr(merged.R, merged.alt).statistic)


if __name__ == "__main__":
    main()
