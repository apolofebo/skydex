"""Render real, registered sky pixels and the exploratory response maps; no simulated sources."""

from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
from functools import lru_cache
import os

os.chdir(Path(__file__).resolve().parent)
dst = (
    Path("../../assets/dy92-chile-fit")
    if Path("../../assets/dy92-chile-fit").is_dir()
    else Path("art")
)
dst.mkdir(exist_ok=True)
S = 2
navy = "#071423"
cream = "#F0F8FA"
silver = "#A6BDD3"
sky = "#60F2DE"
gold = "#FFBB72"
grid = "#29425A"


def blank():
    global im, d
    im = Image.new("RGB", (720 * S, 720 * S), navy)
    d = ImageDraw.Draw(im, "RGBA")


@lru_cache(None)
def f(size, b):
    return ImageFont.truetype("DejaVuSans" + ("-Bold" if b else "") + ".ttf", size * S)


def text(x, y, msg, size=20, color=cream, b=0, anchor="lm"):
    d.text((x * S, y * S), msg, font=f(size, b), fill=color, anchor=anchor)


def line(x, y, u, v, c=grid, w=1):
    d.line((x * S, y * S, u * S, v * S), fill=c, width=w * S)


def dot(x, y, r, c, ring=0):
    d.ellipse(
        ((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S),
        fill=None if ring else c,
        outline=c,
        width=max(1, S * ring),
    )


def tile():
    return im.resize((720, 720), Image.Resampling.LANCZOS)


def paint(a, x, y, size, lo, hi, colors):
    levels = np.linspace(lo, hi, len(colors))
    rgb = np.stack([np.interp(a, levels, c) for c in np.array(colors).T], axis=-1)
    b = Image.fromarray(rgb.astype("uint8")).resize((size * S, size * S), Image.Resampling.BICUBIC)
    im.paste(b, (x * S, y * S))


def brackets(x, y, r, c=sky):
    for j in [-1, 1]:
        line(x + r * j, y, x + (r + 10) * j, y, c, 2)
        line(x, y + r * j, x, y + (r + 10) * j, c, 2)


pal = [[4, 13, 32], [25, 45, 69], [68, 91, 116], [132, 157, 182], [204, 220, 231], [255, 253, 253]]
signed = [
    [248, 125, 68],
    [186, 91, 55],
    [108, 58, 48],
    [32, 38, 56],
    [14, 25, 44],
    [27, 55, 74],
    [37, 125, 143],
    [74, 226, 209],
    [216, 255, 237],
]
mp = [
    [5, 15, 33],
    [15, 30, 53],
    [31, 57, 83],
    [37, 100, 125],
    [44, 163, 165],
    [109, 232, 205],
    [255, 251, 191],
]
from compact import read, crop
from stacks import at, coord, group, mad

z = read()
m = pd.read_csv("images.csv").iloc[25:29]
dates = pd.to_datetime(m.mjd - 40587, unit="D").dt.strftime("%H:%M").to_list()
p = m[["ra", "dec"]].values
shift = (p - p.mean(0)) * [3600 * np.cos(np.deg2rad(p[:, 1].mean())), 3600]
b = pd.read_csv("benchmark_pixels.csv").values.T.reshape(4, 49, 49)
t = [gaussian_filter(z[f"raw{i}"], 1.4) for i in range(25, 29)]
t = [(a - np.median(a)) / mad(a) for a in t]
b = [gaussian_filter(a, 1.0) for a in b]
light = [
    [3, 11, 25],
    [9, 22, 41],
    [25, 49, 75],
    [53, 89, 113],
    [99, 142, 165],
    [160, 194, 204],
    [216, 233, 231],
    [254, 251, 234],
]


def cross(x, y, r, col):
    for k in [-1, 1]:
        line(x + k * r, y, x + k * (r + 12), y, col, 2)
        line(x, y + k * r, x, y + k * (r + 12), col, 2)


def anim(i):
    blank()
    text(32, 34, "2026 DY92    /    DECam", 19, sky, 1)
    text(686, 34, "8 MARCH 2022", 19, cream, 1, "rm")
    text(31, 85, "Four exposures, 31 minutes", 38, cream, 1)
    text(32, 137, "Moving candidate", 21, sky, 1)
    text(372, 137, "Gaia reference star", 21, silver, 1)
    for j in range(2):
        x = 32 + 338 * j
        y = 164
        size = 318
        if j == 0:
            paint(crop(t[i], 14), x, y, size, -1.65, 5.5, light)
            cx, cy = shift[i]
            cross(
                x + size / 2 - cx * size / (29 * 0.263),
                y + size / 2 - cy * size / (29 * 0.263),
                30,
                sky,
            )
            line(x + 16, y + 291, x + 16 + size / (29 * 0.263), y + 291, cream, 3)
            text(x + 69, y + 291, "1″", 17, cream, 1)
        else:
            paint(crop(b[i], 14), x, y, size, -0.08 * np.max(b[i]), np.max(b[i]), light)
            cross(x + size / 2, y + size / 2, 37, silver)
            text(x + size - 14, y + 291, "G = 19.89", 17, cream, 1, "rm")
    text(32, 514, "After subtracting the fixed sky", 20, cream, 1)
    text(686, 514, "MIDPOINT  /  UTC", 16, silver, 1, "rm")
    for j in range(4):
        a = z[f"difm{j+25}"]
        u, v = coord(a)
        a = at(a, u - shift[j, 0], v - shift[j, 1])
        x = 32 + j * 167
        paint(crop(a, 14)[3:-3, :], x, 541, 153, -4.1, 4.1, signed)
        # Crop vertically without distorting the response image.
        box = im.crop((x * S, 541 * S, (x + 153) * S, 694 * S))
        box = box.resize((153 * S, 121 * S), Image.Resampling.LANCZOS)
        d.rectangle((x * S, 541 * S, (x + 154) * S, 698 * S), fill=navy)
        im.paste(box, (x * S, 541 * S))
        if j == i:
            d.rectangle((x * S, 541 * S, (x + 153) * S, 662 * S), outline=sky, width=2 * S)
        text(x + 76, 688, dates[j], 19, sky if i == j else silver, 1, "mm")
    return tile()


frames = [anim(j) for j in range(4)]
for quality in [88, 82, 74, 66, 60]:
    frames[0].save(
        dst / "motion.webp",
        save_all=True,
        append_images=frames[1:],
        duration=1100,
        loop=0,
        quality=quality,
        method=6,
        minimize_size=True,
    )
    if (dst / "motion.webp").stat().st_size < 147000:
        break

blank()
text(32, 32, "2026 DY92    /    ASTROMETRY", 18, sky, 1)
text(686, 32, "2014 – 2026", 18, silver, 1, "rm")
text(31, 82, "Testing an orbit fitted in Chile", 34, cream, 1)
text(32, 132, "March 2014", 21, cream, 1)
text(371, 132, "March 2022", 21, cream, 1)
tbl = pd.read_csv("measures.csv")
a, w, _, _ = group(z, tbl, range(17))
val = np.average(np.clip(a, -4, 4), axis=0, weights=w)
u, v = coord(val)
r = np.hypot(u, v)
m = (r > 2.3) & (r < 12)
val = (val - np.median(val[m])) / mad(val[m])
for j, a in enumerate([val, z["sub25"]]):
    x = 32 + 338 * j
    k = 318
    u, v = np.meshgrid(np.linspace(3.7, -3.7, k), np.linspace(2.5, -2.5, 215))
    h = at(a, u, v)
    levels = np.linspace(-2.0, 8.0, len(mp))
    pix = np.stack([np.interp(h, levels, c) for c in np.array(mp).T], axis=-1)
    img = Image.fromarray(pix.astype("uint8")).resize((k * S, 215 * S), Image.Resampling.LANCZOS)
    im.paste(img, (x * S, 157 * S))
    text(x + 16, 182, ["16 images", "4 images"][j], 17, cream, 1)
    cross(x + 159 - [0.405, 0.019][j] * k / 7.4, 264.5 - [-0.253, -0.121][j] * k / 7.4, 30, cream)
    line(x + 18, 348, x + 18 + k / 7.4, 348, cream, 3)
    text(x + 70, 348, "1″", 17, cream, 1)
text(32, 404, "Crosses mark predictions from 2017, 2024 and 2026.", 20, silver)
line(32, 438, 688, 438)
text(32, 472, "Error on the withheld Subaru positions", 24, cream, 1)
tab = pd.read_csv("comparisons.csv")
tab = tab[tab.used.eq("2014 2017 2022 2024")]
for i, yr in enumerate(["2016", "2019", "2026"]):
    a = tab[tab.year == yr]
    y = 522 + i * 59
    text(32, y, yr, 21, cream, 1)
    v = 1000 * np.hypot(a.east, a.north).to_numpy()
    line(139, y, 556, y, grid, 2)
    for k, bv in enumerate(v):
        xp = 139 + 417 * bv / 700.0
        yp = y + ((k % 3) - 1) * 8
        dot(xp, yp, 4.5, gold if i == 2 else sky)
    text(683, y, f"{np.sqrt((v**2).mean())/1000:.3f}″", 22, gold if i == 2 else cream, 1, "rm")
text(139, 689, "0″", 17, silver, 0, "mm")
text(556, 689, "0.70″", 17, silver, 0, "mm")
text(683, 689, "RMS", 17, silver, 1, "rm")
text(348, 689, "Angular distance", 17, silver, 0, "mm")
tile().save(dst / "forecast.webp", quality=93, method=6)
