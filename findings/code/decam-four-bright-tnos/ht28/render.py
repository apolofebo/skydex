"""Recreate the HT28 blink from ht28_cutouts.csv. Requires Pillow, NumPy and DejaVu Sans."""

from pathlib import Path
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SOURCE = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "ht28_cutouts.csv"
DATA = np.genfromtxt(SOURCE, names=True, delimiter=",")
PIXEL = np.diff(np.unique(DATA["east"])).mean()
assert len(DATA) == 87**2 and np.isclose(PIXEL, 0.263)
S = 3
W = 768
NAVY = "#070f1d"
WHITE = "#eff6ff"
GRAY = "#a8c0d9"
GOLD = "#ffce63"
FONT = "DejaVuSans"


def font(sz, wt):
    return ImageFont.truetype(
        FONT
        + {
            "bold": "-Bold",
            "reg": "",
        }[wt]
        + ".ttf",
        round(sz * S),
    )


def show(frame):
    src = frame.reshape(87, 87)[::-1, ::-1]  # north up, east left
    # Same monotone, nonlinear display of each map's robust sky units
    # for all pixels in both epochs. No clipping or editing localized to the object.
    knots = [-2, -0.6, 0.8, 2, 3.5, 5, 8, 15, 65, 400, 1200]
    colors = [
        "040718",
        "070d20",
        "111c3b",
        "272e5d",
        "394f88",
        "407fbc",
        "74e4f4",
        "94eaf4",
        "d1f4f9",
        "fff5ed",
        "fffdfa",
    ]
    lut = np.array([[int(c[i : i + 2], 16) for i in (0, 2, 4)] for c in colors])
    a = np.stack([np.interp(src, knots, c) for c in lut.T], axis=-1)
    return Image.fromarray(np.uint8(a)).resize(
        (W * S, W * S), Image.Resampling.BILINEAR
    )


def frame(late=False):
    im = Image.new("RGB", (W * S, W * S), NAVY)
    im.paste(show(DATA["late" if late else "early"]), (0, 14 * S))
    d = ImageDraw.Draw(im)

    def text(x, y, s, sz, color=WHITE, wt="bold", anchor="lm"):
        d.text((x * S, y * S), s, fill=color, font=font(sz, wt), anchor=anchor)

    def line(points, col, width=2):
        d.line([(x * S, y * S) for x, y in points], col, width * S)

    def box(coords, fill):
        d.rectangle(tuple(round(i * S) for i in coords), fill)

    def ring(x, y, r, col, width):
        for ang in [0, 90, 180, 270]:
            d.arc(
                ((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S),
                ang + 20,
                ang + 70,
                col,
                width * S,
            )

    box((0, 0, 768, 105), NAVY)
    box((0, 664, 768, 768), NAVY)
    text(31, 52, "2026 HT₂₈", 52)
    text(734, 52, "DECam  /  i band", 27, GRAY, "reg", "rm")
    # Mark the early map's peak within 1 arcsec of the forecast and keep
    # that sky position fixed throughout the blink.
    local = np.hypot(DATA["east"], DATA["north"]) <= 1
    target = DATA[np.argmax(np.where(local, DATA["early"], -np.inf))]
    x = round(W / 2 - target["east"] * W / (87 * PIXEL))
    y = round(14 + W / 2 - target["north"] * W / (87 * PIXEL))
    ring(x, y, 47, NAVY, 7)
    ring(x, y, 46, GOLD, 4)
    line([(x + 33, y - 33), (x + 103, y - 103), (x + 130, y - 103)], NAVY, 6)
    line([(x + 33, y - 33), (x + 103, y - 103), (x + 130, y - 103)], GOLD, 3)
    text(x + 142, y - 104, "Same sky" if late else "Candidate", 29, GOLD, "bold")
    # Scale bar spans two arcseconds.
    span = round(2 * W / (87 * PIXEL))
    line([(38, 612), (38, 626), (38 + span, 626), (38 + span, 612)], WHITE, 3)
    text(38 + span / 2, 593, "2″", 26, WHITE, "bold", "mm")
    text(32, 715, "2019–2022" if late else "20 Apr 2014", 39, GOLD)
    text(734, 715, "4 exposures" if late else "3 exposures", 28, WHITE, "reg", "rm")
    for j in range(2):
        box((j * 386, 661, j * 386 + 382, 666), GOLD if j == int(late) else "#314661")
    return im.resize((W, W), Image.Resampling.LANCZOS)


a, b = frame(False), frame(True)
a.save(
    HERE / "sequence.webp",
    save_all=True,
    append_images=[b],
    duration=[1520, 1220],
    loop=0,
    quality=98,
    method=6,
)
