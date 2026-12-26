"""Two real DECam exposures on a common tangent grid. The reticle follows the orbit."""

from pathlib import Path
import numpy as np, pandas as pd, os, sys
from scipy.ndimage import gaussian_filter, map_coordinates

root = Path(__file__).resolve().parent
ep = (root / "D12065.mpc.txt").exists()
os.chdir(root if ep else root / "2016GA369")
keys = (
    ["c4d_130203_063206", "c4d_130204_065610"]
    if ep
    else ["c4d_180511_004536", "c4d_180512_000623"]
)
q = (
    pd.read_csv("images.csv")
    .merge(pd.read_csv("outcomes.csv"), on="key")
    .set_index("key")
    .loc[keys]
    .reset_index()
)
mid = q[["ra", "dec"]].mean().values
s = np.array([3600 * np.cos(np.deg2rad(mid[1])), 3600])
pred = (q[["ra", "dec"]].values - mid) * s
obs = (q[["ra_fit", "dec_fit"]].values - mid) * s


def extract(cache):
    from frames import fetch, mad

    for j, r in enumerate(q.itertuples()):
        im, w, fw = fetch(r, cache)
        a = np.arange(105, -106, -1) * 0.36
        x, y = np.meshgrid(a, a)
        points = w.all_world2pix(mid + np.c_[x.ravel(), y.ravel()] / s, 0) + [
            r.shiftx,
            r.shifty,
        ]
        a = map_coordinates(im, points.T[::-1], order=1, cval=np.nan).reshape(211, 211)
        a = (a - np.nanmedian(a)) / mad(a)
        np.savetxt("field%d.csv" % j, a, delimiter=",", fmt="%.3f")


def images():
    return [np.loadtxt("field%d.csv" % j, delimiter=",") for j in [0, 1]]


def report():
    print(
        "Movie",
        keys,
        "predicted, measured displacement",
        np.linalg.norm(pred[1] - pred[0]),
        np.linalg.norm(obs[1] - obs[0]),
    )
    for i, im in enumerate(images()):
        sm = gaussian_filter(im, 1.3) - gaussian_filter(im, 5.0)
        z = (sm - np.nanmedian(sm)) / (
            1.4826 * np.nanmedian(abs(sm - np.nanmedian(sm)))
        )
        print(
            "Exposure",
            i,
            "filtered intensity at first and second prediction",
            map_coordinates(z, (105 - pred / 0.36).T[::-1], order=1),
        )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        extract(Path(sys.argv[1]))
    report()
