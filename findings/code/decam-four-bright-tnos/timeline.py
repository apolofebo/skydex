"""Create the record-length graphic from the DECam crops and midpoint tables."""

from PIL import Image, ImageDraw, ImageFont
import numpy as np, pandas as pd
from pathlib import Path
from scipy.ndimage import gaussian_filter
import os

os.chdir(Path(__file__).resolve().parent)
s = pd.read_csv("summary.csv").set_index("name")
q = pd.read_csv("arc.csv")
V = pd.read_csv("stamps.csv", header=None, index_col=0)
scale = 2
page = Image.new("RGB", (800 * scale, 800 * scale), "#080f20")
d = ImageDraw.Draw(page)
cold = "#81e4ff"
gold = "#ffd36b"
white = "#f0f7ff"
soft = "#aac0dc"


def label(x, y, t, size, ink=white, b=False, anchor="lt"):
    face = "DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf"
    d.text(
        (x * scale, y * scale),
        t,
        font=ImageFont.truetype(face, scale * size),
        fill=ink,
        anchor=anchor,
    )


def line(x, y, u, v, c, w=1):
    d.line(tuple(int(scale * z) for z in (x, y, u, v)), fill=c, width=w * scale)


def dot(x, y, r, c):
    d.ellipse(tuple(int(scale * z) for z in (x - r, y - r, x + r, y + r)), fill=c)


label(32, 27, "Before Rubin recorded them", 40, b=True)
label(33, 87, "25 earlier dates in DECam images", 23, gold, True)
dot(540, 99, 6, cold)
label(555, 87, "Rubin positions", 23, cold, True)


def pos(t):
    return 238 + (t - 56658) / (61406 - 56658) * 516


def crop(k, x, y):
    im = V.loc[k].values.reshape(41, 41)
    im = gaussian_filter(im, 0.82)
    v = im - np.median(im)
    z = np.clip(np.arcsinh((v / (np.median(abs(v)) * 1.4826) + 1.1) / 2.4) / 2.3, 0, 1)
    cols = np.array(
        [[5, 10, 25], [20, 45, 86], [76, 173, 207], [213, 243, 248], [255, 244, 218]]
    )
    pic = np.stack([np.interp(z, np.linspace(0, 1, 5), col) for col in cols.T], axis=-1)
    img = Image.fromarray(np.uint8(pic)).resize((125 * scale, 125 * scale), 3)
    page.paste(img, (x * scale, y * scale))
    for a in [0, 90, 180, 270]:
        d.arc(
            tuple(u * scale for u in (x + 41, y + 41, x + 84, y + 84)),
            a + 24,
            a + 66,
            fill=gold,
            width=2 * scale,
        )


for j, n in enumerate(["2026HT28", "2026DC93", "2025MB349", "2025NY190"]):
    y = 132 + j * 147
    r = s.loc[n]
    t = q[q.name == n]
    early = t[t.site == "W84"]
    crop(early.key.iloc[0], 34, y)
    label(195, y + 5, n[:4] + " " + n[4:], 30, b=True)
    label(
        759,
        y + 8,
        f"{r.original_days:.0f} days   →   {r.years:.2f} years",
        23,
        white,
        True,
        "rt",
    )
    line(pos(56658), y + 70, pos(61406), y + 70, "#374b65", 3)
    for yr in range(2014, 2027, 2):
        x = pos(pd.Timestamp(f"{yr}-01-01").to_julian_date() - 2400000.5)
        line(x, y + 62, x, y + 78, soft)
        label(x, y + 95, str(yr), 16, soft, False, "mt")
    for t0 in t.itertuples():
        dot(pos(t0.mjd), y + 70, 7, gold if t0.site == "W84" else cold)
    if j < 3:
        line(29, y + 136, 771, y + 136, "#253854")
line(30, 723, 771, 723, "#314560")
label(
    34,
    742,
    "First DECam image at left   ·   Years assume the proposed links hold",
    19,
    soft,
)
page.resize((800, 800), 1).save("records.webp", quality=91, method=6)
