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


def extract(folder):
    from astropy.io import fits
    from astropy.wcs import WCS
    from scipy.ndimage import map_coordinates

    sky = pd.read_csv("vst.csv").set_index("dp_id")
    stamps = {}
    # 64 cells across 12.8 arcsec, pixel centres at ±0.1, ±0.3 ... ±6.3.
    north, east = (31.5 - np.mgrid[:64, :64]) * 0.2
    for r in pd.read_csv("vst-results.csv").itertuples():
        if r.band not in "gri":
            continue
        f = folder / ("vst-" + r.file + ".fits")
        assert hashlib.sha256(f.read_bytes()).hexdigest() == r.sha256
        k = sky.loc[r.file]
        world = np.c_[
            k.a + east.ravel() / (3600 * np.cos(np.radians(k.d))),
            k.d + north.ravel() / 3600,
        ]
        with fits.open(f) as hd:
            h = hd[r.chip]
            w = WCS(h.header)
            origin = w.all_world2pix([[k.a, k.d]], 0)[0] + [r.regx, r.regy]
            assert np.linalg.norm(origin - [r.x, r.y]) < 0.01
            pix = w.all_world2pix(world, 0) + [r.regx, r.regy]
            stamp = map_coordinates(
                h.data.astype(float), pix.T[::-1], order=1, cval=np.nan
            )
            assert np.isfinite(stamp).all()
            stamps[str(r.date)] = stamp
    pd.DataFrame(stamps).to_csv("vst-pixels.csv", index=False, float_format="%.7g")


def render_sky():
    from scipy.ndimage import gaussian_filter
    import matplotlib.colors as mc

    x = pd.read_csv("vst-pixels.csv")
    a = x.to_numpy().T.reshape(-1, 64, 64)

    def norm(z):
        d = z - np.median(z, axis=(-2, -1), keepdims=True)
        return d / (1.4826 * np.median(abs(d), axis=(-2, -1), keepdims=True))

    scaled = norm(gaussian_filter(a, (0, 1.25, 1.25)))
    stack = np.mean(np.clip(scaled, -4, 4), axis=0) * len(a) ** 0.5
    cmap = mc.LinearSegmentedColormap.from_list(
        "sky",
        ["#030510", "#0b142a", "#26416a", "#70a2c2", "#aff5ed", "#fff1be", "#fffef7"],
    )
    frames = []
    bands = pd.read_csv("vst-results.csv").set_index("date").band
    for key, z in zip(["mean", *x.columns], [stack, *scaled]):
        img = Image.fromarray(
            cmap(np.clip((z + 2) / 7, 0, 1), bytes=True)[:, :, :3]
        ).resize((512, 512), Image.Resampling.BICUBIC)
        dr = ImageDraw.Draw(img)
        for i in range(4):
            for width, color in [(5, "#041229"), (2, AQUA)]:
                dr.arc(
                    (213, 213, 298, 298), 90 * i + 22, 90 * i + 68, color, width=width
                )
        s = (
            "6 NIGHTS   /   STACK"
            if key == "mean"
            else pd.to_datetime(key).strftime("%d %b %Y").upper()
            + "   /   "
            + bands[int(key)]
        )
        dr.rounded_rectangle((17, 17, 260, 60), 8, BG)
        dr.text((31, 38), s, font=font(18, "mono"), anchor="lm", fill=WHITE)
        frames.append(img)
    save(frames, "sky", [2600] + [1050] * 6, quality=87)


def story():
    # Evaluate the frozen barycentric fit on a five-day grid using the Earth-Moon barycentre.
    import orbit
    from astropy.time import Time

    z = orbit.z
    t = np.arange(5 * z["lo"] * 2, 10 * z["hi"] + 1, 5, dtype=float)
    keep = (t >= -3755) & (t <= 0)
    z["t"] = t[keep].copy()
    z["observer"] = np.ascontiguousarray(z["planet"][keep, 9:12])
    v = orbit.sky(z["frozen"])
    a = np.degrees(np.arctan2(v[:, 1], v[:, 0])) % 360
    d = np.degrees(np.arcsin(v[:, 2]))
    dates = Time(61200 + t[keep], format="mjd", scale="tdb").to_datetime()
    q = orbit.q
    scale = 539 / ((max(a) - min(a)) * 0.904)

    def pos(ra, dec):
        return (
            320 - (ra - (a.min() + a.max()) / 2) * 0.904 * scale,
            334 - (dec - (d.min() + d.max()) / 2) * scale,
        )

    path = [pos(x, y) for x, y in zip(a, d)]
    obs = q[q.site.isin(["X05", "W84"])]
    test = pd.read_csv("vst.csv")
    frames = []
    for i in np.linspace(0, len(path) - 1, 32).astype(int):
        base(
            "2026 GC24   /   APPARENT SKY PATH",
            "Candidate arc of 7.28 years",
            "Annual loops in a ten-year model of the sky path",
        )
        for l in range(177, 183):
            x = pos(l, 0)[0]
            line([(x, 174), (x, 482)], GRID, 1)
        for l in [-24.5, -25, -25.5, -26]:
            y = pos(0, l)[1]
            if 174 < y < 482:
                line([(32, y), (608, y)], GRID, 1)
        line(path, "#152e4c", 10)
        line(path, "#5792bc", 2)
        if i > 0:
            line(path[max(0, i - 76) : i + 1], WHITE, 3)
        for r in obs.itertuples():
            x, y = pos(r.ra, r.dec)
            if r.site == "W84":
                dot(x, y, 6.5, SUN, BG, 1.2)
            else:
                dot(x, y, 4.3, BLUE)
        for r in test.itertuples():
            if r.filter[0] in "gri":
                dot(*pos(r.a, r.d), 8, None, AQUA, 2.6)
        x, y = path[i]
        dot(x, y, 14, None, WHITE, 2)
        dot(x, y, 4.5, WHITE)
        label(36, 194, dates[i].strftime("%b %Y"), 26, WHITE, "mono")
        label(606, 471, "N ↑   E ←", 19, MUTED, "mono", "rm")
        line([(40, 473), (40 + scale, 473)], MUTED, 3)
        label(40 + scale + 10, 472, "1°", 18, MUTED)
        for x, c, s in [
            (40, SUN, "DECam"),
            (221, AQUA, "VST test"),
            (435, BLUE, "Rubin"),
        ]:
            dot(x, 558, 7, None if c == AQUA else c, c)
            label(x + 17, 558, s, 25, c)
        label(
            32,
            601,
            "Orbit fit  /  7 DECam candidates + 48 Rubin positions",
            20,
            MUTED,
            "reg",
            limit=578,
        )
        frames.append(frame())
    save(frames, "story", [850] + [170] * 30 + [1400])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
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
