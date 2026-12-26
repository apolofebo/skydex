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


target = "2M10424816-5925290"


def visits():
    for file in ["first.csv", "last.csv"]:
        v = pd.read_csv(file)
        yield v[v.APOGEE == target].iloc[0]


def extract(folder):
    import lines

    traces = {"km_s": lines.X}
    for i, r in enumerate(visits()):
        file = folder / r.visit
        assert hashlib.sha256(file.read_bytes()).hexdigest() == r.sha256
        p, _ = lines.measure(lines.extract(file, r.bc))
        for n, y in zip(lines.N, p):
            traces[f"v{i+1}_br{n}"] = y
    pd.DataFrame(traces).to_csv("traces.csv", index=False, float_format="%.8g")


def story():
    from astropy.time import Time

    v = list(visits())
    df = pd.read_csv("traces.csv")
    x = lambda vel: 62 + (vel + 800) / 1800 * 530
    frames = []
    for n in [11, 13, 15, 16, 17]:
        base(
            "APOGEE   /   CARINA     •     TWO VISITS",
            "Hydrogen peaks near zero",
            target + "   /   Brackett " + str(n),
        )
        for k in [-500, 0, 500, 1000]:
            line([(x(k), 179), (x(k), 453)], GRID, 1.3)
            label(x(k), 476, str(k).replace("-", "−"), 19, MUTED, "mono", "mm")
        label(333, 503, "Velocity  (km/s)", 18, MUTED, "reg", "mm")
        for j, r in enumerate(v):
            day = (
                Time(float(r.visit.split("-")[-2]), format="mjd")
                .to_datetime()
                .strftime("%d %b %Y")
            )
            baseline = 286 + j * 150
            label(32, baseline - 93, day, 21, WHITE)
            line([(55, baseline), (608, baseline)], GRID)
            ys = df[f"v{j+1}_br{n}"]
            peak = r[f"e{n}"]
            assert np.isfinite(peak)
            seg = []
            for vel, y in zip(df.km_s, ys):
                if not -800 <= vel <= 1000:
                    continue
                if np.isfinite(y):
                    seg.append((x(vel), baseline - (y - 1) * 128))
                else:
                    if len(seg) > 1:
                        line(seg, AQUA, 3.3)
                    seg = []
            if len(seg) > 1:
                line(seg, AQUA, 3.3)
            cx = x(r.v1)
            line([(cx, baseline + 9), (cx, baseline - 68)], SUN, 2.4)
            dot(cx, baseline - 68, 5, SUN)
            label(cx, baseline - 91, f"+{r.v1:.0f}", 23, SUN, "mono", "mm")
            py = baseline - (ys[df.km_s == peak].item() - 1) * 128
            dot(x(peak), py, 6, AQUA, BG, 1)
            label(
                x(peak) + 23, py - 10, f"{peak:.0f}".replace("-", "−"), 22, AQUA, "mono"
            )
        label(32, 562, "●  Hydrogen line", 23, AQUA)
        label(603, 562, "●  Visit velocity", 23, SUN, anchor="rm")
        label(
            32,
            604,
            "Gas emission alone cannot establish stellar motion.",
            21,
            MUTED,
            "reg",
            limit=575,
        )
        frames.append(frame())
    save(frames, "story", [1900, 1350, 1350, 1350, 1350])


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
