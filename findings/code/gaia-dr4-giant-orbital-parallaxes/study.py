"""A parallax check in distant giant binaries. Run from this directory."""

from pathlib import Path
import numpy as np, pandas as pd
from dynamics import derive, speed, proj
from scipy.stats import spearmanr


def samples():
    g = derive(
        pd.concat([pd.read_csv(f"sample{i}.csv") for i in range(9)], ignore_index=True)
    )
    assert len(g) == 15102 and g.source_id.is_unique and sum(g.pilot) == 2844
    t = g[
        (g.nplx < 0.3)
        & (g.nplx > 5 * g.nplxerr)
        & g.teff.between(3600, 5300)
        & g.suggested.notna()
    ].copy()
    low = t[t.logg < 2]
    a = low[~low.pilot].copy()
    high = t[(t.logg >= 2) & (t.logg < 3) & ~t.pilot]
    assert len(a) == 8101
    return g, a, low, high


def metrics(q, key):
    d = q.delta
    b = q.suggested
    return dict(
        group=key,
        n=len(q),
        shift=d.median(),
        proposal=b.median(),
        residual=(d - b).median(),
        raw_abs=abs(d).median(),
        fixed_abs=abs(d - 60).median(),
        corrected_abs=abs(d - b).median(),
        improved=int(sum(abs(d) > abs(d - b))),
        beats60=int(sum(abs(d - 60) > abs(d - b))),
        mean_gain_over_60=(abs(d - 60) - abs(d - b)).mean(),
        spearman=spearmanr(d, b).statistic,
    )


def blocks(a):
    # Resample occupied HEALPix level 2 tiles with replacement, retaining stars within each tile.
    idx = [y.index.to_numpy() for _, y in a.reset_index(drop=True).groupby("pixel")]
    d = a.delta.values
    b = a.suggested.values
    rng = np.random.default_rng(74129)
    out = []
    for i in range(3000):
        ix = np.concatenate([idx[j] for j in rng.integers(len(idx), size=len(idx))])
        x = d[ix]
        y = b[ix]
        out.append(
            [
                np.median(x),
                np.median(x - y),
                np.mean(abs(x) - abs(x - y)),
                np.mean(abs(x - 60) - abs(x - y)),
            ]
        )
    t = pd.DataFrame(
        np.quantile(out, [0.025, 0.5, 0.975], axis=0),
        columns=["shift", "residual", "gain_over_raw", "gain_over_fixed"],
    )
    t.insert(0, "quantile", [0.025, 0.50, 0.975])
    t.to_csv("blocks.csv", index=False, float_format="%.6f")
    print("HEALPix blocks", len(idx), t.round(3).to_string(index=False))


def scale(a, low, high):
    a[["source_id", "delta", "suggested", "resid"]].to_csv(
        "catalog.csv", index=False, float_format="%.3f"
    )
    report = [
        metrics(a, "validation"),
        metrics(low, "incl_pilot"),
        metrics(high, "higher_gravity"),
        metrics(low[low.pilot], "pilot"),
    ]
    report.append(metrics(a[(a.period < 320) | (a.period > 410)], "exclude_annual"))
    sharp = a[
        (a.semi_major_axis > 15 * a.semi_major_axis_error)
        & (a.semi_amplitude_primary > 15 * a.semi_amplitude_primary_error)
    ]
    report.append(metrics(sharp, "both_snr15"))
    for pix, q in a.groupby("sector"):
        report.append(metrics(q, "sector_" + str(pix)))
        report.append(metrics(a[a.sector != pix], "drop_" + str(pix)))
    for name in ["phot_g_mean_mag", "logg", "suggested", "ecl"]:
        for k, q in a.groupby(pd.qcut(a[name], 6, labels=False)):
            row = metrics(q, name + str(k + 1))
            row.update(lower=q[name].min(), upper=q[name].max())
            report.append(row)
    t = pd.DataFrame(report)
    t.to_csv("scale.csv", index=False, float_format="%.8g")
    print(t.head(6).round(3).to_string(index=False))
    blocks(a)


