"""Two cross-survey tests of orbital line blending."""

import pandas as pd
import numpy as np
from scipy.stats import spearmanr, rankdata
from pathlib import Path
from physics import proj, ratio, fmass
from controls import permutation
from pairs import run


def samples():
    g = pd.read_csv("parents.csv")
    ap = pd.read_csv("apo1_match.csv")
    ids = ap[ap.SBn == 2].source_id.unique()
    b = g[g.source_id.isin(ids)].merge(
        pd.read_csv("coverage.csv")[
            ["source_id", "vbroad_nb_transits", "teff", "fraction_double_lined"]
        ],
        on="source_id",
        validate="1:1",
    )
    pairs, _ = run(g, ap, report=False)
    rev = (
        pairs.query("flip")
        .sort_values("Z", ascending=False)
        .drop_duplicates("source_id")
    )
    rev.to_csv("reversals.csv", index=False, float_format="%.10g")
    b["sample"] = np.where(b.source_id.isin(rev.source_id), "pilot", "validation")
    h = pd.read_csv("prior.csv").merge(
        pd.read_csv("heavy.csv")[
            ["source_id", "vbroad_nb_transits", "teff", "fraction_double_lined"]
        ],
        on="source_id",
        validate="1:1",
    )
    h["sample"] = np.where(h.vbroad_nb_transits >= 30, "mass_old", "mass_new")
    assert len(b) == 238 and len(h) == 204 and len(rev) == 34
    a = pd.concat([b, h], ignore_index=True)
    assert a.source_id.is_unique
    a["R"] = ratio(a)
    a["Rmax"] = ratio(a, 3)
    a["K"] = a.semi_amplitude_primary
    return a


def pack(a, folder):
    rows = []
    for s in a.query("vbroad_nb_transits>=8").source_id:
        f = folder / f"{s}_RvsEpochParametersSingle.csv"
        if not f.is_file():
            raise FileNotFoundError(f)
        o = pd.read_csv(f)
        assert (o.source_id == s).all()
        w = o[o.vbroad_validity_flag & o.rv_validity_flag & o.vbroad.notna()].copy()
        w["mjd"] = 55197 + w.obs_time_rv
        rows.append(w[["source_id", "mjd", "vbroad", "vbroad_error"]])
    v = pd.concat(rows).sort_values(["source_id", "mjd"])
    v.to_csv("widths.csv", index=False, float_format="%.12g")


def study(a):
    v = pd.read_csv("widths.csv")
    v["day"] = np.floor(v.mjd)
    w = v.drop_duplicates(["source_id", "day"]).merge(a, on="source_id")
    w["offset"] = abs(proj(w).ravel() - w.center_of_mass_velocity)
    w[["source_id", "mjd", "offset", "vbroad", "vbroad_error"]].to_csv(
        "daily.csv", index=False, float_format="%.10g"
    )
    rows = []
    for s, d in w.groupby("source_id"):
        r = prob = ph = 0.0
        if len(d) >= 8:
            r, prob = permutation(d.offset, d.vbroad)
            trial = abs(
                proj(d, np.arange(1024) / 1024)
                - d.center_of_mass_velocity.values[:, None]
            )
            ranked = rankdata(trial, axis=0)
            ph = np.mean(
                rankdata(d.vbroad) @ ranked >= rankdata(d.vbroad) @ ranked[:, 0]
            )
        else:
            r = ph = prob = np.nan
        rows.append(dict(source_id=s, n_days=len(d), rho=r, p_width=prob, p_phase=ph))
    x = a.merge(pd.DataFrame(rows), on="source_id", how="left")
    x = x[
        [
            "source_id",
            "sample",
            "R",
            "Rmax",
            "K",
            "period",
            "eccentricity",
            "vbroad_nb_transits",
            "n_days",
            "rho",
            "p_width",
            "p_phase",
            "teff",
            "fraction_double_lined",
        ]
    ]
    x.to_csv("catalog.csv", index=False, float_format="%.10g")
    return x


def partial(x, names):
    a = rankdata(x[names], axis=0)
    X = np.c_[np.ones(len(a)), a]
    y = rankdata(x[["R", "rho"]], axis=0)
    resid = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    return np.corrcoef(resid.T)[0, 1]


def summaries(x):
    d = x[x.rho.notna()]
    out = []
    for key in ["pilot", "validation", "mass_old", "mass_new", "all_mass", "all_sb2"]:
        z = d[d["sample"] == key]
        if key == "all_mass":
            z = d[d["sample"].str.startswith("mass")]
        if key == "all_sb2":
            z = d[~d["sample"].str.startswith("mass")]
        r, p = permutation(z.R, -z.rho)
        rows = []
        for i in z.index:
            q = z.drop(i)
            rows.append(spearmanr(q.R, q.rho).statistic)
        out.append(
            dict(
                group=key,
                n=len(z),
                rho_R=-r,
                p_negative=p,
                partial=partial(z, ["K", "n_days"]),
                Rmax_r=spearmanr(z.Rmax, z.rho).statistic,
                loo_min=min(rows),
                loo_max=max(rows),
                median_rho=z.rho.median(),
                n_positive=(z.rho > 0).sum(),
                bonferroni=sum(z.p_width < 0.05 / len(z)),
                strong_phase=sum(z.p_phase <= 0.1),
            )
        )
    t = pd.DataFrame(out)
    print(t.round(5).to_string(index=False))
    t.to_csv("summary.csv", index=False, float_format="%.8g")
    print("width maxima in high mass")
    print(
        d[d["sample"].str.startswith("mass")]
        .sort_values("p_width")
        .head(6)
        .to_string(index=False)
    )


if __name__ == "__main__":
    import sys

    a = samples()
    if len(sys.argv) > 1:
        pack(a, Path(sys.argv[1]))
    summaries(study(a))
