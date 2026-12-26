"""Exact remeasurement from arrays, or portable replay from quantized controls."""

from pathlib import Path
import sys
import numpy as np
import pandas as pd


def assemble(cache=None):
    rows = pd.read_csv("responses.csv").query("status=='used'").copy()
    keys = [f"{i}_{k}" for i in rows.id for k in [0, 1]]
    if cache:
        x = np.load(cache / "arrays.npz")
        for i in range(0, len(keys), 20):
            p = pd.DataFrame({k: np.rint(x[k][1:] * 1000) for k in keys[i : i + 20]})
            p.to_csv(
                f"sky_{i//20:02d}.csv", index=False, na_rep="", float_format="%.0f"
            )
        return rows, x
    controls = pd.concat(
        [pd.read_csv(f) for f in sorted(Path(".").glob("sky_*.csv"))], axis=1
    )
    assert list(controls) == keys and len(controls) == 4095
    return rows, {
        key: np.r_[
            rows.loc[rows.id == key[:-2], "z" + key[-1]].iloc[0],
            controls[key].values / 1000,
        ]
        for key in keys
    }


def sample(rows, x, common=False):
    rng = np.random.default_rng(63019)
    sums = []
    for night, g in rows.groupby("night"):
        a = np.stack([[x[f"{i}_{k}"] for i in g.id] for k in [0, 1]])
        good = np.isfinite(a).all(axis=1)
        good[:, 0] = False
        if common:
            good[:] = good.all(axis=0)
        # Identical seed and ranks for each branch. At common positions the offsets match exactly.
        ranks = rng.random(65535) if common else None
        if common:
            take = np.flatnonzero(good[0])
            idx = np.r_[0, take[(len(take) * ranks).astype(int)]]
            sums.append(a[:, :, idx].sum(axis=1))
        else:
            sums.append((a, good))
    if not common:
        contrib = []
        for k in [0, 1]:
            rng = np.random.default_rng(63019)
            contrib.append(
                [
                    a[k][:, np.r_[0, rng.choice(np.where(good[k])[0], size=65535)]].sum(
                        axis=0
                    )
                    for a, good in sums
                ]
            )
        return np.array(contrib)
    return np.stack(sums, axis=1)


def main(cache=None):
    rows, x = assemble(cache)
    p = rows.site == "F51"
    y = p & (rows.band == "y")
    gri = (~p) & (rows.exp >= 60) & rows.band.isin(list("gri"))
    sets = {
        "PS_y": y,
        "SM_gri": gri,
        "PS_ri": p & rows.band.isin(list("ri")),
        "PS_griz": p & ~y,
        "PS_all": p,
        "SM_long": (~p) & (rows.exp >= 60),
        "SM_all": ~p,
        "new_pair": y | gri,
        "all": p | ~p,
    }
    report = []
    for group, sel in sets.items():
        q = rows[sel]
        seq = sample(q, x)
        base = seq.sum(axis=1) / np.sqrt(len(q))
        best = (sample(q, x, True).sum(axis=1) / np.sqrt(len(q))).max(0)
        for k, z in enumerate(base):
            omit = seq[k].sum(0) - seq[k]
            ge = (omit[:, 1:] >= omit[:, 0, None]).sum(axis=1)
            report.append(
                dict(
                    sample=group,
                    orbit=55 + k * 3,
                    images=len(q),
                    dates=len(omit),
                    positive=(seq[k, :, 0] > 0).sum(),
                    score=z[0],
                    ge=(z[1:] >= z[0]).sum(),
                    omit_min=ge.min(),
                    omit_max=ge.max(),
                    best_of_two_ge=(best[1:] >= best[0]).sum(),
                )
            )
    t = pd.DataFrame(report)
    print(t.round(4).to_string(index=False))
    if cache:
        t.to_csv("results.csv", index=False)
    else:
        v = pd.read_csv("results.csv")
        assert t["sample"].equals(v["sample"])
        assert np.allclose(t.score, v.score, atol=1e-6)
        assert (t.iloc[:, 1:5] == v.iloc[:, 1:5]).all().all()
        assert abs(t.iloc[:, 6:] - v.iloc[:, 6:]).max().max() <= 25
        print(
            "Largest rank difference caused by rounding controls",
            abs(t.iloc[:, 6:] - v.iloc[:, 6:]).max().max(),
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
