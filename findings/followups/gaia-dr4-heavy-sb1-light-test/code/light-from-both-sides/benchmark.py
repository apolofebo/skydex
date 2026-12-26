"""Offline positive controls for the Gaia DR4 binary photocentre cut."""

from pathlib import Path
import sys

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = HERE
sys.dont_write_bytecode = True
sys.path.insert(0, str(DATA))
from physics import fmass, proj, ratio


def select_spectra(visits, release, sum_errors=True):
    """Choose one reversed pair per source before inspecting Gaia orbital elements."""
    if release == 16:
        a = visits.loc[visits.SBn == 2].copy()
        a["contrast"] = np.nan
    else:
        a = visits.loc[
            (visits.Flag1 == 4) & (visits.Flag2 == 4) & (visits.N == 2)
        ].copy()
        a["contrast"] = a.Amp1 / a.Amp2
    ok = (a.rv - a.rv2).abs() >= 20
    for key in ("e_RVel1", "e_RVel2"):
        ok &= (a[key] > 0) & (a[key] <= 10)
    keys = ["source_id", "ID", "mjd", "rv", "rv2", "e_RVel1", "e_RVel2", "contrast"]
    a = a.loc[ok, keys]
    t = a.merge(a, on=["source_id", "ID"], suffixes=("_a", "_b"))
    t = t[
        (t.mjd_b - t.mjd_a >= 1) & ((t.rv_a - t.rv2_a) * (t.rv_b - t.rv2_b) < 0)
    ].copy()
    d1, d2 = t.rv_b - t.rv_a, t.rv2_b - t.rv2_a
    combine = np.add if sum_errors else np.hypot
    t["z_min"] = np.minimum(
        abs(d1) / combine(t.e_RVel1_a, t.e_RVel1_b),
        abs(d2) / combine(t.e_RVel2_a, t.e_RVel2_b),
    )
    t["q"] = -d1 / d2
    t["velocity_center"] = (t.rv_a + t.q * t.rv2_a) / (1 + t.q)
    t = t[(t.q > 0) & (t.z_min >= 5)]
    return t.sort_values(
        ["z_min", "mjd_a", "mjd_b"], ascending=[False, True, True]
    ).drop_duplicates("source_id")


def phase_control(t, steps=4096):
    """Independent uniform offsets per orbit. Preserve each pair's actual cadence."""
    grid = np.arange(steps) / steps
    both = np.ones((len(t), steps), dtype=bool)
    for suffix in ("a", "b"):
        orbital = (
            proj(t.assign(mjd=t["mjd_" + suffix]), grid)
            - t.center_of_mass_velocity.to_numpy()[:, None]
        )
        separation = t["rv_" + suffix] - t["rv2_" + suffix]
        both &= orbital * separation.to_numpy()[:, None] > 0
        t["pred_offset_" + suffix] = orbital[:, 0]
    t["phase_agree"] = both[:, 0]
    t["phase_null"] = both.mean(axis=1)
    t["gamma_diff"] = t.velocity_center - t.center_of_mass_velocity
    t["consistent"] = t.phase_agree & (t.gamma_diff.abs() < 5)
    distribution = np.array([1.0])
    for p in t.phase_null:
        distribution = np.convolve(distribution, [1 - p, p])
    return distribution[t.phase_agree.sum() :].sum()


def summary(name, sample, null=np.nan):
    out = dict(
        sample=name,
        n=len(sample),
        max_f=sample.mf.max(),
        median_period=sample.period.median(),
    )
    for k in [0, 1, 2, 3, 4]:
        out[f"flag_{k}"] = (ratio(sample, k) < 1).sum()
    out["miss_3"] = out["n"] - out["flag_3"]
    if "phase_agree" in sample:
        out.update(
            phase_agree=sample.phase_agree.sum(),
            expected_random_phase=sample.phase_null.sum(),
            p_random_phase=null,
            gamma_within_5=(sample.gamma_diff.abs() < 5).sum(),
            consistent=sample.consistent.sum(),
            consistent_miss_3=(sample.consistent & (sample.r3 >= 1)).sum(),
        )
    return out


def write(frame, name):
    frame.to_csv(HERE / name, index=False, float_format="%.10g")


