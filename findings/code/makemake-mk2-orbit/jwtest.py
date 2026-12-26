import numpy as np, pandas as pd, os, warnings
from scipy.ndimage import map_coordinates, gaussian_filter
from pathlib import Path

p = Path("work")
warnings.filterwarnings("ignore")
res = []
for j, r in pd.read_csv("jwforecast.csv").iterrows():
    h = np.load(p / f"jw{j}.npz")
    im, w = h["im"], h["w"]
    y, x = im.shape[1:]
    y0, x0 = np.mgrid[:y, :x]
    bands = [(w.min(), w.max()), (w.min(), w.mean()), (w.mean(), w.max())]
    for lo, hi in bands:
        d = im[(w > lo) & (w < hi)]
        cen = np.nanmedian(d, axis=0)
        q = np.nan_to_num(cen, nan=0.0)
        py, px = np.unravel_index(gaussian_filter(q, 0.8).argmax(), q.shape)
        for m in range(8):
            weights = np.exp(
                -((y0 - py) ** 2 + (x0 - px) ** 2) / (2 * 1.2**2)
            ) * np.maximum(q, 0.0)
            px = (weights * x0).sum() / weights.sum()
            py = (weights * y0).sum() / weights.sum()
        rad = np.hypot(r.east, r.north) / 100
        angles = np.arange(24) * np.pi / 12 + np.arctan2(r.north, -r.east)
        cir = map_coordinates(
            q, [py + rad * np.sin(angles), px + rad * np.cos(angles)], order=1
        )
        rel = cir[0] - np.median(cir[2:-1])
        mad = np.median(abs(cir[2:-1] - np.median(cir[2:-1]))) * 1.48
        res.append(
            dict(
                visit=j,
                w1=lo,
                w2=hi,
                x=px,
                y=py,
                sep=rad,
                excess=rel,
                mad=mad,
                robust=rel / mad,
                rank=1 + sum(cir[1:] > cir[0]),
            )
        )
t = pd.DataFrame(res)
t.to_csv("webb.csv", index=False)
print(t.round(2).to_string())
