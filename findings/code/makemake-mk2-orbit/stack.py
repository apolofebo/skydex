from pathlib import Path
import numpy as np, pandas as pd
from scipy.ndimage import gaussian_filter as blur, shift
import os

p = Path("work")
B = 87
Y, X = np.mgrid[-B : B + 1, -B : B + 1]
R = np.hypot(X, Y)


def reduce(name, planted=None):
    h = np.load(name)
    a = {k: h[k].item() for k in h.files if k not in ("im", "dq")}
    x, y = a["x"], a["y"]
    pred_x = 255 if a["id"].startswith("ifmc") else 300
    if abs(x - pred_x) > 46 or abs(y - 255) > 48:
        iy, ix = np.unravel_index(
            blur(h["im"][207:303, pred_x - 46 : pred_x + 46], 2).argmax(), (96, 92)
        )
        x, y = ix + pred_x - 46, iy + 207
        a.update(x=x, y=y)
    im = h["im"][y - B : y + B + 1, x - B : x + B + 1].astype(float)
    if planted is not None:
        im += planted
    im -= np.median(im)
    fx = fy = 0
    for _ in range(16):
        w = np.exp(-((X - fx) ** 2 + (Y - fy) ** 2) / (2 * 2.5**2)) * im
        fx, fy = np.sum(w * X) / w.sum(), np.sum(w * Y) / w.sum()
    u = shift(im, (-fy, -fx), order=3)
    a.update(fx=fx, fy=fy, flux=u[R < 8].sum(), visit=a["id"][:6])
    return a, u / a["flux"] * 1e6


if __name__ == "__main__":
    pairs = [reduce(p / (k + ".npz")) for k in sorted(pd.read_csv("exposures.csv").id)]
    tab = pd.DataFrame([a for a, u in pairs])
    idx = tab.mjd.argsort().values
    cube = np.array([pairs[i][1] for i in idx])
    tab = tab.iloc[idx].reset_index(drop=True)
    tab.to_csv("exposures.csv", index=False)
    print(
        tab.groupby("visit").agg(
            {"flux": ["median", "min", "max"], "mjd": "mean", "id": "size"}
        )
    )
    np.save(p / "cube.npy", cube)
