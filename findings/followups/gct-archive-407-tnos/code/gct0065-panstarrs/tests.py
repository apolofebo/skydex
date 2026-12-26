"""Compare the fixed path, translated paths and night-preserving randomized controls."""

import numpy as np, pandas as pd


def evaluate(d, S, L):
    d = d[d.status == "usable"].copy()
    n = d.shortname
    h = S.set_index("file").loc[n]
    h.insert(0, "on", d.on.to_numpy())
    l = L.set_index("file").loc[n]
    assert list(l) == list(h)
    h.index = l.index = d.date.values
    days = d.groupby("date")[["on", "w84", "aperture"]].median()
    cases = []

    def calc(a, label):
        a = a.groupby(level=0).median().dropna(how="all")
        central = a.on.dropna()
        b = a.iloc[:, 1:]
        k = b.notna().sum() >= 0.8 * len(central)
        rank = b.loc[:, k].median().dropna()
        val = central.median()
        rng = np.random.default_rng(261226)
        draws = np.median(
            np.stack(
                [
                    rng.choice(v[np.isfinite(v)], 20000)
                    for v in b.loc[central.index].values
                ]
            ),
            axis=0,
        )
        cases.append(
            [
                label,
                len(central),
                sum(central > 0),
                val,
                len(rank),
                sum(rank >= val),
                rank.max(),
                sum(draws >= val),
            ]
        )

    calc(h, "all")
    for cut in [3, 2]:
        a = h.where(l < cut)
        # Keep the full calendar for spatial controls so the same cut is applied at each location.
        calc(a, "background below " + str(cut))
        calc(a[a.index < "2012"], "early clean " + str(cut))
        calc(a[a.index >= "2012"], "late clean " + str(cut))
    calc(h[d["filter"].values != "y"], "griz")
    calc(h[d["filter"].values == "y"], "y alone")
    for yy in sorted(set(d.date.str[:4])):
        calc(h[~h.index.str.startswith(yy)], "omit " + yy)
        calc(h[h.index.str.startswith(yy)], yy)
    return (
        pd.DataFrame(
            cases,
            columns="sample nights positive score eligible as_high maximum random_above".split(),
        ),
        days,
    )


if __name__ == "__main__":
    t, d = evaluate(
        *[pd.read_csv(k + ".csv") for k in ["pan", "control", "background"]]
    )
    print(t.round(4).to_string(index=False))
    print(d.median())
    t.to_csv("summary.csv", index=False)
