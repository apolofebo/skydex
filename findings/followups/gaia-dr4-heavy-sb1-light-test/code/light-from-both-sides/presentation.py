"""Rebuild the two Skydex panels. Run here with an output directory as first argument."""

import argparse, hashlib
from functools import lru_cache
from pathlib import Path
import numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont
import matplotlib as mpl

BG = "#081221"
WHITE = "#f3f8ff"
MUTED = "#a8bfd8"
AQUA = "#63f1d2"
SUN = "#ffba66"
GRID = "#253954"
BLUE = "#71b5ff"
S = 2


@lru_cache(None)
def font(size, face="bold"):
    name = {
        "bold": "DejaVuSans-Bold",
        "reg": "DejaVuSans",
        "mono": "DejaVuSansMono-Bold",
    }[face]
    return ImageFont.truetype(
        str(Path(mpl.get_data_path()) / "fonts" / "ttf" / (name + ".ttf")), size
    )


def save(frames, name, durations, quality=88):
    path = out / (name + ".webp")
    for q in ([95, 78, 58, 41] if name == "story" else range(quality, 25, -5)):
        frames[0].save(
            path,
            save_all=True,
            append_images=frames[1:],
            duration=durations,
            loop=0,
            quality=q,
            lossless=(q == 95),
            minimize_size=True,
            kmax=0,
            method=4,
        )
        if path.stat().st_size <= 149000:
            break
    with Image.open(path) as im:
        assert im.n_frames == len(frames) and path.stat().st_size <= 149000
        print(path.name, im.size, im.n_frames, q, path.stat().st_size)


def label(x, y, s, size, color=WHITE, face="bold", anchor="lm", limit=None):
    if limit:
        while font(size * S, face).getlength(s) > S * limit:
            size -= 1
    f = font(size * S, face)
    bounds = dr.textbbox((S * x, S * y), s, font=f, anchor=anchor)
    assert min(bounds) >= 0 and max(bounds) <= 640 * S, (s, bounds)
    dr.text((S * x, S * y), s, fill=color, font=f, anchor=anchor)


def line(pts, c, w=2):
    dr.line(
        [(round(x * S), round(y * S)) for x, y in pts],
        fill=c,
        width=max(1, round(w * S)),
        joint="curve",
    )


def dot(x, y, r, c, edge=None, w=2):
    dr.ellipse(
        ((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S),
        fill=c,
        outline=edge,
        width=round(w * S),
    )


def base(tag, title, sub):
    global im, dr
    im = Image.new("RGB", (640 * S, 640 * S), BG)
    dr = ImageDraw.Draw(im)
    label(32, 37, tag, 20, AQUA, "mono", limit=574)
    label(30, 88, title, 39, limit=578)
    label(32, 137, sub, 23, MUTED, "reg", limit=573)
    line([(32, 523), (608, 523)], GRID)


def frame():
    return im.resize((640, 640), Image.Resampling.LANCZOS)


def render_sky():
    import requests, io

    for row in pd.read_csv("field.csv").itertuples():
        local = opt.cache / row.file if opt.cache else None
        if local and local.is_file():
            raw = local.read_bytes()
        else:
            response = requests.get(row.url, timeout=90)
            response.raise_for_status()
            raw = response.content
        if hashlib.sha256(raw).hexdigest() != row.sha256:
            raise ValueError(
                f"Survey image changed. Check {row.url} before updating the hash."
            )
        field = Image.open(io.BytesIO(raw)).convert("RGB")
        assert field.size == (640, 640)
        sky = field.resize((512, 512), Image.Resampling.LANCZOS)
        save([sky], row.asset, [0], quality=91)


def paired(frames, durations):
    # The follow-up lightbox displays one asset at a time. Put both panels in the same file.
    stamp = Image.open(out / "sky.webp").convert("RGB")
    d = ImageDraw.Draw(stamp)
    for i in range(4):
        for w, c in [(5, BG), (2, AQUA)]:
            d.arc((220, 220, 291, 291), 90 * i + 22, 90 * i + 68, c, width=w)
    d.rounded_rectangle((15, 462, 495, 500), 7, fill=BG)
    d.text(
        (255, 481),
        "TIC 401855239  /  DECaPS DR2",
        font=font(18, "mono"),
        fill=WHITE,
        anchor="mm",
    )
    plate = Image.new("RGB", (1030, 512), BG)
    plate.paste(stamp)
    pieces = []
    for img in frames:
        cmp = plate.copy()
        cmp.paste(img.resize((512, 512), Image.Resampling.LANCZOS), (518, 0))
        pieces.append(cmp)
    save(pieces, "paired", durations)


def story():
    from replay import F
    from scipy.stats import binned_statistic

    t, x = np.loadtxt("s111.csv", delimiter=",", skiprows=1, unpack=True)
    row = pd.read_csv("holdout.csv").iloc[0]
    phase = ((t - 2000 - row.corrected_s / 86400) * F + 0.25) % 1 - 0.25
    y = (x - 1) * 100
    z, e, _ = binned_statistic(
        phase, y, bins=180, range=(-0.25, 0.75), statistic="median"
    )
    X = lambda p: 82 + (p + 0.25) * 510
    Y = lambda pct: 242 - pct * 25
    path = list(zip(X((e[1:] + e[:-1]) / 2), Y(z)))
    points = [(X(p), Y(j)) for p, j in zip(phase, y) if -8.9 <= j <= 2.4]
    frames = []
    for i in list(range(0, 180, 5)):
        base(
            "TESS   /   SECTOR 111     •     TIC 401855239",
            "Two eclipses per orbit",
            f"{len(t):,} measurements   /   Phase folded at {1/F:.3f} days",
        )
        for b in [2, 0, -2, -4, -6, -8]:
            line([(82, Y(b)), (592, Y(b))], GRID, 1)
            label(69, Y(b), f"{b}%".replace("-", "−"), 19, MUTED, "reg", "rm")
        for k in [0, 0.25, 0.5, 0.75, 1]:
            line([(X(k - 0.25), 182), (X(k - 0.25), 463)], GRID, 1)
            label(
                X(k - 0.25),
                490,
                ("%g" % (k - 0.25)).replace("-", "−"),
                19,
                MUTED,
                "mono",
                "mm",
            )
        for x, y0 in points:
            dot(x, y0, 1.25, "#38739c")
        line(path, AQUA, 2.9)
        x, y0 = path[i]
        line([(x, 176), (x, 463)], SUN, 1.3)
        line(path[max(0, i - 6) : i + 1], SUN, 4)
        dot(x, y0, 10, SUN, BG, 3)
        label(32, 562, f"{row.delay_resid_s:.0f} seconds late", 32, SUN)
        label(32, 603, "Timing relative to the outer-orbit forecast", 22, MUTED, "reg")
        frames.append(frame())
    save(frames, "story", [385 if i in [9, 27] else 120 for i in range(len(frames))])
    paired(frames, [385 if i in [9, 27] else 120 for i in range(len(frames))])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
    p.add_argument(
        "--cache", type=Path, help="Directory of survey images for offline use"
    )
    opt = p.parse_args()
    out = opt.output
    out.mkdir(exist_ok=True, parents=True)
    render_sky()
    story()
