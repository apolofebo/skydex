"""GOODS-S finder chart from public JWST JADES DR2 mosaics. Run with a local cache path."""

from pathlib import Path
import sys
from PIL import Image
import numpy as np
import pandas as pd
from mosaic import read, url
import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt
from scipy.ndimage import gaussian_filter
from fetch import ROOT

cache = Path(sys.argv[1])

out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(".")
out.mkdir(exist_ok=True, parents=True)
sn = pd.read_csv(ROOT / "positions.csv")
arr = []
for row in pd.read_csv(ROOT / "jades.csv").itertuples():
    x, w, sha = read(row.band, cache)
    assert sha == row.pixel_sha256 and url(row.band) == row.url
    assert x.shape == (1024, 1024) and np.isfinite(x).all()
    xy = w.all_world2pix(sn[["SN_RA", "SN_DEC"]].values, 0)
    if arr:
        assert np.max(abs(xy - ref)) < 0.05
    ref = xy
    arr.append(gaussian_filter(x - np.median(x), 1.0))
r, g, b = arr
rgb = np.stack([r, g, b], axis=-1)
color = np.maximum(rgb + 0.001, 0)
v = np.maximum(color.mean(2), 1e-5)
light = np.arcsinh(130 * v) / np.arcsinh(130 * 0.33)
pixels = np.clip((color / v[..., None]) ** 0.76 * light[..., None], 0, 1)
fig = plt.figure(figsize=(5.12, 5.12), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.imshow(pixels, origin="lower", extent=(0, 768, 0, 768))
xy = (xy + 0.5) * 0.75
arcsec = 3600 * np.linalg.norm(w.pixel_scale_matrix[:, 0]) * 1024
ax.axis("off")
for row, (x, y) in zip(sn.itertuples(), xy):
    d = 1 if row.CID == "Aphrodite" else -1
    c = "#ffcf76" if d > 0 else "#6de9fa"
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        ax.plot(
            [x + dx * 14, x + dx * 27], [y + dy * 14, y + dy * 27], color=c, lw=1.35
        )
    ax.plot(
        [x + 20 * d, x + 78 * d, x + 178 * d],
        [y - 20 * d, y - 78 * d, y - 78 * d],
        lw=0.8,
        color=c,
    )
    ax.text(
        x + 80 * d,
        y - 78 * d + 7,
        row.CID,
        ha="left" if d > 0 else "right",
        va="bottom",
        color=c,
        fontsize=11,
        weight="bold",
        bbox=dict(fc="black", ec="none", alpha=0.55, pad=1.5),
    )
ax.plot([37, 37 + 5 * 768 / arcsec], [41, 41], color="white", lw=1.4)
ax.text(37, 54, "5″", fontsize=10, color="white")
ax.set(xlim=(0, 768), ylim=(0, 768))
fig.canvas.draw()
im = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:, :, :3])
im.resize((512, 512), Image.Resampling.LANCZOS).save(
    out / "goods-s.webp", quality=96, method=6
)
