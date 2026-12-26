from benchmark import *


def adjust(row, meta, both=None):
    a = list(row)
    q = a[-1].copy()
    for key in row[1]:
        f = meta[meta.id == key]
        q[f.row, f.col] = False
    a[-1] = q
    return tuple(a)


def check():
    meta = pd.read_csv("flags.csv")
    z = []
    t = []
    b = []
    for mode, L in [("prism", frames()), ("direct", dframes())]:
        for target, key, sep, pa in [
            ("2003AZ84", "j9fs07", 0.22, 321),
            ("QUAOAR", "j9fs02", 0.35, 110),
        ]:
            row = d[d.visit == key].iloc[0]
            v = offset(row, sep, pa)
            for s in L:
                masked = adjust(s, meta)
                nomask = tuple(list(s)[:-1] + [np.ones_like(s[-1])])
                p0 = fit(s, L, v, mode)
                z.append(
                    [
                        target,
                        mode,
                        s[0],
                        *p0,
                        *fit(masked, L, v, mode),
                        *fit(nomask, L, v, mode),
                    ]
                )
                if s[0] != target:
                    # Donor-level injections use the donor's own measured source image rather than the reference.
                    dx, dy = v
                    synthetic = map_coordinates(
                        s[5], [Y + 32 - s[3] - dy, X + 32 - s[2] - dx], order=3
                    )
                    for ratio in [0.005, 0.01]:
                        u = list(s)
                        u[-2] = u[-2] + ratio * synthetic
                        trial = fit(tuple(u), L, v, mode)
                        t.append(
                            [target, mode, s[0], ratio, *p0, *trial, *(trial - p0)]
                        )
                else:
                    for radius in np.arange(-2, 3) * 0.005 + sep:
                        for pa1 in np.arange(-2, 3) + pa:
                            p = offset(row, radius, pa1)
                            b.append(
                                [
                                    target,
                                    mode,
                                    radius,
                                    pa1,
                                    *fit(s, L, p, mode),
                                    *fit(masked, L, p, mode),
                                ]
                            )
    tables = [
        (
            "sensitivity",
            z,
            "target channel field raw1 raw2 clean1 clean2 unmasked1 unmasked2",
        ),
        (
            "donors",
            t,
            "target channel field added initial1 initial2 recovered1 recovered2 gain1 gain2",
        ),
        ("position", b, "target channel sep pa fit1 fit2 clean1 clean2"),
    ]
    for name, rows, cols in tables:
        q = pd.DataFrame(rows, columns=cols.split())
        q.to_csv(name + ".csv", index=False, float_format="%.9g")
        print(name)
        if name == "sensitivity":
            print(q[q.target == q.field].round(5).to_string(index=False))
            for (target, mode), g in q.groupby(["target", "channel"]):
                ranked = g[["clean1", "clean2"]].min(1)
                print(target, mode, g.field[ranked.idxmax()], round(ranked.max(), 5))
        if name == "donors":
            print(
                q.groupby(["target", "channel", "added"])[["gain1", "gain2"]]
                .median()
                .round(6)
            )
        if name == "position":
            print(
                q.groupby(["target", "channel"])[["fit1", "fit2", "clean1", "clean2"]]
                .agg(["min", "max"])
                .round(5)
                .to_string()
            )


if __name__ == "__main__":
    check()
