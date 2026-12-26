"""Blink two deep W84 exposures. Plot independent early and late PS1 stacks."""

from pathlib import Path
import os, io
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
import pandas as pd, numpy as np
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
os.chdir(root)
assets = root.parents[1] / "assets" / root.name
cyan = "#89e3eb"
gold = "#ffca73"
dim = "#acc0d7"
light = "#f2f6ff"
night = "#080f20"


def palette(x, levels):
    colors = np.array(
        [
            [3, 8, 20],
            [11, 23, 45],
            [23, 45, 76],
            [57, 111, 149],
            [126, 193, 205],
            [252, 225, 180],
            [255, 254, 237],
        ]
    )
    return np.dstack([np.interp(x, levels, q) for q in colors.T]).astype("uint8")


def font(size, b=True):
    return ImageFont.truetype("DejaVuSans" + ("-Bold" if b else "") + ".ttf", size)


def tile(q):
    x = gaussian_filter(q, 0.68)
    x -= np.nanmedian(x)
    x /= 1.4826 * np.nanmedian(abs(x))
    # Symmetric 97 by 73 crop of a fixed sky field, retaining its original center.
    pixels = palette(x, [-3, -1, 0, 2, 5, 9, 18])[:, 10:-10]
    return Image.fromarray(pixels).resize((1552, 1168), Image.Resampling.BICUBIC)


d = pd.read_csv("photometry.csv")
pair = pd.read_csv("pair.csv").set_index("file")
frames = []
for j, r in enumerate(d.itertuples()):
    b = tile(pair.loc[r.file].to_numpy().reshape(73, 117))
    p = ImageDraw.Draw(b)
    cx = 775.5 - 16 * (r.ra - d.ra.mean()) * np.cos(np.deg2rad(r.dec)) * 3600 / 0.263
    cy = 583.5 - 16 * (r.dec - d.dec.mean()) * 3600 / 0.263
    for a in range(0, 360, 90):
        for radius, w, c in [(84, 12, night), (81, 6, gold)]:
            p.arc(
                [cx - radius, cy - radius, cx + radius, cy + radius],
                a + 17,
                a + 73,
                fill=c,
                width=w,
            )
    p.text(
        (776, 1060),
        ["01:41 UTC", "04:40 UTC"][j],
        font=font(48),
        anchor="mm",
        fill=light,
        stroke_width=5,
        stroke_fill=night,
    )
    frames.append(b.resize((776, 584), Image.Resampling.LANCZOS))
for q in [82, 74, 65, 56, 45, 36]:
    fn = assets / "moving.webp"
    frames[0].save(
        fn,
        save_all=True,
        append_images=frames[1:],
        duration=950,
        loop=0,
        quality=q,
        method=6,
    )
    if fn.stat().st_size < 148000:
        break
print(fn.stat().st_size)
plt.rcParams.update(
    {
        "font.size": 13,
        "text.color": light,
        "axes.labelcolor": dim,
        "xtick.color": dim,
        "ytick.color": dim,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#52657b",
        "axes.facecolor": night,
        "figure.facecolor": night,
    }
)
d = pd.read_csv("pan.csv")
d = d[d.status == "usable"]
l = pd.read_csv("background.csv")
v = (
    pd.concat([pd.read_csv("sky0.csv"), pd.read_csv("sky1.csv")])
    .set_index("file")
    .loc[d.shortname]
)
v.index = d.date.values
v = v[l.on.values < 3]
f = plt.figure(figsize=(12, 8.5))
f.text(
    0.05,
    0.932,
    "Pan-STARRS1    /    Before the first reported position",
    size=22,
    weight="bold",
)
f.text(
    0.05,
    0.88,
    "Two independent time intervals show light near the same predicted path.",
    size=15,
    color=dim,
)
for j, (title, q) in enumerate(
    [
        ("2010–11", v[v.index < "2012"]),
        ("2012–14", v[v.index >= "2012"]),
        ("All clean nights", v),
    ]
):
    a = f.add_axes([0.06 + 0.31 * j, 0.447, 0.26, 0.37])
    m = q.groupby(level=0).median().median().values.reshape(41, 41)
    a.imshow(
        palette(m, [-1, -0.48, -0.05, 0.36, 0.68, 1.12, 1.65]), interpolation="bicubic"
    )
    for side in [-1, 1]:
        a.plot([20 + side * 4, 20 + side * 7], [20, 20], color=gold, lw=2)
        a.plot([20, 20], [20 + side * 4, 20 + side * 7], color=gold, lw=2)
    a.axis("off")
    a.set_title(
        title + "   /   " + str(len(set(q.index))) + " nights",
        weight="bold",
        size=13,
        pad=9,
    )
a = f.add_axes([0.092, 0.14, 0.839, 0.222])
u = d.groupby("date").on.median()
clean = v.groupby(level=0).median().index
x = np.arange(len(u))
a.bar(
    x, u, width=0.7, color=[cyan if val in clean else gold for val in u.index], zorder=3
)
a.axhline(0, color=dim, lw=1)
a.grid(axis="y", alpha=0.2)
a.set(ylim=(-1, 3.5), xlim=(-0.7, 23.7))
a.set_title(
    "Signal at the prediction on each of 24 nights", loc="left", weight="bold", pad=10
)
a.set_ylabel("Local scatter units")
a.set_xticks(
    [np.mean(x[u.index.str.startswith(str(y))]) for y in range(2010, 2015)],
    range(2010, 2015),
)
f.text(0.09, 0.042, "Blue   /   Retained in the stacks", color=cyan, size=13)
f.text(0.52, 0.042, "Gold   /   Bright optical background", color=gold, size=13)
buf = io.BytesIO()
f.savefig(buf, format="png", dpi=110)
Image.open(buf).convert("RGB").save(assets / "checks.webp", quality=85, method=6)
