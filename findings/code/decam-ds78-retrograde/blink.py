"""Render the 2018 exposure and earlier reference with the same intensity scale."""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import numpy as np, pandas as pd
from scipy.ndimage import gaussian_filter

root = Path(__file__).resolve().parent

assets = root.parents[1] / "assets" / root.name
m = pd.read_csv(root / "photometry.csv")
stamps = pd.read_csv(root / "stamps.csv").set_index("file")
static = pd.read_csv(root / "sky.csv")


def normalize(tile):
    x = gaussian_filter(tile, 1.12)
    median = np.nanmedian(x)
    return (x - median) / (1.4826 * np.nanmedian(abs(x - median)))


def display(x, size=310):
    a = np.arcsinh(np.nan_to_num(x) / 2)
    bins = np.arcsinh(np.array([-3.6, -1, 0, 1.8, 3.6, 6, 12, 20]) / 2)
    palette = np.array(
        [
            [3, 10, 22],
            [10, 20, 39],
            [18, 33, 57],
            [44, 76, 114],
            [94, 148, 176],
            [173, 210, 220],
            [255, 241, 202],
            [255, 253, 240],
        ]
    )
    rgb = np.dstack([np.interp(a, bins, c) for c in palette.T])
    return Image.fromarray(rgb.astype("uint8")).resize(
        (size, size), Image.Resampling.BICUBIC
    )


def draw(phase):
    """Blink a single 13.4 arcsecond field, fixed on the 2018 search prediction."""
    r = m.loc[m.use].iloc[0]
    assert r.file == "c4d_180506_021143-42" and r.band == "g"
    if phase:
        x = normalize(stamps.loc[r.file].values.astype(float).reshape(51, 51))
        title = "DECam  ·  6 May 2018"
    else:
        planes = [
            normalize(v.reshape(51, 51))
            for v in static[static.file == r.file].iloc[:, 2:].values.astype(float)
        ]
        x = normalize(np.median(planes, axis=0))
        title = "Pan-STARRS  ·  Reference"
    im = display(x, 1536)
    d = ImageDraw.Draw(im)
    for a in range(0, 360, 90):
        for radius, w, c in [(163, 17, "#0b1625"), (159, 9, "#ffda85")]:
            d.arc(
                [768 - radius, 768 - radius, 768 + radius, 768 + radius],
                a + 19,
                a + 71,
                c,
                width=w,
            )
    d.text(
        (768, 1266),
        title,
        anchor="mm",
        font=ImageFont.truetype("DejaVuSans-Bold.ttf", 57),
        fill="#fff7e4" if phase else "#def4ff",
        stroke_width=6,
        stroke_fill="#08121f",
    )
    return im.resize((512, 512), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    a, b = draw(True), draw(False)
    for quality in [87, 80, 72, 63, 52, 42]:
        p = assets / "sequence.webp"
        a.save(
            p,
            save_all=True,
            append_images=[b],
            duration=[1500, 1100],
            loop=0,
            quality=quality,
            method=6,
        )
        if p.stat().st_size < 148500:
            break
    print("blink", p.stat().st_size)
