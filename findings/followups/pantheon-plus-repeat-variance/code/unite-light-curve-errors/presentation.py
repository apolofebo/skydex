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
        "SN 1995ak site  /  Legacy Surveys grz",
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
    table = pd.read_csv("flagged.csv")
    df = (
        table[table.release == "Unite"].sort_values("err_before").reset_index(drop=True)
    )
    ix = int(df[df.CID == "1995ak"].index[0])
    assert len(df) == 33 and (df.err_after < df.err_before).all()
    y = lambda d: 223 - 35 * np.log10(d)
    x = lambda i: 98 + 15.5 * i
    frames = []
    for u in range(len(df)):
        i = (u + ix) % len(df)
        focus = df.iloc[i]
        base(
            "UNITE   /   LIGHT-CURVE FITS",
            "All 33 move closer",
            "Absolute gap from the released variance  (mag²)",
        )
        for j, s in [(0, "1"), (-2, "10⁻²"), (-4, "10⁻⁴"), (-6, "10⁻⁶")]:
            line([(85, y(10**j)), (598, y(10**j))], GRID, 1)
            label(71, y(10**j), s, 21, MUTED, "reg", "rm")
        for j, r in df.iterrows():
            c = WHITE if j == i else "#52728e"
            line(
                [(x(j), y(r.err_before)), (x(j), y(r.err_after))],
                c,
                2 if j == i else 1.3,
            )
            for val, color in [(r.err_before, SUN), (r.err_after, AQUA)]:
                dot(x(j), y(val), 8 if j == i else 4.6, color, BG, 1)
        label(340, 494, "Fits ordered by initial gap", 20, MUTED, "reg", "mm")
        label(
            32,
            561,
            (
                "SN " + str(focus.CID)
                if focus.CID.startswith(("19", "20"))
                else "ID " + str(focus.CID)
            ),
            30,
        )
        label(
            607,
            561,
            f"{focus.err_before/focus.err_after:,.0f}× smaller gap",
            25,
            WHITE,
            anchor="rm",
        )
        label(32, 605, "●  Direct calculation", 22, SUN)
        label(607, 605, "●  With SNANA rule", 22, AQUA, anchor="rm")
        frames.append(frame())
    save(frames, "story", [2450] + [290] * (len(frames) - 1))
    paired(frames, [2450] + [290] * (len(frames) - 1))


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
