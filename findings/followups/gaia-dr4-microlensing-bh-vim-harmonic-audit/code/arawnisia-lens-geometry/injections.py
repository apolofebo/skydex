"""Inject the exact fluxes and positions of lens and images into real comparison scans."""

from check import *
import profiles


def simulate(path):
    start = Path(path)
    tabs = []
    for i in range(1, 6):
        a = pd.read_csv(start / f"windows_{i}.csv")
        a["star"] = i
        tabs.append(a)
    z = pd.concat(tabs, ignore_index=True)
    arr = z[[f"p{j}" for j in range(12)]].values
    x = profiles.fit(arr)
    ok = (
        (x[:, 0] > 300)
        & (x[:, 0] < 16500)
        & (x[:, 1] >= 3)
        & (x[:, 1] <= 8)
        & (x[:, 2] >= 0.7)
        & (x[:, 2] <= 1.8)
        & (x[:, 4] < 700)
    )
    z, arr, x = z[ok].reset_index(drop=True), arr[ok], x[ok]
    h = pd.merge_asof(
        z.sort_values("t").reset_index(),
        gs[["t", "epoch", "sE", "sN"]],
        on="t",
        direction="nearest",
        tolerance=0.02,
    ).sort_values("index")
    j = h.epoch.notna().values
    h, arr, x = h[j].copy(), arr[j], x[j]
    h[["amp", "x", "v", "bg"]] = x[:, :4]
    h["row"] = 1
    X = profiles.design(h)
    b = profiles.robust(X, x[:, 2])[0]
    ga = geom(h, "theta")
    U = np.arange(12.0) - x[:, 1, None]

    def core(t):
        return x[:, 0, None] / (1 + ((U - t[:, None]) / x[:, 2, None]) ** 2) ** 2

    rows = []
    main = best(data("solutions").query('label=="joint"'))
    move = best(data("moving"))
    for mode, tab in [("lens", main), ("moving", move)]:
        for f in [0.13, 0.35, 0.50, 0.65, 0.89]:
            v = tab.loc[f]
            rr, A, z = obs(ga, v[LC].to_numpy())
            q = f * A / (1 - f + f * A)
            if mode == "lens":
                d = np.sqrt(1 + 4 / rr)
                pos1 = v.theta * z * (1 + d) / 2 / 58.932
                pos2 = v.theta * z * (1 - d) / 2 / 58.932
                w1 = q * (1 + 1 / A) / 2
                w2 = q - w1
            else:
                t, u, _ = ga
                pos1 = (
                    u[:, 0] * (v.x + v.vx * (t - v.t0) / 365.25)
                    + u[:, 1] * (v.y + v.vy * (t - v.t0) / 365.25)
                ) / 58.932
                pos2 = pos1 * 0
                w1 = q
                w2 = q * 0
            m = w1 * pos1 + w2 * pos2
            k = (w1 * pos1**2 + w2 * pos2**2 - m * m) * 1.25
            for sign in [-1, 1]:
                im = (
                    arr
                    - core(0 * m)
                    + (1 - q[:, None]) * core(-sign * m)
                    + w1[:, None] * core(sign * (pos1 - m))
                    + w2[:, None] * core(sign * (pos2 - m))
                )
                fit = profiles.fit(im)
                gg = h.copy()
                gg[["amp", "x", "v", "bg"]] = fit[:, :4]
                gg["change"] = fit[:, 2] - x[:, 2] - (profiles.design(gg) - X) @ b
                gg["ideal"] = k
                for s, h0 in gg.groupby("star"):
                    re = h0.groupby("epoch")[["change", "ideal"]].mean()
                    re = re[h0.groupby("epoch").size() >= 4]
                    st = gs.set_index("epoch").join(re).dropna()
                    D = basis(st, st.net.values)
                    rows.append(
                        [mode, f, s, sign, len(st), *(D @ st.change.values), *(D @ st.ideal.values)]
                    )
    return pd.DataFrame(rows, columns="mode fs star sign n real0 realS realC calc0 calcS calcC".split())
