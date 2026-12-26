import numpy as np, pandas as pd
from scipy.ndimage import map_coordinates
from scipy.signal import fftconvolve
from pathlib import Path
from pixels import project, mad


def read(r):
    f = np.load(Path("det", r.file + ".npz"))
    return f["stamp"], f["tpl"]


def image(r, center, rad=72):
    s, t = read(r)
    h = s.shape[0] // 2
    s = np.where(np.isfinite(s), s, np.nanmedian(s))
    shift = (
        np.array(
            [
                (center.pred_ra - r.pred_ra) * np.cos(np.deg2rad(r.pred_dec)),
                center.pred_dec - r.pred_dec,
            ]
        )
        * 3600
    )
    y, x = np.mgrid[-rad : rad + 1, -rad : rad + 1]
    m = project(r, np.c_[-x.flatten(), -y.flatten()] * 0.263 + shift) + h
    a = map_coordinates(s, m[:, ::-1].T, order=3, mode="nearest").reshape(y.shape)
    yy, xx = np.mgrid[-10:11, -10:11]
    v = project(r, np.c_[-xx.flatten(), -yy.flatten()] * 0.263)
    v -= project(r, np.array([[0.0, 0.0]]))[0]
    u = map_coordinates(t, (v + 10)[:, ::-1].T, order=3).reshape(21, 21)
    return a - np.nanmedian(a), u / u.sum(), shift


def compare(a, b, rad=72):
    s, t, sh = image(a, a, rad)
    l, v, h = image(b, a, rad)
    m = fftconvolve(s, v, mode="same")
    n = fftconvolve(l, t, mode="same")
    sel = np.s_[15:-15, 15:-15]
    p = m[sel].ravel()
    q = n[sel].ravel()
    k = np.isfinite(p + q)
    for j in range(4):
        scale, offset = np.polyfit(q[k], p[k], 1)
        u = p - scale * q - offset
        k = abs(u) < 4 * mad(u)
    delta = m - scale * n - offset
    tpl = fftconvolve(t, v, mode="same")
    # predicted signed flux difference with unit total signal in each exposure
    y, x = np.mgrid[-10:11, -10:11]
    pat = tpl - map_coordinates(
        tpl, [y + 10 - h[1] / 0.263, x + 10 - h[0] / 0.263], order=3
    )
    pat -= pat.mean()

    def field(p):
        c = fftconvolve(delta, p[::-1, ::-1], mode="same") / (p * p).sum()
        ij = (
            np.array(
                [
                    (ii, jj)
                    for ii in range(-7, 8)
                    for jj in range(-7, 8)
                    if np.hypot(ii, jj) > 1.8
                ]
            )
            * 7
            + rad
        )
        w = c[ij[:, 0], ij[:, 1]]
        f = c[rad, rad]
        return [f, (f - np.median(w)) / mad(w), (w >= f).sum(), len(w)]

    u = field(pat)
    T = field(tpl - tpl.mean())
    print(
        a.key,
        b.key,
        "shift",
        h.round(3),
        "scale",
        round(scale, 3),
        "motion",
        np.round(u, 2),
        "first",
        np.round(T, 2),
        flush=True,
    )
    np.savez(
        "pair" + a.key[:10] + ".npz",
        delta=delta,
        pattern=pat,
        first=m,
        second=n,
        tpl=tpl,
        scale=scale,
        shift=h,
    )
    return [a.file, b.file, *h, scale, *u]


if __name__ == "__main__":
    d = pd.read_csv("complete.csv")
    rec = []
    for day in ["2021-07-27", "2022-09-03", "2014-06-28", "2019-08-08", "2017-05-17"]:
        r = list(d[d.date == day].sort_values("mjd").itertuples(index=False))
        if len(r) > 1:
            rec.append(compare(r[0], r[-1]))
    pd.DataFrame(
        rec,
        columns=[
            "file1",
            "file2",
            "east",
            "north",
            "scale",
            "flux",
            "score",
            "beaten",
            "controls",
        ],
    ).to_csv("diff.csv", index=False)
