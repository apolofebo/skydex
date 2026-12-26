"""Matched-filter contrast along leave-date-out paths and local translations."""

from pathlib import Path
import numpy as np, pandas as pd


def rebuild():
    from pixels import project, scores, map_coordinates

    d = pd.read_csv("photometry.csv")
    d = d[d.use].merge(pd.read_csv("omissions.csv"), on=["name", "key", "date"])
    axis = np.arange(-10, 11) * 1.8
    A = np.array([(a, b) for a in axis for b in axis if np.hypot(a, b) > 3.5])
    A = np.vstack([[0, 0], A])
    tab = pd.DataFrame(A, columns=["east", "north"])
    view = []
    keys = []
    for r in d.itertuples(index=False):
        p = Path("ht28/ht28_cache" if r.date == "2014-04-20" else "measures") / (
            r.file + ".npz"
        )
        z = np.load(p)
        im = z["stamp"]
        tpl = z["tpl"]
        center = im.shape[0] // 2
        origin = np.array([r.east + r.omit_e, r.north + r.omit_n])
        uv = project(r, origin + A) + center
        arr, _ = scores(im, uv, tpl, np.zeros_like(im))
        tab[r.key] = arr
        y, x = np.mgrid[-20:21, -20:21]
        uv = project(r, origin + 0.263 * np.c_[-x.ravel(), -y.ravel()]) + center
        crop = map_coordinates(np.nan_to_num(im), uv[:, ::-1].T, order=1).reshape(
            x.shape
        )
        view.append(crop.ravel())
        keys.append(r.key)
    tab.to_csv("translated.csv", index=False, float_format="%.7g")
    pd.DataFrame(view, index=keys).to_csv(
        "stamps.csv", header=False, float_format="%.5g"
    )


def replay():
    tab = pd.read_csv("translated.csv")
    q = pd.read_csv("photometry.csv")
    for name, d in q[q.use].groupby("name"):
        t = tab.loc[:, d.key]
        center = t.iloc[1:].median()
        scale = (t.iloc[1:] - center).abs().median() * 1.4826
        val = (t - center) / scale
        per = val.T.set_axis(d.date).groupby(level=0).median().T
        common = per.dropna().median(axis=1)
        assert np.isfinite(common.loc[0])
        print(
            name,
            "nights",
            len(per.columns),
            "median",
            round(common.loc[0], 2),
            "shifts as strong",
            sum(common.iloc[1:] >= common.loc[0]),
            "of",
            len(common) - 1,
            "weakest night",
            round(per.loc[0].min(), 2),
        )
        print(per.loc[0].round(2).to_dict())


if __name__ == "__main__":
    rebuild()
    replay()
