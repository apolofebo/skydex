"""Render empirical filtered stacks and the path comparison."""

from reverse import *
from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap


def font(n, b=False):
    return ImageFont.truetype(
        fm.findfont(
            fm.FontProperties(family="DejaVu Sans", weight="bold" if b else "normal")
        ),
        n,
    )


bg = "#06111e"
white = "#f4faff"
blue = "#60dfd4"
gold = "#ffbd67"
muted = "#acc1d6"


def put(draw, xy, t, n, c=white, b=False, anchor="la"):
    draw.text(xy, t, font=font(n, b), fill=c, anchor=anchor)


def tile(a, minval=-2, maxval=4):
    cm = LinearSegmentedColormap.from_list(
        "sky", ["#030611", "#0d2039", "#204e6e", "#3c989f", "#9ddcd9", "#fffae8"]
    )
    return Image.fromarray(
        cm(np.clip((a - minval) / (maxval - minval), 0, 1), bytes=True)[:, :, :3]
    )


def marker(d, x, y, r):
    for i in range(4):
        d.arc(
            (x - r, y - r, x + r, y + r), i * 90 + 19, i * 90 + 71, fill=gold, width=3
        )


def build(out, cache=None):
    out.mkdir(exist_ok=True, parents=True)
    q = pd.read_csv("responses.csv").query("status=='used'")
    q = q[select(q)]
    if cache:
        bank = np.load(cache / "grid.npz")
        data = {}
        for j in [0, 1, 2]:
            b = np.stack([bank[f"{i}_{j}"] for i in q.id])
            n = np.isfinite(b).sum(0)
            data[str(j)] = (np.nansum(b, axis=0) / np.sqrt(n)).ravel()
            data[f"coverage{j}"] = n.ravel()
        pd.DataFrame(data).to_csv("stack.csv", index=False, float_format="%.4f")
    st = pd.read_csv("stack.csv")
    names = ["Rubin + DECam", "Adding March 2014", "Rubin + VST"]
    imgs = []
    for j in range(3):
        a = st[str(j)].values.reshape(81, 81)
        f = tile(a, -2.5, 4.5).resize((640, 640), Image.Resampling.BICUBIC)
        d = ImageDraw.Draw(f)
        marker(d, 320, 320, 49)
        d.rounded_rectangle([18, 16, 367, 82], 12, fill=bg)
        put(d, (34, 25), "2026 GC24   /   21 IMAGES", 17, blue, True)
        put(d, (34, 48), names[j], 23, white, True)
        d.rounded_rectangle([468, 552, 622, 622], 10, fill=bg)
        put(d, (545, 579), "1 arcsec", 18, white, True, "mm")
        d.line((505, 600, 584, 600), white, 4)
        imgs.append(f)
    imgs[0].save(
        out / "sky.webp",
        save_all=True,
        append_images=imgs[1:],
        quality=80,
        duration=[2300, 1750, 1750],
        loop=0,
    )
    f = Image.new("RGB", (850, 790), bg)
    d = ImageDraw.Draw(f)
    put(d, (46, 37), "2026 GC24     /     PAN-STARRS1  +  SKYMAPPER", 20, blue, True)
    put(d, (44, 85), "Which path does the light follow?", 39, white, True)
    put(d, (46, 151), "Shifted tracks matching or beating the prediction", 25, muted)
    t = pd.read_csv("results.csv").query("sample=='new_pair'")
    rev = pd.read_csv("reverse.csv")
    rng = np.random.default_rng(63019)
    val = 0
    for _, g in q.groupby("night"):
        y = rev[g.id].dropna().to_numpy() / 1000
        val = val + y[rng.choice(len(y), size=65535)].sum(1)
    counts = list(t["ge"]) + [sum(val >= q.z2.sum())]
    for j, (label, n) in enumerate(zip(names, counts)):
        y = 216 + j * 147
        put(d, (46, y), label, 29, white, True)
        put(
            d,
            (797, y + 18),
            f"{n:,}  /  65,535",
            26,
            blue if j == 0 else gold,
            True,
            "rm",
        )
        d.rounded_rectangle((46, y + 57, 799, y + 81), 9, fill="#1d3044")
        d.rectangle(
            (46, y + 57, 46 + round(753 * n / 65535), y + 81),
            fill=blue if j == 0 else gold,
        )
        put(
            d,
            (46, y + 94),
            [
                "Published candidate orbit",
                "Three tentative positions added",
                "DECam positions excluded",
            ][j],
            21,
            muted,
        )
    d.line((46, 665, 800, 665), "#25405b", 2)
    put(
        d,
        (46, 696),
        "21 exposures on 14 dates   ·   fixed sky positions",
        24,
        white,
        True,
    )
    put(
        d,
        (46, 739),
        "Lower is stronger. These ranks apply only to the local sky.",
        22,
        muted,
    )
    f.save(out / "paths.webp", quality=89)


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv) > 2 else None)
