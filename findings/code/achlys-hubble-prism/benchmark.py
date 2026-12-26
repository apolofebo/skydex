from prism import *
from pathlib import Path
import pandas as pd


def dframes():
    a = pd.concat([pd.read_csv("controls.csv"), d[d.id.str.startswith("j")]])
    rows = []
    for name, g in a.groupby("target"):
        name = {"Achlys": "2003AZ84", "Quaoar": "QUAOAR"}.get(name, name)
        xys = []
        sets = []
        values = []
        for _, r in g.iterrows():
            w, x, y, s, f = load(r)
            xys.append([x, y])
            sets.append(w)
        x, y = np.mean(xys, 0)
        z = np.array(sets)
        keep = abs(z[0] - z[1]) <= np.maximum(
            8 * np.sqrt(2 * 50 + np.maximum(0, z.sum(0))),
            0.25 * np.maximum(0, z.mean(0)),
        )
        v = np.where(keep, z.mean(0), z.min(0))
        v = np.minimum(v, 1.1 * v[R < 2].max())
        c = map_coordinates(v, [Y + 32 + y, X + 32 + x], order=3)
        flux = c[R < 4].sum()
        rows.append((name, list(g.id), x, y, flux, c / flux, z / flux, keep))
    return rows


def fit(r, models, pos, mode="prism", exclude=None, inject=0):
    k, keys, x, y, f, c, z, keep = r
    template = np.median(
        [a[5] for a in models if a[0] != k and a[0] != exclude], axis=0
    )
    dx, dy = pos
    pred = map_coordinates(template, [Y + 32 - y, X + 32 - x], order=3)
    temp = map_coordinates(template, [Y + 32 - y - dy, X + 32 - x - dx], order=3)
    xx = X - x - dx
    yy = Y - y - dy
    if mode == "prism":
        m = (xx >= -7) & (xx <= 12) & (abs(yy) < 3.9)
        w1 = np.vstack([np.ones(m.sum()), xx[m], yy[m]]).T
    else:
        m = np.hypot(xx, yy) < 3.8
        w1 = np.vstack([np.ones(m.sum()), xx[m], yy[m]]).T
    a = np.c_[temp[m], w1]
    b = (z[:, m] - pred[m] + inject * temp[m]).T
    res = []
    for j in range(2):
        v = b[:, j]
        use = keep[m].copy()
        for i in range(3):
            beta = np.linalg.lstsq(a[use], v[use], rcond=None)[0]
            u = v - a @ beta
            use &= abs(u) < 4 * 1.4826 * np.median(abs(u[use]))
        res.append(beta[0])
    return np.array(res)


def summary():
    groups = {"prism": frames(), "direct": dframes()}
    sel = []
    mine = []
    jack = []
    for target, key, sep, pa in [
        ("2003AZ84", "j9fs07", 0.22, 321),
        ("QUAOAR", "j9fs02", 0.35, 110),
    ]:
        v = offset(d[d.visit == key].iloc[0], sep, pa)
        for channel, L in groups.items():
            for a in L:
                joint = fit(a, L, v, channel)
                sel.append([target, channel, a[0], *joint, joint.min(), joint.mean()])
                if a[0] != target:
                    continue
                for skip in [l[0] for l in L if l[0] != target]:
                    jack.append([target, channel, skip, *fit(a, L, v, channel, skip)])
                for deg in range(0, 360, 3):
                    axis = offset(d[d.visit == key].iloc[0], sep, (pa + deg) % 360)
                    if abs(axis[1]) < 6.5:
                        continue
                    val = fit(a, L, axis, channel)
                    mine.append(
                        [
                            target,
                            channel,
                            deg,
                            (pa + deg) % 360,
                            *axis,
                            *val,
                            val.min(),
                            val.mean(),
                        ]
                    )
    cols = "flux1 flux2 lesser mean".split()
    q = pd.DataFrame(sel, columns=["target", "channel", "field"] + cols)
    s = pd.DataFrame(
        mine, columns=["target", "channel", "rotation", "pa", "dx", "dy"] + cols
    )
    j = pd.DataFrame(jack, columns=["target", "channel", "excluded", "flux1", "flux2"])
    for filename, tab in [("fixed", q), ("rings", s), ("omit", j)]:
        tab.to_csv(filename + ".csv", index=False, float_format="%.9g")
    for (n, k), g in q.groupby(["target", "channel"]):
        print(
            n,
            k,
            g.sort_values("lesser", ascending=False)
            .head(3)
            .round(5)
            .to_string(index=False),
        )
        z = s[(s.target == n) & (s.channel == k)]
        print("peak", z.loc[z.lesser.idxmax(), ["pa", "flux1", "flux2"]].to_dict())
        for col in ["flux1", "flux2", "lesser", "mean"]:
            ctrl = z[(z.rotation >= 30) & (z.rotation <= 330)]
            val = z.iloc[0][col]
            print(
                col,
                round(val, 5),
                "exceed",
                sum(ctrl[col] >= val),
                "of",
                len(ctrl),
                "max",
                round(ctrl[col].max(), 5),
            )
        h = j[(j.target == n) & (j.channel == k)]
        print("jackknife", h[["flux1", "flux2"]].agg(["min", "max"]).round(5))


if __name__ == "__main__":
    summary()
