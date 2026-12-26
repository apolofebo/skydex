"""Show the six original DECam fields, and the measured effect of adding them."""

import os
from pathlib import Path
import numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
import matplotlib.pyplot as plt
from io import BytesIO

here = Path(__file__).resolve().parent
os.chdir(here)
dest = (
    here.parents[1] / "assets" / here.name
    if here.name == "dc93-neptune"
    else here / "fig"
)
dest.mkdir(parents=True, exist_ok=True)
fg = "#f2f6ff"
blue = "#6be1d7"
gold = "#ffcc7b"
bg = "#081322"
grey = "#b0c0d5"
d = pd.read_csv("arc.csv").query("name=='2026DC93' and site=='W84'").sort_values("mjd")
v = pd.read_csv("fields.csv", header=None, index_col=0)
frames = []
for r in d.itertuples():
    g = gaussian_filter(v.loc[r.key].values.reshape(41, 41), 0.82)
    g -= np.median(g)
    a = np.arcsinh((g / (np.median(np.abs(g)) * 1.4826) + 1.1) / 2.4) / 2.3
    colors = np.array(
        [[5, 10, 25], [20, 45, 86], [76, 173, 207], [213, 243, 248], [255, 244, 218]]
    )
    pixels = np.stack(
        [np.interp(a, np.linspace(0, 1, 5), c) for c in colors.T], axis=-1
    )
    im = Image.fromarray(pixels.astype("uint8")).resize(
        (1024, 1024), Image.Resampling.BICUBIC
    )
    p = ImageDraw.Draw(im)
    for ang in range(0, 360, 90):
        for rad, w, c in [(130, 12, bg), (127, 6, gold)]:
            p.arc(
                (512 - rad, 512 - rad, 512 + rad, 512 + rad),
                ang + 18,
                ang + 72,
                c,
                width=w,
            )
    p.text(
        (512, 835),
        pd.Timestamp(r.date).strftime("%d %b %Y") + "  ·  " + r.band,
        font=ImageFont.truetype("DejaVuSans-Bold.ttf", 39),
        anchor="mm",
        stroke_width=4,
        stroke_fill=bg,
        fill=fg,
    )
    frames.append(im.resize((512, 512), Image.Resampling.LANCZOS))
for q in [90, 85, 80, 74, 68, 62]:
    path = dest / "fields.webp"
    frames[0].save(
        path,
        save_all=True,
        append_images=frames[1:],
        duration=1450,
        quality=q,
        loop=0,
        method=6,
    )
    if path.stat().st_size < 148000:
        break
assert path.stat().st_size < 148000
plt.rcParams.update(
    {
        "font.size": 12,
        "text.color": fg,
        "axes.labelcolor": grey,
        "xtick.color": grey,
        "ytick.color": grey,
        "axes.edgecolor": "#405773",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.facecolor": bg,
        "axes.facecolor": bg,
    }
)
f = plt.figure(figsize=(10.4, 8.0))


def text(x, y, s, c=fg, size=12, b=False):
    f.text(x, y, s, color=c, size=size, weight="bold" if b else "normal", va="center")


text(0.065, 0.94, "Four Neptune orbits for one of 2026 DC93?", size=21, b=True)
text(
    0.065,
    0.879,
    "The 4:1 angle stays bounded when the six earlier positions are included.",
    grey,
    13,
)
dat = pd.read_csv("series_0.5_3_1000000.csv")
import sim

d = dat[(dat.name == "2026DC93") & dat["mode"].isin(["MPC_only", "joint"])]
t, a, phi = sim.integrate(d.iloc[:, :10], 0.5, 120000, 25)
ax = f.add_axes([0.108, 0.533, 0.84, 0.22])
for j, label in enumerate(["16 Rubin positions", "Rubin + six DECam positions"]):
    p = np.degrees(phi[:, j]) % 360
    p[1:][abs(np.diff(p)) > 180] = np.nan
    c = [gold, blue][j]
    ax.plot(t / 1000, p, c=c, lw=[1.15, 2][j])
    text([0.11, 0.505][j], 0.802, label, c, 13, True)
ax.set(
    xlim=(0, 120),
    ylim=(0, 360),
    yticks=[0, 90, 180, 270, 360],
    yticklabels=["0°", "90°", "180°", "270°", "360°"],
    xlabel="Thousands of years after 2026",
)
ax.grid(axis="y", color=grey, alpha=0.12)
text(0.064, 0.386, "Sensitivity to small position errors", size=16, b=True)
text(
    0.066,
    0.332,
    "Each dot is one fit over a million simulated years. Filled dots stay within one turn.",
    grey,
    12,
)
dr = pd.read_csv("series_0.5_64_500000.csv")
for i, key in enumerate(["X05", "both"]):
    group = dr[dr.name == key].sort_values("a0")
    y = [0.251, 0.17][i]
    c = [gold, blue][i]
    text(0.066, y, ["Rubin", "Both"][i], c, 13, True)
    text(0.17, y, str(group.confined.sum()) + " / 64", fg, 13, True)
    ax = f.add_axes([0.30, y - 0.031, 0.65, 0.062])
    ax.set(xlim=(-0.6, 31.6), ylim=(-0.65, 1.65))
    ax.axis("off")
    k = np.arange(len(group))
    ax.scatter(
        k % 32, 1 - k // 32, s=50, ec=c, fc=np.where(group.confined, c, bg), lw=1
    )
text(
    0.066,
    0.069,
    "The test assumes the proposed DECam identifications are correct.",
    grey,
    12,
)
buf = BytesIO()
f.savefig(buf, format="png", dpi=115)
plt.close(f)
Image.open(buf).convert("RGB").save(dest / "resonance.webp", quality=91, method=6)
