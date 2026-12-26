"""Offline refit and verification of the geometry, colour and independent imaging checks."""

from search import *


def data(key):
    return pd.read_csv(ROOT / (key + ".csv"))


def best(t):
    return t.loc[t.groupby("fs").score.idxmin()].sort_values("fs").set_index("fs")


def separation(r, mode, epochs=None):
    """Bright lens or moving blend minus source in mas. The direction is signed."""
    ep = data("epochs") if epochs is None else epochs
    dt = ep.t.to_numpy() - r.t0
    if mode == "lens":
        P = np.hypot(r.pn, r.pe)
        m = np.array([r.pe, r.pn]) / P
        return r.theta * (
            (dt / r.te)[:, None] * m + r.u0 * np.array([-m[1], m[0]]) + ep[["sE", "sN"]].to_numpy() * P
        )
    return -(np.array([r.x, r.y]) + dt[:, None] / 365.25 * np.array([r.vx, r.vy]))


def prediction(t, u):
    rows = []
    for kind, m in [("lens", t), ("moving", u)]:
        for f, r in m.iterrows():
            for year, (e, n) in zip(data("epochs").year, separation(r, kind)):
                rows.append([kind, f, year, e, n, np.hypot(e, n)])
    return pd.DataFrame(rows, columns=["model", "fs", "year", "east", "north", "separation"])


def colours(p):
    y = p[["g_mag", "bp_mag", "rp_mag"]].values
    bg = np.median(y[p.t_gaia_d.values < 3324.76], axis=0)
    F = 10 ** (0.4 * (bg - y))
    X = np.c_[np.ones(len(y)), F[:, 0] - 1]
    lines = np.array([robust(X, F[:, j])[0] for j in [1, 2]])
    return bg, lines[:, 1] / lines[:, 0]


def contrast(bg, ratio, f):
    return bg[1] - bg[2] - 2.5 * np.log10((1 - f * ratio[..., 0]) / (1 - f * ratio[..., 1]))


def spectral(t):
    p = data("colours").dropna()
    bg, ratio = colours(p)
    groups = (p.t_gaia_d.diff() > 3).cumsum()
    jack = np.array([colours(p[groups != grp])[1] for grp in groups.unique()])
    field = data("field")
    rows = []
    for f, r in t.iterrows():
        pl = r.ps + r.theta * np.hypot(r.pn, r.pe)
        gl = bg[0] - 2.5 * np.log10(1 - f)
        cl = contrast(bg, ratio, f) if max(f * ratio) < 1 else np.nan
        with np.errstate(invalid="ignore"):
            z = contrast(bg, jack, f)
        comp = field[(abs(field.parallax - pl) < 0.10) & (abs(field.phot_g_mean_mag - gl) < 0.4)]
        rows.append(
            [
                f,
                pl,
                gl,
                cl,
                np.nanmin(z) if np.isfinite(z).any() else np.nan,
                np.nanmax(z) if np.isfinite(z).any() else np.nan,
                np.isfinite(z).sum(),
                len(comp),
                *np.percentile(comp.bp_rp, [10, 50, 90]),
                (comp.bp_rp <= cl).sum() if np.isfinite(cl) else np.nan,
            ]
        )
    return pd.DataFrame(
        rows,
        columns=[
            "fs",
            "parallax",
            "G",
            "colour",
            "jack_min",
            "jack_max",
            "finite",
            "n",
            "p10",
            "p50",
            "p90",
            "bluer",
        ],
    )


def sloan():
    z = data("sloan")
    x = z[z.key == "Bg"].set_index("j")
    q = z[z.key == "Bi"].set_index("j")
    x = x.loc[x.index.intersection(q.index)].copy()
    q = q.loc[x.index]
    X = np.c_[np.ones(len(x)), x.x / 1000, x.y / 1000, x.bp_rp - 2.2]
    ok = (x.rms.values < 0.08) & (q.rms.values < 0.08) & (x.index != 0)
    y = x[["e", "n"]].to_numpy() - q[["e", "n"]].to_numpy()
    diff = np.zeros_like(y)
    for i in np.flatnonzero(ok | (x.index == 0)):
        use = ok.copy()
        use[i] = False
        for j in [0, 1]:
            diff[i, j] = y[i, j] - X[i] @ robust(X[use], y[use, j])[0]
    return diff[x.index == 0][0], diff[ok]


def extra_tests(t, u):
    # Independent infrared amplitudes from previously published NEOWISE groups.
    wise = data("wise")
    ref = wise[abs(wise.t - PEAK) > 300].groupby("star")[["w1", "w2"]].median()
    rows = []
    for label, tab in [("lens", t), ("moving", u)]:
        for f, r in tab.iterrows():
            for event in (3421, 3585):
                q = wise[abs(wise.t - event) < 20].copy()
                o = q[q.star == 0]
                c = q[q.star != 0]
                amp = curve(coords(o), r[LC].to_numpy())[0][0]
                cap = 2.5 * np.log10(amp)
                for band in ["w1", "w2"]:
                    gain = ref.loc[0, band] - o[band].iloc[0]
                    change = c.star.map(ref[band]) - c[band]
                    frac = (10 ** (0.4 * gain) - 1) / (amp - 1)
                    rows.append(
                        [
                            label,
                            f,
                            event,
                            band,
                            gain,
                            cap,
                            frac,
                            gain - cap,
                            len(c),
                            change.max(),
                            (change > gain - cap).sum(),
                        ]
                    )
    return pd.DataFrame(
        rows,
        columns="model fs event band observed max_gain inferred_fraction excess controls max_control above_excess".split(),
    )


