from benchmark import *


def independent():
    flags = pd.read_csv("flags.csv")
    results = []
    for channel, L in [("prism", frames()), ("direct", dframes())]:
        for target, key, sep, pa in [
            ("2003AZ84", "j9fs07", 0.22, 321),
            ("QUAOAR", "j9fs02", 0.35, 110),
        ]:
            pos = offset(d[d.visit == key].iloc[0], sep, pa)
            for s in L:
                k, keys, _, _, _, _, _, _ = s
                for ident in keys:
                    a = np.loadtxt("pixels/" + ident + ".csv", delimiter=",")
                    a -= np.median(a[R > 23] if channel == "prism" else a[R > 20])
                    x, y, _, _ = center(a)
                    c = map_coordinates(a, [Y + 32 + y, X + 32 + x], order=3)
                    norm = (
                        c[(abs(Y) <= 2) & (X >= -3) & (X <= 9)].sum()
                        if channel == "prism"
                        else c[R < 4].sum()
                    )
                    ok = np.ones_like(c, dtype=bool)
                    g = flags[flags.id == ident]
                    ok[g.row, g.col] = False
                    alt = (k, keys, x, y, norm, c / norm, np.array([a, a]) / norm, ok)
                    p = fit(alt, L, pos, channel)[0]
                    results.append([target, channel, k, ident, x, y, norm, p])
    a = pd.DataFrame(
        results, columns="target channel field id x y flux coefficient".split()
    )
    a.to_csv("singles.csv", index=False, float_format="%.8g")
    for (name, c), g in a.groupby(["target", "channel"]):
        print(
            name,
            c,
            g[g.field == name].coefficient.values,
            "controls",
            g.groupby("field").coefficient.min().sort_values(ascending=False).head(3),
        )


if __name__ == "__main__":
    independent()