def fast(g):
    z = g[g.v_raw > 500].copy().sort_values("v_raw", ascending=False)
    assert len(z) == 11
    z["v_corrected"] = speed(z, z.nplx + 0.001 * z.suggested)[0]
    z["v_orbit"] = speed(z, z.orbital)[0]
    z["v_less25"] = speed(z, z.nplx + 0.001 * z.suggested - 0.025)[0]
    z["v_less3err"] = speed(z, z.nplx + 0.001 * z.suggested - 3 * z.nplxerr)[0]
    # Gaia observations are shared with the published orbit. Check timing conventions.
    u = pd.read_csv("gaia.csv")
    u["mjd"] = 55197 + u.obs_time_rv
    t = u.merge(z, on="source_id")
    t["prediction"] = proj(t).ravel()
    t["err"] = abs(t.prediction - t.radial_velocity)
    t["base"] = abs(t.center_of_mass_velocity - t.radial_velocity)
    med = t.groupby("source_id").agg(
        n=("mjd", "size"), mae_Gaia=("err", "median"), mae_constant=("base", "median")
    )
    z = z.merge(med, on="source_id")
    z[
        [
            "source_id",
            "ra",
            "dec",
            "phot_g_mean_mag",
            "nplx",
            "nplxerr",
            "suggested",
            "orbital",
            "delta",
            "resid",
            "v_raw",
            "v_corrected",
            "v_orbit",
            "v_less25",
            "v_less3err",
            "n",
            "mae_Gaia",
            "mae_constant",
        ]
    ].to_csv("speeds.csv", index=False, float_format="%.10g")
    assert (z.v_corrected < 500).all() and (z.v_orbit < 500).all()
    print(
        "Gaia RV check",
        len(t),
        t.err.median(),
        t.base.median(),
        sum(z.mae_Gaia < z.mae_constant),
    )


def infrared(g):
    v = pd.read_csv("visits.csv")
    x = v.query("snr>=20 and vrelerr<2 and vrelerr>0 and abs(vhelio)<900").copy()
    a = x.merge(g, on="source_id")
    a["mjd"] = a.jd - 2400000.5
    a["pred"] = proj(a).ravel()
    a["err"] = abs(a.vhelio - a.pred)
    a["base"] = abs(a.vhelio - a.center_of_mass_velocity)
    # Choose epochs by Gaia prediction alone. Use both velocities with the same zero point.
    q = a.sort_values("pred").groupby("source_id")
    l = q.head(1).sort_values("source_id")
    h = q.tail(1).sort_values("source_id")
    z = l[["source_id", "nplx", "orbital", "suggested", "mjd", "pred", "vhelio"]].copy()
    z["mjd2"] = h.mjd.values
    z["pred2"] = h.pred.values
    z["vhelio2"] = h.vhelio.values
    z["dp"] = z.pred2 - z.pred
    z["dv"] = z.vhelio2 - z.vhelio
    z["ratio"] = z.dv / z.dp
    z["p_infrared"] = (z.orbital / z.ratio).where(z.dp >= 1)
    z["diff"] = 1000 * (z.p_infrared - z.nplx)
    z["residual"] = z["diff"] - z.suggested
    z = z.merge(
        a.groupby("source_id").agg(
            n=("pred", "size"), mae=("err", "median"), constant=("base", "median")
        ),
        on="source_id",
    )
    z.to_csv("infrared.csv", index=False, float_format="%.10g")
    print(
        "SDSS stars and visits",
        len(z),
        len(v),
        len(a),
        a.err.median(),
        a.base.median(),
        sum(z.mae < z.constant),
    )
    for k in [1, 3, 5, 10]:
        b = z[z.dp >= k]
        print(
            "Minimum predicted span",
            k,
            len(b),
            sum(b.ratio > 0),
            b.ratio.median(),
            b["diff"].median(),
            abs(b["diff"]).median(),
            abs(b.residual).median(),
            sum(abs(b["diff"]) > abs(b.residual)),
        )
    assert len(z[z.dp >= 1]) == 109 and (z[z.dp >= 1].dv > 0).all()
    b = z[z.dp >= 5]
    rng = np.random.default_rng(94)
    for label, values in [
        ("Amplitude ratio", b.ratio),
        ("Infrared shift", b["diff"]),
        ("Paired reduction in absolute error", abs(b["diff"]) - abs(b.residual)),
    ]:
        trials = np.median(rng.choice(values.values, size=(10000, len(values))), axis=1)
        print(label, np.median(values), np.quantile(trials, [0.025, 0.975]))
    # Evaluate the same dates at a grid of wrong phases per source. Preserve cadence and model amplitude.
    u = abs(proj(a, np.arange(512) / 512) - a.vhelio.values[:, None])
    b = np.array(
        [np.median(u[j], axis=0) for j in a.groupby("source_id").indices.values()]
    )
    rng = np.random.default_rng(571934)
    null = np.median(
        b[np.arange(len(b)), rng.integers(512, size=(10000, len(b)))], axis=1
    )
    print(
        "Phase control",
        np.median(b[:, 0]),
        np.median(null),
        np.min(null),
        sum(null <= np.median(b[:, 0])),
    )


if __name__ == "__main__":
    g, a, low, high = samples()
    scale(a, low, high)
    fast(g)
    infrared(g)
