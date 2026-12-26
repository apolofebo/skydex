"""Replay all aggregate results from the supplied measurements, without a network."""

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment, minimize_scalar

D = Path(__file__).resolve().parent
C, NU = 299792.458, 1420.40575177


def fit(x, y):
    """Median regression with free intercept. Profile the convex L1 loss."""

    def score(slope):
        z = y - slope * x
        return np.abs(z - np.median(z)).sum()

    r = minimize_scalar(
        score, bounds=(-10, 10), method="bounded", options={"xatol": 1e-7}
    )
    assert r.success and abs(r.x) < 9.99
    return r.x, np.median(y - r.x * x)


def slopes(t, name, n=0):
    x = np.log1p(t.Vhelio.values / C)
    y = np.log((t.W_50 / t.W50).values)
    w = np.log((t.W_20 / t.W20).values)
    s, a = fit(x, y)
    p, b = fit(x, w)
    out = dict(
        sample=name, count=len(t), slope50=s, intercept50=a, slope20=p, intercept20=b
    )
    if n:
        code = (t.ra // 15) * 12 + (t.dec + 90) // 15
        sectors = [np.flatnonzero(code == k) for k in sorted(code.unique())]
        out.update(cells=len(sectors))
        rng = np.random.default_rng(24181)
        trials = []
        for _ in range(n):
            j = np.concatenate(
                [sectors[i] for i in rng.integers(0, len(sectors), len(sectors))]
            )
            trials.append([fit(x[j], v[j])[0] for v in [y, w]])
        (out["lo50"], out["lo20"]), (out["hi50"], out["hi20"]) = np.percentile(
            trials, [2.5, 97.5], axis=0
        )
    return out


def matched(t):
    """Pair the two velocity tails without reusing rows. Distances use neither residual."""
    low = t[t.Vhelio < 6000].reset_index(drop=True)
    high = t[t.Vhelio >= 10000].reset_index(drop=True)
    keys = ["W50", "SNR", "snr"]
    x, y = high[keys].to_numpy(), low[keys].to_numpy()
    diff = abs(np.log(x[:, None, :] / y[None, :, :])) / np.log([1.15, 1.25, 1.25])
    cost = np.sum(diff**2, axis=2)
    cost[np.max(diff, axis=2) > 1 + 1e-10] = 1e6
    i, j = linear_sum_assignment(cost)
    ok = cost[i, j] < 1e6
    h = high.iloc[i[ok]].reset_index(drop=True)
    l = low.iloc[j[ok]].reset_index(drop=True)
    a = np.log((1 + h.Vhelio / C) / (1 + l.Vhelio / C))
    r = np.log((h.W_50 / h.W50) / (l.W_50 / l.W50))
    return pd.DataFrame(
        dict(
            low_id=l.AGCNr,
            high_id=h.AGCNr,
            log_delta=a,
            ratio=np.exp(r),
            mapped=np.exp(r + 2 * a),
        )
    )


def bins(t):
    rows = []
    for lo, hi in [
        (0, 3000),
        (3000, 6000),
        (6000, 9000),
        (9000, 12000),
        (12000, 15000),
        (15000, 18000),
        (0, 18000),
        (10000, 18000),
    ]:
        b = t[(t.Vhelio > lo) & (t.Vhelio <= hi)]
        if lo == 10000:
            b = t[t.Vhelio >= lo]
        u = b.W_50 / b.W50
        f = (1 + b.Vhelio / C) ** 2
        l, m, h = np.quantile(u, [0.16, 0.5, 0.84])
        rows.append(
            dict(
                low=lo,
                high=hi,
                count=len(b),
                median_cz=b.Vhelio.median(),
                p16=l,
                median=m,
                p84=h,
                mapped=np.median(u * f),
                median20=np.median(b.W_20 / b.W20),
                mapped20=np.median(b.W_20 * f / b.W20),
            )
        )
    return pd.DataFrame(rows)


def contrast(t):
    """Test direct agreement, one power and the observed radio-to-optical mapping."""
    out = []
    for label, g in [("all", t), ("far", t[t.Vhelio >= 10000])]:
        for k in [0, 1, 2]:
            scale = (1 + g.Vhelio / C) ** k
            dw = g.W_50 * scale - g.W50
            sig = np.hypot(g.W_50_err * scale, g.sigW)
            row = dict(
                group=label,
                count=len(g),
                power=k,
                med_abs_kms=np.median(abs(dw)),
                med_abs_log=np.median(abs(np.log(g.W_50 * scale / g.W50))),
                above3=(abs(dw) > 3 * sig).sum(),
                above2=(abs(dw) > 2 * sig).sum(),
                mapped_closer=(
                    abs(g.W_50 * (1 + g.Vhelio / C) ** 2 - g.W50) < abs(dw)
                ).sum(),
            )
            if k == 2:
                row.pop("mapped_closer")
            out.append(row)
    return pd.DataFrame(out)


def spectra(t):
    a = pd.read_csv(D / "edges.csv")
    assert len(a) == 160 and max(a.channel_check) < 0.003
    rows = []
    for suffix in ["_double", "_level45", "_level55", ""]:
        g = a.dropna(subset=["blue" + suffix, "red" + suffix]).merge(
            t, on="AGCNr", validate="one_to_one"
        )
        if not suffix:
            assert len(g) == 132
        # Optical velocity increases as frequency falls. Widths from the same two frequencies.
        g["radio"] = (g["blue" + suffix] - g["red" + suffix]) * C / NU
        g["optical"] = (1 / g["red" + suffix] - 1 / g["blue" + suffix]) * NU * C
        for group, s in [
            ("near", g[g.Vhelio < 6000]),
            ("far", g[g.Vhelio >= 10000]),
            ("all", g),
        ]:
            for name, key in [("Arecibo", "W50"), ("FAST", "W_50")]:
                o, r = abs(s[key] - s.optical), abs(s[key] - s.radio)
                rows.append(
                    dict(
                        method=suffix[1:] or "primary",
                        group=group,
                        catalog=name,
                        count=len(s),
                        radio_closer=(r < o).sum(),
                        optical_closer=(o < r).sum(),
                        med_abs_radio=r.median(),
                        med_abs_optical=o.median(),
                    )
                )
    print("Spectral exclusions", a.status.value_counts().to_dict())
    j = g[g.Vhelio >= 10000].sort_values("SNR").iloc[-1]
    print(
        "Highest Arecibo S/N retained in far group",
        j[
            [
                "AGCNr",
                "fashi_id",
                "Vhelio",
                "W50",
                "W_50",
                "SNR",
                "blue",
                "red",
                "radio",
                "optical",
            ]
        ].to_dict(),
    )
    assert j.AGCNr == 5632
    return pd.DataFrame(rows)


def run(write):
    t = pd.read_csv(D / "dr2.csv")
    t1 = pd.read_csv(D / "dr1.csv")
    assert len(t) == t.AGCNr.nunique() == t.fashi_id.nunique() == 2393
    assert len(t1) == 353
    assert t.Vhelio.min() > 0 and t.Vhelio.max() <= 18000
    for p in [t, t1]:
        assert (
            (p.SNR > 15)
            & (p.snr > 15)
            & (p.W50 > 200)
            & (10 * p.sigW < p.W50)
            & (p.sep < 60)
            & (abs(p.v_opt - p.Vhelio) < 50)
        ).all()
    row = [slopes(t, "main", 1000)]
    for key, subset in [
        ("DR1", t1),
        ("exact", t[t.sep == 0]),
        ("distinct", t[t.sep > 0]),
        ("south", t[t.dec <= 20]),
        ("north", t[t.dec > 20]),
        ("broad", t[t.W50 > 300]),
        ("narrower", t[t.W50 <= 300]),
        ("strong", t[t.SNR > 25]),
        ("moderate", t[t.SNR <= 25]),
        ("close", t[(t.sep < 30) & (abs(t.v_opt - t.Vhelio) < 20)]),
        ("no_extreme", t[t.W_20 <= 5 * t.W_50]),
    ]:
        row.append(slopes(subset, key))
    idx = matched(t)
    print(
        "Tail pairs",
        len(idx),
        "median ratio and mapped ratio",
        idx.ratio.median(),
        idx.mapped.median(),
        "lower at distance",
        (idx.ratio < 1).sum(),
    )
    for name, table in [
        ("slopes", pd.DataFrame(row)),
        ("bins", bins(t)),
        ("contrast", contrast(t)),
        ("spectra", spectra(t)),
        ("matched", idx),
    ]:
        target = D / (name + ".csv")
        if name != "matched":
            print(table.to_string(index=False))
        if write:
            table.to_csv(target, index=False)
        else:
            pd.testing.assert_frame_equal(
                table, pd.read_csv(target), atol=1e-5, rtol=1e-7
            )
    print("Tables generated" if write else "All tables verified")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    run(ap.parse_args().write)