def main():
    files = [
        "parents.csv",
        "prior.csv",
        "apo1_match.csv",
        "apoa_match.csv",
        "physics.py",
    ]
    parent, high, dr16, dr17 = [pd.read_csv(DATA / f) for f in files[:4]]
    for t in (parent, high):
        assert t.source_id.is_unique
        t["mf"] = fmass(t)
        t["r"] = ratio(t)
        t["r3"] = ratio(t, 3)
    assert not set(parent.source_id) & set(high.source_id)
    assert (high.flag_k3 == (high.r3 < 1)).all()
    ids = dr16[dr16.SBn == 2].source_id.unique()
    sb2 = parent[parent.source_id.isin(ids)]
    results = [summary("DR16_catalog_SB2", sb2)]
    rows = []
    for dr, visits in ((16, dr16), (17, dr17)):
        for additive in [True, False]:
            sample = select_spectra(visits, dr, additive).merge(
                parent, on="source_id", validate="1:1"
            )
            p = phase_control(sample)
            method = "sum" if additive else "quadrature"
            label = f"DR{dr}_reversals_{method}"
            results.append(summary(label, sample, p))
            cols = [
                "source_id",
                "ID",
                "mjd_a",
                "mjd_b",
                "rv_a",
                "rv_b",
                "rv2_a",
                "rv2_b",
                "e_RVel1_a",
                "e_RVel1_b",
                "e_RVel2_a",
                "e_RVel2_b",
                "contrast_a",
                "contrast_b",
                "z_min",
                "q",
                "velocity_center",
                "gamma_diff",
                "period",
                "mf",
                "pred_offset_a",
                "pred_offset_b",
                "phase_agree",
                "phase_null",
                "consistent",
                "r",
                "r3",
            ]
            rows.append(sample[cols].assign(sample=label))
    all_pairs = pd.concat(rows)
    write(all_pairs, "reversals.csv")
    results.append(summary("high_mass_context_only", high))
    stats = pd.DataFrame(results)
    write(stats, "summary.csv")
    print(stats.to_string(index=False))
    primary = all_pairs[all_pairs["sample"] == "DR16_reversals_sum"]
    witness = primary[(primary.r >= 1) & primary.consistent]
    print("Nominal R >= 1", witness[["source_id", "ID", "r", "q", "gamma_diff"]])
    visits = dr16[dr16.source_id.isin(witness.source_id)].merge(parent, on="source_id")
    visits["predicted_primary"] = proj(visits).ravel()
    write(
        visits[
            [
                "source_id",
                "ID",
                "mjd",
                "rv",
                "e_RVel1",
                "rv2",
                "e_RVel2",
                "center_of_mass_velocity",
                "predicted_primary",
                "semi_amplitude_primary",
                "semi_amplitude_primary_error",
                "period",
                "r",
                "r3",
            ]
        ].sort_values(["source_id", "mjd"]),
        "witnesses.csv",
    )
    strict17 = all_pairs[all_pairs["sample"] == "DR17_reversals_sum"]
    print("Overlapping IDs", len(set(primary.source_id) & set(strict17.source_id)))
    print(
        "DR17 smallest peak contrast",
        min(strict17.contrast_a.min(), strict17.contrast_b.min()),
    )
    high["r3_corrected"] = ratio(high, 3, correct=True)
    high["flag_corrected"] = high.r3_corrected < 1
    high["class_label"] = high.phot_variable_best_class.fillna("unclassified")
    high["changed"] = high.flag_corrected != high.flag_k3
    strata = (
        high.groupby("class_label")
        .agg(
            n=("source_id", "size"),
            flagged=("flag_k3", "sum"),
            flagged_corrected=("flag_corrected", "sum"),
            changed=("changed", "sum"),
            med_period=("period", "median"),
            med_parallax=("nplx", "median"),
        )
        .reset_index()
    )
    print(strata.to_string(index=False))
    write(strata, "high_mass_context.csv")
    write(
        high.loc[
            high.changed,
            [
                "source_id",
                "class_label",
                "period",
                "mf",
                "nplx",
                "tentative_parallax_bias",
                "r3",
                "r3_corrected",
                "flag_k3",
                "flag_corrected",
            ],
        ],
        "parallax_switches.csv",
    )


if __name__ == "__main__":
    main()
