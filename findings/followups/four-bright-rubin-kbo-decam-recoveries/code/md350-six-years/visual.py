"""Visualize the measured images, no source intensities added."""

import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
import numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter

a = pd.read_csv("stamps.csv").set_index("file")
off = pd.read_csv("june_ps1.csv").to_numpy()


def tone(z):
    z = z.astype(float)
    mask = ~np.isfinite(z)
    z[mask] = np.nanmedian(z)
    z = gaussian_filter(z, 0.65)
    z -= np.nanmedian(z)
    z[mask] = -1.0e8
    u = 1.4826 * np.nanmedian(abs(z))
    t = np.arcsinh(np.maximum(z / u + 1.5, 0) / 3) / np.arcsinh(18 / 3)
    q = np.array(
        [
            [3, 8, 17],
            [10, 25, 49],
            [33, 73, 110],
            [69, 153, 175],
            [168, 225, 216],
            [255, 246, 209],
        ]
    )
    arr = np.stack([np.interp(t, np.linspace(0, 1, len(q)), y) for y in q.T], axis=-1)
    return Image.fromarray(np.uint8(arr))


def font(n, bold=False):
    return ImageFont.truetype("DejaVuSans" + ("-Bold" if bold else "") + ".ttf", n)


def ring(draw, x, y, r):
    for a in range(0, 360, 90):
        for width, color in [(5, "#1c2533"), (3, "#ffcf78")]:
            draw.arc(
                (x - r, y - r, x + r, y + r), a + 15, a + 75, fill=color, width=width
            )


dest = Path("../../assets/md350-six-years")
dest.mkdir(exist_ok=True, parents=True)
frames = []
for img, txt in [
    (a.values[0].reshape(51, 51), "DECam   /   2 Jun 2019"),
    (off, "Pan-STARRS   /   reference"),
]:
    p = tone(img).resize((720, 720), Image.Resampling.BICUBIC)
    d = ImageDraw.Draw(p)
    ring(d, 360, 360, 70)
    d.text(
        (360, 582),
        txt,
        font=font(23, True),
        fill="#eff5f9",
        anchor="mm",
        stroke_width=3,
        stroke_fill="#0b1422",
    )
    frames.append(p)
frames[0].save(
    dest / "first.webp",
    save_all=True,
    append_images=frames[1:],
    duration=[1550, 1250],
    loop=0,
    quality=87,
    method=6,
)
w, h = 1240, 698
p = Image.new("RGB", (w, h), "#08111f")
d = ImageDraw.Draw(p)
gold = "#ffcf78"
teal = "#82d8df"
dim = "#9eb6cc"


def text(x, y, s, n=20, col="#e5eff7", b=False, anchor="la"):
    d.text((x, y), s, font=font(n, b), fill=col, anchor=anchor)


text(44, 30, "2025 MD350    /    DECam", 20, teal, True)
text(44, 76, "Five earlier dates trace a possible six-year arc", 39, b=True)
f = pd.read_csv("fits.csv")
names = ["2 Jun 2019", "17 Jul 2021", "27 Jul 2021", "23 Aug 2024", "24 Aug 2024"]
for i, (_, arr) in enumerate(a.iterrows()):
    x = 44 + i * 234
    img = tone(arr.values.reshape(51, 51)).resize((214, 214), Image.Resampling.BICUBIC)
    p.paste(img, (x, 163))
    ring(d, x + 107, 270, 24)
    text(x + 107, 390, names[i], 19, teal, True, "ma")
text(44, 452, "Error when each night is omitted from the orbit fit", 23, b=True)
for i, v in enumerate(f[f["sample"].str.len() == 15].rms_test.values):
    x = 44 + i * 234
    d.rectangle((x, 505, x + 214, 516), fill="#283a52")
    d.rectangle((x, 505, x + 214 * v / 0.25, 516), fill=gold)
    text(x, 531, ("%.3f″" % v), 23, gold, True)
text(
    44,
    593,
    "The five dates alone predict 31 Rubin positions to 0.148″ radial RMS.",
    22,
    b=True,
)
text(
    44,
    637,
    "Each field spans 13.4″. Rings mark predictions. No 2014 or 2017 image passed the fixed-position test.",
    20,
    dim,
)
p.save(dest / "second.webp", quality=87, method=6)
