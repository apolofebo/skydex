from motion import *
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


bg = "#061121"
white = "#f4faff"
blue = "#66ead5"
gold = "#ffbf69"
muted = "#aec5de"


def put(d, xy, t, n, c=white, b=False, anchor="la"):
    d.text(xy, t, font=font(n, b), fill=c, anchor=anchor)


def tile(a, w):
    cm = LinearSegmentedColormap.from_list(
        "paper", ["#030712", "#101c38", "#2d4d75", "#5489a9", "#90d7df", "#fff6d5"]
    )
    u = gaussian_filter(a, 1.1)
    x = (u - np.nanmedian(u)) / (1.4826 * np.nanmedian(abs(u - np.nanmedian(u))))
    im = Image.fromarray(
        cm(np.clip(np.arcsinh((x + 2.6) / 4) / 1.82, 0, 1), bytes=True)[:, :, :3]
    )
    return im.resize((w, w), Image.Resampling.BICUBIC)


def marker(d, x, y, r, col=gold):
    for i in range(4):
        d.arc((x - r, y - r, x + r, y + r), i * 90 + 23, i * 90 + 67, fill=col, width=3)


def save(out):
    out.mkdir(exist_ok=True, parents=True)
    g, center, s, pred, obs = frames()
    tiles = maps()
    for count, quality in [(10, 75), (9, 63), (8, 55), (7, 52), (6, 47)]:
        movie = []
        w = 540
        ix = np.unique(np.round(np.linspace(0, len(g) - 1, count)).astype(int))
        for j in ix:
            a = tile(tiles[j], w)
            d = ImageDraw.Draw(a)
            x, y = w / 2 - pred[j] * w / 26.26
            marker(d, x, y, 33)
            d.rounded_rectangle((14, 13, 272, 70), 11, fill=bg)
            put(d, (26, 20), "DECam   /   16 MAY 2021", 16, blue, True)
            put(
                d,
                (26, 43),
                g.key.iloc[j][-6:-4]
                + "∶"
                + g.key.iloc[j][-4:-2]
                + "∶"
                + g.key.iloc[j][-2:]
                + "   UTC   ·   VR",
                17,
                white,
                True,
            )
            d.rounded_rectangle((358, 467, 526, 526), 11, fill=bg)
            put(d, (443, 486), "5 arcsec", 17, white, True, "mm")
            d.line((391, 507, 494, 507), white, 3)
            movie.append(a)
        f = out / "blink.webp"
        movie[0].save(
            f,
            save_all=True,
            append_images=movie[1:],
            duration=[900] + [520] * (len(movie) - 2) + [1400],
            loop=0,
            quality=quality,
            method=5,
        )
        if f.stat().st_size < 151500:
            break
    print("blink", len(ix), f.stat().st_size, list(g.key.iloc[ix]))
    a = pd.read_csv("april.csv")
    d0 = Image.new("RGB", (900, 855), bg)
    d = ImageDraw.Draw(d0)
    put(
        d,
        (42, 34),
        "DECam     /     APRIL 2013                                     N ↑     E ←",
        21,
        blue,
        True,
    )
    put(d, (40, 83), "Was the source there a day later?", 41, white, True)
    put(
        d,
        (42, 149),
        "Two nights at the same sky position   ·   12.2″ across",
        24,
        muted,
    )
    for j, night in enumerate(["16", "17"]):
        loc = 40 + j * 420
        b = a.filter(like="c4d_1304" + night).values
        im = tile(np.nanmean(b, axis=1).reshape(51, 51), 400)
        d0.paste(im, (loc, 219))
        marker(d, loc + 200, 419, 52)
        put(d, (loc, 640), night + " April", 29, white, True)
        put(d, (loc + 398, 659), f"{b.shape[1]} exposures", 22, muted, False, "rm")
        put(
            d,
            (loc, 689),
            ["First candidate position", "Same spot revisited"][j],
            24,
            gold if not j else blue,
            True,
        )
    d.line((42, 756, 858, 756), "#34506a", 2)
    put(
        d,
        (42, 784),
        "The next predicted position lies outside this field, near a bright source.",
        22,
        muted,
    )
    d0.save(out / "early.webp", quality=88)


if __name__ == "__main__":
    save(Path(sys.argv[1]))
