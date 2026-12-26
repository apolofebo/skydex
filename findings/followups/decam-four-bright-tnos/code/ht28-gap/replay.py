"""Offline check of both-end predictions, the image comparisons and the controls."""

import sys, os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
from orbittest import *


def controls():
    t = pd.read_csv("translations.csv")
    here = (t.east == 0) & (t.north == 0)
    ii = np.flatnonzero(here)[0]
    reports = []
    for group in (
        ["D190603"],
        ["D190609"],
        ["D210716"],
        ["D191010"],
        ["P55407"],
        ["P56088"],
        ["P56092"],
        ["D190603", "D190609", "D210716"],
        ["P56088", "P56092"],
    ):
        src = np.stack([t[k + "_source"] for k in group])
        ref = np.stack([t[k + "_reference"] for k in group])
        v = src - ref
        valid = np.isfinite(v).all(axis=0) & ~here.values
        quiet = valid & (abs(ref) < 2).all(axis=0)
        avg = v.mean(axis=0)
        above = (v >= v[:, [ii]]).all(axis=0)
        report = [
            "+".join(group),
            src[:, ii].mean(),
            ref[:, ii].mean(),
            avg[ii],
            valid.sum(),
            sum(avg[valid] >= avg[ii]),
            sum(above & valid),
            quiet.sum(),
            sum(avg[quiet] >= avg[ii]),
            sum(above & quiet),
        ]
        reports.append(report)
        if len(group) == 1:
            k = group[0]
            d = pd.read_csv("field_" + k + ".csv")
            center = d[(d.east == 0) & (d.north == 0)].iloc[0]
            np.testing.assert_allclose(
                [center.source, center.reference, center.difference],
                report[1:4],
                atol=1e-4,
            )
            np.testing.assert_allclose(
                center.source - center.reference, center.difference, atol=1e-4
            )
    return pd.DataFrame(
        reports,
        columns="group source reference difference shifts as_high as_high_every_date quiet_shifts as_high_quiet as_high_all_quiet".split(),
    )


def run():
    fit = tables()
    for k, v in fit.items():
        expected = pd.read_csv(k + ".csv")
        for col in v.select_dtypes(include="number"):
            np.testing.assert_allclose(v[col], expected[col], atol=0.0003, rtol=2e-5)
    ph = pd.read_csv("photometry.csv").merge(pd.read_csv("manifest.csv"), on="id")
    acts = ph[ph.point & ph.site.eq("W84")]
    assert set(acts[acts.sn >= 7].group) == {"D190603", "D190609", "D210716"}
    print("Pre-existing orbit at each DECam candidate")
    print(
        acts[["key", "east", "north", "sn", "forced", "width"]]
        .round(4)
        .to_string(index=False)
    )
    f = fit["fits"]
    print(f.iloc[:8, :6].round(5).to_string(index=False))
    for dt in ["2014", "2026", "dropped"]:
        q = f[
            f.experiment.str.startswith("drop") & f.experiment.str.endswith("_to_" + dt)
        ]
        print(
            "One date dropped and predicting",
            dt,
            q.predicted_rms.min(),
            q.predicted_rms.max(),
        )
    p = fit["predictions"]
    pair = p[p.test == "intermediate_tests"].iloc[:2]
    u = axes(pair.ra.to_numpy(), pair.dec.to_numpy())[0]
    print("June 2019 separation in arcsec", 2 * np.arcsin(norm(u[0] - u[1]) / 2) * sec)
    ps = fit["ps1_forecasts"]
    q = ps[ps.fit == "original"]
    assert np.hypot(q.east, q.north).max() < 0.002
    print("Control comparisons")
    result = controls()
    print(result.round(3).to_string(index=False))
    assert result.iloc[-2].as_high_every_date == 0
    print("Motion comparison")
    m = pd.read_csv("motion.csv")
    print(m.groupby(["group", "path"]).difference.mean().round(4).to_string())
    shake = pd.read_csv("jitter.csv")
    if "--jitter" in sys.argv:
        fresh = jitter()
        np.testing.assert_allclose(shake, fresh, atol=0.001)
    print("Perturbed medians and 95th percentiles")
    print(shake.quantile([0.5, 0.95]))
    print("Closest other nominal outer-body records at each group")
    print(pd.read_csv("nearest.csv").groupby("target").rms_arcsec.min())


if __name__ == "__main__":
    run()
