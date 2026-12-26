"""Render actual GLM event positions and grouped latitudes. Requires Pillow and DejaVu Sans."""

import math
from functools import lru_cache

import numpy as np
from check import HERE, D, records
from PIL import Image, ImageDraw, ImageFont

dest = HERE.parent.parent / "assets" / HERE.name
dest.mkdir(exist_ok=True, parents=True)
pix = records("pixels")
groups = records("target")
BG = "#081424"
PANEL = "#0d2036"
GRID = "#213750"
DIM = "#a3bcd2"
ICE = "#55e1ff"
SUN = "#ffb35a"
WHITE = "#f5faff"
S = 2


@lru_cache(None)
def face(size, bold):
    return ImageFont.truetype(
        "DejaVuSans" + ("-Bold" if bold else "") + ".ttf", size * S
    )


def begin(w):
    global canvas, draw
    canvas = Image.new("RGB", (w * S, w * S), BG)
    draw = ImageDraw.Draw(canvas)


def label(x, y, string, size=15, fill=WHITE, b=False, anchor="lm"):
    draw.text(
        (round(x * S), round(y * S)),
        string,
        font=face(size, b),
        fill=fill,
        anchor=anchor,
    )


def rect(x, y, r, b, c, radius=0):
    draw.rounded_rectangle((x * S, y * S, r * S, b * S), radius=radius * S, fill=c)


def line(x, y, x2, y2, c=GRID, w=1):
    draw.line((x * S, y * S, x2 * S, y2 * S), fill=c, width=w * S)


def dot(x, y, r, c):
    draw.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=c)


def done():
    return canvas.resize(
        (canvas.width // S, canvas.height // S), Image.Resampling.LANCZOS
    )


def frame(t):
    begin(512)
    label(22, 26, "CNEOS-22    /    28 JUL 2022", 14, ICE, True)
    label(22, 62, "Two views of a fireball", 31, WHITE, True)
    for i, s in enumerate(("G16", "G17")):
        left = 22 + 242 * i
        mid = left + 113
        rect(left, 94, left + 226, 379, PANEL, 12)
        label(mid, 117, "GOES-" + s[1:], 19, WHITE, True, "mm")
        for j in range(1, 5):
            x = left + 45 * j
            line(x, 137, x, 362)
        for j in range(6):
            y = 137 + j * 45
            line(left + 7, y, left + 219, y)
        # North up. The fields have distinct centers because of parallax.
        x0 = -86.95 if i == 0 else -86.66
        sums = {}
        for sec, y, x, e, g in pix[D, s]:
            if t is None or t - 0.08 <= sec < t:
                k = (round(x, 3), round(y, 3))
                sums[k] = sums.get(k, 0) + e
        for (x, y), E in sums.items():
            a = mid - (x - x0) * 445
            b = 247 - (y + 5.79) * 445
            intensity = min(
                1, math.log1p(E) / math.log1p(180000 if t is None else 24000)
            )
            col = (
                ((50, 160, 202), (174, 250, 255))
                if y > -5.75
                else ((198, 81, 23), (255, 242, 170))
            )
            c = tuple(round(l + (r - l) * intensity) for l, r in zip(*col))
            rect(a - 14, b - 14, a + 14, b + 14, c, 3)
            if y > -5.75:
                line(a - 11, b - 12, a + 11, b - 12, "#b9ffff", 1)
        label(left + 13, 153, "N ↑", 13, DIM, True)
    dot(28, 402, 5, ICE)
    label(41, 403, "North", 14, WHITE, True)
    dot(111, 402, 5, SUN)
    label(124, 403, "South", 14, WHITE, True)
    label(
        490,
        403,
        "Full event" if t is None else f"{t - 0.08:.2f} – {t:.2f} s",
        16,
        WHITE,
        True,
        "rm",
    )
    rect(22, 427, 490, 432, GRID, 2)
    if t is None:
        rect(22, 427, 490, 432, ICE, 2)
    else:
        u = 22 + (t - 0.58) / 1.36 * 442
        rect(u, 425, u + 26, 434, ICE, 3)
    label(22, 456, "GLM pixel centers  •  logarithmic energy", 15, WHITE, True)
    label(22, 482, "Seconds after 01:36:07 UTC   /   80 ms bins", 14, DIM)
    return done()


def plot():
    begin(720)
    label(34, 34, "GOES LIGHTNING MAPPERS    /    CNEOS-22", 18, ICE, True)
    label(34, 82, "Which way did the light move?", 36, WHITE, True)
    dot(40, 129, 6, SUN)
    label(55, 130, "Southern groups", 19, WHITE, True)
    dot(274, 129, 6, ICE)
    label(288, 130, "Northern groups", 19, WHITE, True)
    label(682, 130, "GLM latitude", 17, DIM, False, "rm")
    xx = lambda t: 108 + (t - 0.5) * 570 / 1.5
    for i, s in enumerate(("G16", "G17")):
        top = 166 + 225 * i
        yy = lambda lat: top + 19 + (-lat - 5.55) * 360
        rect(98, top, 689, top + 194, PANEL, 9)
        for t in [0.5, 0.75, 1, 1.25, 1.5, 1.75, 2]:
            line(xx(t), top + 4, xx(t), top + 190)
            if i:
                label(xx(t), top + 216, f"{t:g}", 17, DIM, False, "mm")
        for lat in (-5.60, -5.70, -5.80, -5.90, -6.00):
            line(98, yy(lat), 689, yy(lat))
            label(88, yy(lat), f"{-lat:.1f}° S", 17, DIM, False, "rm")
        rect(xx(1.41), top + 5, xx(1.435), top + 188, "#33485f")
        label(119, top + 25, "GOES-" + s[1:], 22, WHITE, True)
        label(
            119,
            top + 57,
            "N energy  " + ("0.526%" if not i else "1.055%"),
            17,
            ICE,
            True,
        )
        t, y, x, e, q = np.array(groups[D, s]).T
        for weight, color in [(None, "#9bf4bf"), (np.sqrt(e), "#ff9cdf")]:
            m, c = np.polyfit(t, y, 1, w=weight)
            line(
                xx(min(t)), yy(m * min(t) + c), xx(max(t)), yy(m * max(t) + c), color, 2
            )
        for t, y, x, e, q in groups[D, s]:
            color = ICE if y > -5.75 else (SUN if y < -5.8 else DIM)
            dot(xx(t), yy(y), 2.25 + 0.56 * math.log10(e), color)
    label(390, 642, "Seconds after 01:36:07 UTC", 19, WHITE, True, "mm")
    label(181, 682, "↗  Equal weights", 20, "#9bf4bf", True, "mm")
    label(515, 682, "↘  Energy weights", 20, "#ff9cdf", True, "mm")
    return done()


if __name__ == "__main__":
    plot().save(dest / "tracks.webp", quality=93, method=6)
    frames = [frame(None)] + [frame(0.58 + 0.08 * i) for i in range(18)]
    frames[0].save(
        dest / "pixels.webp",
        save_all=True,
        append_images=frames[1:],
        loop=0,
        duration=[1800] + [260] * 18,
        quality=83,
        method=5,
        allow_mixed=True,
    )
