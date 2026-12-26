"""Statistics for the frozen motion maps. Every score uses the local spatial scatter."""

import numpy as np, pandas as pd
from compact import read
from scipy.ndimage import map_coordinates, spline_filter
from scipy.optimize import minimize, least_squares
from pathlib import Path

s = 0.263


def mad(y):
    return 1.4826 * np.median(np.abs(y - np.median(y)))


def coord(y):
    n = len(y) // 2
    return tuple(-t * s for t in np.mgrid[-n : n + 1, -n : n + 1][::-1])


def at(y, a, b, coeff=False):
    a, b = np.broadcast_arrays(a, b)
    x = np.array([b.ravel(), a.ravel()])
    return map_coordinates(y, len(y) // 2 - x / s, order=3, prefilter=not coeff, cval=0.0).reshape(
        a.shape
    )


def maximize(y, start, radius):
    coeff = spline_filter(y)
    bounds = [(v - radius, v + radius) for v in start]
    sol = minimize(lambda p: -float(at(coeff, *p, True)), start, method="L-BFGS-B", bounds=bounds)
    return np.array([*sol.x, -sol.fun])


def shape(y, kern, p):
    u, v = coord(y)
    a = np.hypot(u - p[0], v - p[1]) < 1.75

    def model(t):
        return t[0] * at(kern, (u[a] - p[0]) / t[2], (v[a] - p[1]) / t[2]) + t[1] - y[a]

    r = least_squares(
        model, [p[2], 0, 1.0], bounds=([-np.inf, -np.inf, 0.4], [np.inf, np.inf, 2.0])
    )
    return [*r.x, np.std(r.fun)]


def group(z, tbl, indices, mode="sub"):
    h = tbl[(tbl["mode"] == mode) & tbl.idx.isin(indices)]
    idx = h.idx.values
    val = np.stack([z[mode + str(j)] for j in idx])
    w = h.weight.to_numpy()
    ps = np.average([z[mode + "ps" + str(j)] for j in idx], axis=0, weights=w * w)
    return val, w, ps, idx


def writeorcheck(t, filename, write):
    if write:
        t.to_csv(filename + ".csv", index=False, float_format="%.11g")
    else:
        pd.testing.assert_frame_equal(
            pd.read_csv(filename + ".csv"), t, check_dtype=False, atol=5e-5, rtol=1e-4
        )
    return t


def fitted(z, tbl, write=False):
    rows = []
    for mode in ["sub", "direct"]:
        tests = [
            ("full", range(17)),
            ("early", range(9)),
            ("late", range(9, 17)),
            ("even", range(0, 17, 2)),
            ("odd", range(1, 17, 2)),
        ]
        for i, d in enumerate([range(4), range(5, 9), range(9, 13), range(13, 17)]):
            tests.extend(
                [
                    (f"night{[1,3,4,5][i]}", d),
                    ("omit" + str([1, 3, 4, 5][i]), [j for j in range(17) if j not in d]),
                ]
            )
        for name, indices in tests:
            val, w, ps, idx = group(z, tbl, indices, mode)
            y = np.average(val, axis=0, weights=w)
            clipped = np.average(np.clip(val, -4, 4), axis=0, weights=w)
            a, b = coord(y)
            r = np.hypot(a, b)
            outer = 12 if mode == "sub" else 3.8
            keep = (r > 2.3) & (r < outer)
            cand = r < outer if name == "full" else r < 1.25
            seed = np.unravel_index(np.argmax(np.where(cand, clipped, -np.inf)), r.shape)
            start = np.array([a[seed], b[seed]])
            robust = maximize(clipped, start, 0.33)
            p = maximize(y, robust[:2], 0.48)
            # Applying the same global procedure to every split is an additional check.
            largest = np.unravel_index(np.argmax(np.where(r < outer, clipped, -np.inf)), r.shape)
            data = [mode, name, len(val), *p, *robust, *shape(y, ps, p), a[largest], b[largest]]
            for arr in (y, clipped):
                x = (arr - np.median(arr[keep])) / mad(arr[keep])
                data.extend([float(at(x, 0.405, -0.253)), x[keep].min(), x[keep].max()])
            rows.append(data)
    for i in [17, 22, 25]:
        for mode in ("direct", "sub"):
            y = z[mode + str(i)]
            ps = z[mode + "ps" + str(i)]
            a, b = coord(y)
            r = np.hypot(a, b)
            keep = (r > 2.3) & (r < (4.7 if i == 25 else 12))
            p = maximize(y, [0.0, 0.0], 1.25)
            j = np.unravel_index(
                np.argmax(np.where(r < (4.7 if i == 25 else 12), y, -np.inf)), r.shape
            )
            where = tbl.query("idx==@i").iloc[0]
            row = [mode, "joint" + str(i), where["count"], *p, *p, *shape(y, ps, p), a[j], b[j]]
            row.extend([float(at(y, where.east, where.north)), y[keep].min(), y[keep].max()] * 2)
            rows.append(row)
    t = pd.DataFrame(
        rows,
        columns="mode subset frames east north value robust_e robust_n clipped amplitude bias width scatter gridmax_e gridmax_n at_test low high clipped_test clipped_low clipped_high".split(),
    )
    print(
        t[t["mode"] == "sub"][
            [
                "subset",
                "frames",
                "east",
                "north",
                "width",
                "gridmax_e",
                "gridmax_n",
                "at_test",
                "high",
                "clipped_test",
                "clipped_high",
            ]
        ]
        .round(3)
        .to_string(index=False)
    )
    return writeorcheck(t, "peaks", write)


def controls(z, tbl, write=False):
    val, w, ps, idx = group(z, tbl, range(17))
    pr = pd.read_csv("predictions.csv").iloc[idx]
    a, b = pr[["later_e", "later_n"]].values.T
    t = (pr.mjd.to_numpy() - 56719.2) * 24
    rng = np.random.default_rng(312026)
    out = []
    for label, lo, hi in [("offset", 3, 11.5), ("rate", 0.04, 0.19)]:
        n = 32768
        r = np.sqrt(rng.uniform(lo**2, hi**2, n))
        phi = rng.uniform(0, 2 * np.pi, n)
        offset = np.c_[np.r_[0.0, r * np.cos(phi)], np.r_[0.0, r * np.sin(phi)]]
        obs = np.stack(
            [
                at(y, du + e * offset[:, 0], dv + e * offset[:, 1])
                for y, du, dv, e in zip(val, a, b, t if label == "rate" else np.ones_like(t))
            ]
        )
        for metric, h in [
            ("weighted", np.average(obs, axis=0, weights=w)),
            ("mean", obs.mean(0)),
            ("median", np.median(obs, axis=0)),
            ("positive", (obs > 0).sum(0)),
            ("clip", np.average(np.clip(obs, -4, 4), axis=0, weights=w)),
        ]:
            v = h[1:]
            out.append(
                [label, metric, n, h[0], np.median(v), mad(v), v.min(), v.max(), sum(v >= h[0])]
            )
    d = pd.DataFrame(out, columns="kind statistic n value median mad minimum maximum ge".split())
    print(d.round(4).to_string(index=False))
    return writeorcheck(d, "controls", write)


if __name__ == "__main__":
    z = read()
    tbl = pd.read_csv("measures.csv")
    fitted(z, tbl, True)
    controls(z, tbl, True)
