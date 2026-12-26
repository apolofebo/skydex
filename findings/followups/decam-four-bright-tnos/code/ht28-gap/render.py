"""Rebuild the two figures from the bundled, measured pixels and residuals."""

from pathlib import Path
import numpy as np, pandas as pd
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw, ImageFont

base = Path(__file__).resolve().parent
out = base.parent.parent / "assets" / "ht28-gap"
if base.name != "ht28-gap":
    out = base
out.mkdir(exist_ok=True, parents=True)
S = 3
W = 784
bg = "#081120"
white = "#ecf6ff"
gray = "#b4c9df"
gold = "#ffcf69"
aqua = "#72e5dc"
line = "#294562"


def text(d, x, y, s, size, c=white, weight="Bold", anchor="lm"):
    font = ImageFont.truetype(
        "DejaVuSans" + ("-" + weight if weight else "") + ".ttf", size * S
    )
    d.text((x * S, y * S), s, font=font, fill=c, anchor=anchor)


def seg(d, points, c=line, w=2):
    d.line([(x * S, y * S) for x, y in points], fill=c, width=w * S)


def dot(d, x, y, r, c, width=0):
    b = [(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S]
    if width:
        d.ellipse(b, outline=c, width=round(S * width))
    else:
        d.ellipse(b, fill=c)


def stamp(a, size):
    v = gaussian_filter(a.reshape(55, 55), 1.15)
    knots = [-0.8, -0.25, 0.2, 0.5, 0.9, 1.4, 2.0, 3.8, 15.0, 48, 100]
    colors = [
        "030918",
        "081127",
        "162443",
        "26477a",
        "3977a7",
        "52b7cc",
        "95f5ec",
        "bceff8",
        "e2faff",
        "fff5e1",
        "ffffff",
    ]
    lut = np.array([[int(c[i : i + 2], 16) for i in (0, 2, 4)] for c in colors])
    x = np.stack([np.interp(v, knots, c) for c in lut.T], axis=-1)
    return Image.fromarray(x.astype("uint8")).resize(
        (S * size, S * size), Image.Resampling.BILINEAR
    )


data = pd.read_csv(base / "blinks.csv")
p = pd.read_csv(base / "predictions.csv")


def blink(k):
    # Show the same two fixed fields on both dates. The central divider marks a gap.
    im = Image.new("RGB", (768 * S, 576 * S), bg)
    d = ImageDraw.Draw(im)
    for i, x in enumerate([0, 384]):
        a = data[["f000", "f002", "f001", "f003"][i + 2 * k]].to_numpy()
        patch = stamp(a, 576).crop((96 * S, 0, 480 * S, 576 * S))
        im.paste(patch, (x * S, 0))
        u, v = x + 192, 288
        if i == k:
            for ang in range(0, 360, 90):
                for width, c in [(7, bg), (4, gold)]:
                    r = 59 + width * 0.5
                    d.arc(
                        ((u - r) * S, (v - r) * S, (u + r) * S, (v + r) * S),
                        ang + 17,
                        ang + 73,
                        c,
                        width * S,
                    )
        d.text(
            (u * S, 50 * S),
            ["East", "West"][i],
            anchor="mm",
            font=ImageFont.truetype("DejaVuSans-Bold.ttf", 23 * S),
            fill=white,
            stroke_width=S * 2,
            stroke_fill=bg,
        )
    seg(d, [(384, 0), (384, 576)], bg, 4)
    d.text(
        (384 * S, 522 * S),
        ["3 Jun 2019", "9 Jun 2019"][k],
        anchor="mm",
        font=ImageFont.truetype("DejaVuSans-Bold.ttf", 26 * S),
        fill=gold,
        stroke_width=S * 2,
        stroke_fill=bg,
    )
    return im.resize((768, 576), Image.Resampling.LANCZOS)


def forecast():
    im = Image.new("RGB", (W * S, W * S), bg)
    d = ImageDraw.Draw(im)
    text(d, 32, 51, "2026 HT₂₈", 44)
    text(d, 751, 51, "Orbit test", 27, gray, "", "rm")
    seg(d, [(32, 100), (752, 100)])
    text(d, 392, 147, "Ten nights between two tests", 38, white, "Bold", "mm")
    lo, hi = p.mjd.min(), p.mjd.max()
    pos = lambda x: 56 + 672 * (x - lo) / (hi - lo)
    seg(d, [(56, 225), (728, 225)], line, 3)
    for key, c in [("2014", gold), ("middle", aqua), ("2026", gold)]:
        q = p[p.test == key]
        tt = q.mjd.to_numpy()
        for t in tt:
            dot(d, pos(t), 225, 6, c)
    text(d, 56, 267, "2014", 23, gold, "Bold", "mm")
    text(d, 482, 267, "2019–24 fit", 23, aqua, "Bold", "mm")
    text(d, 720, 267, "2026", 23, gold, "Bold", "mm")
    for x, key, label in [(201, "2014", "DECam"), (583, "2026", "Rubin")]:
        y = 461
        rad = 140
        for tick in (1, 2, 3):
            dot(d, x, y, rad * tick / 3.5, line, 1.6)
        for u, v in [(0, 1), (1, 0)]:
            seg(d, [(x - rad * u, y - rad * v), (x + rad * u, y + rad * v)], line, 1)
        dot(d, x, y, 3, white)
        q = p[p.test == key]
        for r in q.itertuples():
            dx, dy = r.pred_minus_obs_e, r.pred_minus_obs_n
            dot(d, x + dx * rad / 0.35, y - dy * rad / 0.35, 7, gold, 2)
        text(d, x, 636, f"{label}  ·  {key}", 25, white, "Bold", "mm")
        rms = np.sqrt(np.mean(q.radial**2))
        text(d, x, 687, f"{rms:.3f}″ RMS", 33, gold, "Bold", "mm")
    text(d, 392, 750, "Position errors   /   0.1″ between rings", 23, gray, "", "mm")
    return im.resize((W, W), Image.Resampling.LANCZOS)


a, b = blink(0), blink(1)
a.save(
    out / "june.webp",
    save_all=True,
    append_images=[b],
    duration=[1350, 1350],
    loop=0,
    quality=90,
    method=6,
)
forecast().save(out / "test.webp", quality=97, method=6)