def colour_variants():
    p = data("colours").dropna()
    x = pd.merge_asof(
        p.sort_values("t_gaia_d"),
        a.sort_values("t"),
        left_on="t_gaia_d",
        right_on="t",
        tolerance=0.05,
        direction="nearest",
    )
    variants = dict(
        full=p,
        omit_bright_outlier=p[p.bp_mag > 16],
        avoid_neighbour=x[(x.bp_mag > 16) & (abs(np.cos(np.deg2rad(x.psi - 118))) < 0.9)],
        decline=p[(p.t_gaia_d < 3325) | (p.t_gaia_d > PEAK)],
        rise=p[p.t_gaia_d < PEAK],
        daily=p.groupby(np.floor(p.t_gaia_d)).median(),
    )
    rows = []
    for key, y in variants.items():
        b, c = colours(y)
        rows.append([key, len(y), *c, *[contrast(b, c, f) for f in [0.13, 0.50, 0.89]]])
    return pd.DataFrame(rows, columns="sample n blue red f13 f50 f89".split())


def verify(write=False):
    table = data("solutions")
    blind = best(table[table.label == "blind"])
    joint = best(table[table.label == "joint"])
    other = best(data("moving"))
    assert len(joint) == len(other) == len(blind) == len(GRID)
    for r in table.itertuples():
        p = np.array([getattr(r, j) for j in ALL])
        m = evaluate(p, r.fs, sw=1 if r.label == "joint" else 0)
        np.testing.assert_allclose(m @ m, r.score, atol=0.002)
    for f, r in other.iterrows():
        p = r[EXTRA].to_numpy()
        m = alternative(p, f)
        np.testing.assert_allclose(m @ m, r.score, atol=0.002)
    for f in [0.13, 0.50, 0.89]:
        r = joint.loc[f]
        _, q = solver(r[ALL].to_numpy(), f)
        np.testing.assert_allclose(q[7], r.score, atol=0.005)
    print("Scans, calibration stars, extra stars", len(gs), len(v0), data("width_controls").holdout.sum())
    print("Observed width coefficients in thousandths of a sample", np.round(1000 * Y, 3))
    cal = data("calibration")
    gain = 2 * cal.constant / (0.11 * 0.89 * (cal.sep / 58.932) ** 2)
    print("Median injection gains", gain.groupby([cal.kind, cal.sep]).median().round(4).to_dict())
    print("Scores and predicted mean width changes in thousandths of a sample")
    print(
        pd.DataFrame(
            dict(
                no_width=blind.score,
                first_prediction=blind.B0,
                joint=joint.score,
                final_prediction=joint.B0,
                moving=other.score,
            )
        ).round(3)
    )
    t = data("stress").pivot(index="label", columns="fs", values="score")
    print("Within-test score differences from 50%")
    print(t.sub(t[0.5], axis=0).round(2))
    z = prediction(joint, other)
    w = spectral(joint)
    ir = extra_tests(joint, other)
    variants = colour_variants()
    print("Independent infrared post-peak test")
    print(
        ir[(ir.model == "lens") & (ir.band == "w1") & (ir.event == 3585) & ir.fs.isin([0.13, 0.5, 0.89])]
        .round(4)
        .to_string(index=False)
    )
    print(variants.round(4).to_string(index=False))
    for name, df in [("predictions", z), ("spectral", w), ("infrared", ir), ("colour_variants", variants)]:
        if write:
            df.to_csv(ROOT / (name + ".csv"), index=False)
        np.testing.assert_allclose(
            df.select_dtypes("number"), data(name).select_dtypes("number"), atol=1.0e-5
        )
    print("Predicted relative positions in mas")
    print(z[z.fs.isin([0.13, 0.5]) & z.year.isin([2003.71663, 2026.98, 2030.5])].round(2))
    print("Local field comparison")
    print(w[w.fs.isin([0.13, 0.35, 0.5, 0.65, 0.89])].round(4).to_string(index=False))
    p = data("colours").dropna()
    bg, r = colours(p)
    print("Complete colours and flux ratios", len(p), bg, r)
    print("Source colour", bg[1] - bg[2] - 2.5 * np.log10(r[0] / r[1]))
    xy, ref = sloan()
    print(
        "SDSS g minus i, number of controls, robust scatter in mas",
        xy,
        len(ref),
        1.4826 * np.median(abs(ref), axis=0),
    )
    for model, r in [("lens", joint.loc[0.50]), ("moving", other.loc[0.13])]:
        print(model, "approximate g minus i in mas", separation(r, model)[0] * (r.fi - r.fg))
    q = data("exact_injections")
    gain = q.real0 / q.calc0
    assert len(q) == 100 and gain.min() > 0.91 and gain.max() < 1.08
    print("Exact component injection ratio", gain.min(), gain.max())
    j = data("deletions")
    print("Deletions", len(j), "that change sign", (j.difference < 0).sum())
    r = joint.loc[0.5]
    print("Conditional mass for a bright lens at 50%", r.theta / (8.144 * np.hypot(r.pn, r.pe)))
    pub = data("published")
    q = data("refits")
    assert len(q) == 8
    for row in q.itertuples():
        f = 1 / (1 + pub[pub.solution == row.ratio_from].blend_over_source.iloc[0])
        p = np.array([getattr(row, j) for j in ALL])
        y = evaluate(p, f, sw=int(row.label == "joint"))
        np.testing.assert_allclose([row.fs, row.score], [f, y @ y], atol=0.002)
    print("Refits at both published ratios")
    print(best(q[q.label == "joint"])[["score", "B0", "sep", "blend_colour"]])
    print("Checks passed")


if __name__ == "__main__":
    import sys

    verify("--write" in sys.argv)
