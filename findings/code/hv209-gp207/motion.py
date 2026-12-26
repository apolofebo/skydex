"""One field, fixed stars. The first and last predictions set the common 26.26 arcsecond window."""

from pathlib import Path
import sys
import numpy as np, pandas as pd
from scipy.ndimage import map_coordinates, gaussian_filter


def frames():
    x = pd.read_csv("images.csv").merge(pd.read_csv("outcomes.csv"), on="key")
    g = (
        x[x.key.str.startswith("c4d_210516")]
        .sort_values("mjd")
        .copy()
        .reset_index(drop=True)
    )
    center = g.loc[[0, len(g) - 1], ["ra", "dec"]].mean().values
    s = np.array([3600 * np.cos(np.radians(center[1])), 3600.0])
    pred = (g[["ra", "dec"]].values - center) * s
    obs = (g[["ra_fit", "dec_fit"]].values - center) * s
    return g, center, s, pred, obs


def cutouts(cache):
    from frames import fetch, mad

    g, mid, s, pred, obs = frames()
    x, y = np.meshgrid(np.arange(50, -51, -1) * 0.26, np.arange(50, -51, -1) * 0.26)
    p = mid + np.c_[x.ravel(), y.ravel()] / s
    pix = {}
    for r in g.itertuples():
        a, w, _ = fetch(r, cache)
        pts = w.all_world2pix(p, 0) + [r.shiftx, r.shifty]
        lo = np.floor(pts.min(axis=0)).astype(int) - 2
        d = a[lo[1] : lo[1] + 155, lo[0] : lo[0] + 155].astype(float)
        v = map_coordinates(d, (pts - lo).T[::-1], order=1)
        pix[r.key] = (v - np.nanmedian(v)) / mad(v)
    for i in range(0, len(g), 6):
        pd.DataFrame({k: pix[k] for k in list(pix)[i : i + 6]}).to_csv(
            f"field_{i//6}.csv", index=False, float_format="%.3f"
        )


def maps():
    g, center, s, pred, obs = frames()
    data = pd.concat(
        [pd.read_csv(p) for p in sorted(Path(".").glob("field_*.csv"))], axis=1
    )
    assert list(data) == g.key.to_list()
    return data.values.T.reshape(-1, 101, 101)


def run():
    g, center, s, pred, obs = frames()
    t = (g.mjd.to_numpy() - g.mjd.iloc[0]) * 24
    print("DEEP", len(g), "frames across", round(t[-1], 5), "hours")
    for label, x in [("pred", pred), ("measured", obs)]:
        print(
            label,
            "endpoints",
            np.round(x[-1] - x[0], 4),
            "distance",
            np.linalg.norm(x[-1] - x[0]),
            "slope",
            np.polyfit(t, x, 1)[0],
        )
    print(
        "Measured around mean, RMS radius",
        np.mean(((obs - obs.mean(0)) ** 2).sum(1)) ** 0.5,
    )
    print(
        "Measured around path, RMS radius", np.mean(((obs - pred) ** 2).sum(1)) ** 0.5
    )
    img = maps()
    # Auxiliary filter on saved cutouts. The full-frame estimates in offsets.csv are primary.
    smooth = np.stack(
        [
            gaussian_filter(a, f / 2.355) - gaussian_filter(a, 3 * f / 2.355)
            for a, f in zip(img, g.fw)
        ]
    )

    def get(pos):
        return np.array(
            [
                map_coordinates(a, ((50 - p / 0.26)[::-1])[:, None], order=1)[0]
                for a, p in zip(smooth, pos)
            ]
        )

    for label, p in [
        ("track", pred),
        ("fixed central point", pred * 0),
        ("reverse", -pred),
    ]:
        v = get(p)
        print(label, "positive", np.sum(v > 0), "median", np.median(v))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        cutouts(Path(sys.argv[1]))
    run()
