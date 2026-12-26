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


def extract(folder):
    from types import SimpleNamespace
    from audit import releases, full_width

    _, df = releases(SimpleNamespace(offline=folder, save=None))
    m = df.S_bf / df.rms / full_width(df.W_50)
    rows = [(k, (df.snr > k).sum(), (m > k).sum()) for k in range(5, 31)]
    pd.DataFrame(rows, columns=["cut", "table", "paper"]).to_csv(
        "thresholds.csv", index=False
    )
    df[df.fashi_id == 20260100594][
        ["fashi_id", "ra", "dec", "snr", "S_bf", "rms", "W_50"]
    ].to_csv("field-source.csv", index=False)


def story():
    r = pd.read_csv("field-source.csv").iloc[0]
    eq = r.S_bf / r.rms / np.sqrt(6.4 * r.W_50)
    df = pd.read_csv("thresholds.csv")
    x = lambda k: 96 + (k - 5) * 19.8
    y = lambda n: 443 - n / 160000 * 227
    frames = []
    cuts = list(range(10, 31)) + list(range(5, 10))
    for k in cuts:
        a = df[df.cut == k].iloc[0]
        base(
            "FASHI DR2   /   156,411 RADIO SOURCES",
            "Which galaxies make the cut?",
            f"Source {int(r.fashi_id)}   /   S/N",
        )
        label(395, 137, f"{r.snr:.2f}", 24, AQUA, "mono")
        label(479, 137, "or", 21, MUTED, "reg")
        label(520, 137, f"{eq:.2f}", 24, SUN, "mono")
        for count in [0, 40000, 80000, 120000, 160000]:
            line([(96, y(count)), (591, y(count))], GRID, 1)
            label(
                80,
                y(count),
                str(count // 1000) + "k" if count else "0",
                19,
                MUTED,
                "reg",
                "rm",
            )
        for z in range(5, 31, 5):
            line([(x(z), 213), (x(z), 443)], GRID, 1)
            label(x(z), 470, str(z), 18, MUTED, "mono", "mm")
        label(330, 499, "Signal-to-noise threshold", 19, MUTED, "reg", "mm")
        pts = list(zip(x(df.cut), y(df.paper)))
        lower = list(zip(x(df.cut), y(df.table)))
        dr.polygon(
            [(round(j * S), round(l * S)) for j, l in pts + lower[::-1]], fill="#183854"
        )
        line(pts, SUN, 3.8)
        line(lower, AQUA, 3.8)
        line([(x(k), 195), (x(k), 447)], WHITE, 1.4)
        for n, c in [(a.paper, SUN), (a.table, AQUA)]:
            dot(x(k), y(n), 8, c, BG, 2)
        label(32, 565, f"S/N > {k}", 31, WHITE, "mono")
        label(607, 565, f"+{int(a.paper-a.table):,} sources", 30, SUN, anchor="rm")
        label(32, 606, f"Table   {int(a.table):,}", 22, AQUA)
        label(607, 606, f"Eq. 2   {int(a.paper):,}", 22, SUN, anchor="rm")
        frames.append(frame())
    save(
        frames,
        "story",
        [2000 if k == 10 else 660 if k in [5, 15, 20, 30] else 145 for k in cuts],
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
    p.add_argument(
        "--cache", type=Path, help="Directory of survey images for offline use"
    )
    p.add_argument(
        "--extract", type=Path, help="Re-extract display data from original local files"
    )
    opt = p.parse_args()
    out = opt.output
    out.mkdir(exist_ok=True, parents=True)
    if opt.extract:
        extract(opt.extract)
    render_sky()
    story()
