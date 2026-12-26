"""Rebuild both figures from the included resampled science pixels."""

from blink import *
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


bg = "#060e20"
white = "#eff6ff"
mint = "#74ffdf"
gold = "#ffd487"
muted = "#aec4df"


def put(d, xy, t, n, c=white, b=False, anchor="la"):
    d.text(xy, t, font=font(n, b), fill=c, anchor=anchor)


def tile(a, w, smooth=1.1):
    cm = LinearSegmentedColormap.from_list(
        "sky", ["#050819", "#0d1731", "#273758", "#7086ad", "#b7eff5", "#fff5cc"]
    )
    v = gaussian_filter(a, smooth)
    x = (v - np.nanmedian(v)) / (1.4826 * np.nanmedian(abs(v - np.nanmedian(v))))
    im = Image.fromarray(
        cm(np.clip(np.arcsinh((x + 1.35) / 2.4) / 1.86, 0, 1), bytes=True)[:, :, :3]
    )
    return im.resize((w, w), Image.Resampling.BICUBIC)


def mark(d, x, y, r, col=gold):
    for i in range(4):
        d.arc((x - r, y - r, x + r, y + r), i * 90 + 21, i * 90 + 69, fill=col, width=3)


out = Path(sys.argv[1])
out.mkdir(exist_ok=True, parents=True)
movie = []
for j, im in enumerate(images()):
    w = 650
    a = tile(im, w, 1.05)
    d = ImageDraw.Draw(a)
    x, y = w / 2 - pred[j] * w / 75.96
    mark(d, x, y, 31)
    d.rounded_rectangle((16, 16, 274, 91), 14, fill=bg)
    put(d, (32, 27), "2026 EP148" if ep else "2016 GA369", 23, white, True)
    date = (["03 FEB 2013", "04 FEB 2013"] if ep else ["11 MAY 2018", "12 MAY 2018"])[j]
    put(d, (32, 59), date + "   /   " + q.band.iloc[j], 18, mint, True)
    d.rounded_rectangle((469, 562, 635, 634), 12, fill=bg)
    put(d, (552, 584), "10 arcsec", 18, white, True, "mm")
    d.line((509, 610, 595, 610), white, 3)
    d.rounded_rectangle((16, 567, 235, 631), 11, fill=bg)
    put(d, (32, 577), "BLANCO   /   DECam", 17, mint, True)
    put(d, (32, 601), "NORTH ↑     EAST ←", 17, white, True)
    inset = map_coordinates(
        im,
        np.mgrid[-22:23, -22:23] + (105 - pred[j][::-1] / 0.36)[:, None, None],
        order=1,
    )
    d.rounded_rectangle((448, 17, 632, 201), 9, fill=bg, outline=gold, width=2)
    a.paste(tile(inset, 166, 1.05), (457, 26))
    mark(d, 540, 109, 30)
    d.rounded_rectangle((487, 175, 593, 205), 7, fill=bg)
    put(d, (540, 190), "16″ detail", 16, gold, True, "mm")
    movie.append(a)
for quality in [90, 78, 68, 58, 48]:
    f = out / "blink.webp"
    movie[0].save(
        f,
        save_all=True,
        append_images=movie[1:],
        loop=0,
        duration=1400,
        quality=quality,
        method=5,
    )
    if f.stat().st_size < 151000:
        break
print("blink", f.stat().st_size)


def pixel(k):
    p = pd.concat([pd.read_csv(f) for f in Path().glob("pixels_*.csv")], axis=1)
    return p[k].values.reshape(81, 81)


if ep:
    f = Image.new("RGB", (950, 1034), bg)
    d = ImageDraw.Draw(f)
    put(
        d,
        (44, 36),
        "DECam    /    FEBRUARY 2013                              N ↑    E ←",
        22,
        mint,
        True,
    )
    put(d, (41, 82), "Four nights on the predicted path", 43, white, True)
    put(
        d, (44, 151), "2026 EP148    ·    Each field is 16.2 arcseconds wide", 24, muted
    )
    for j, k in enumerate(
        ["130202_084922", "130203_063206", "130204_065610", "130207_070949"]
    ):
        x = 44 + (j % 2) * 443
        y = 213 + (j // 2) * 400
        a = pixel("c4d_" + k)
        f.paste(tile(a, 366), (x + 27, y))
        mark(d, x + 210, y + 183, 47)
        d.rounded_rectangle((x + 36, y + 10, x + 197, y + 55), 10, fill=bg)
        put(
            d,
            (x + 50, y + 19),
            k[4:6] + " FEB   /   " + ("z", "z", "i", "r")[j],
            21,
            mint,
            True,
        )
else:
    f = Image.new("RGB", (960, 990), bg)
    d = ImageDraw.Draw(f)
    put(
        d,
        (43, 40),
        "DECam    /    BROAD VR FILTER                              N ↑    E ←",
        21,
        mint,
        True,
    )
    put(d, (40, 92), "Three paths across the Kuiper belt", 42, white, True)
    put(
        d,
        (43, 157),
        "The brackets follow the prediction in each 16.2″ field.",
        24,
        muted,
    )
    for j, (pair, label, dates) in enumerate(
        [
            ("2016GA369", "2016 GA369   +   2026 DL67", "11–12 May 2018"),
            ("2016FR203", "2016 FR203   +   2026 GY131", "25 March 2017"),
            ("2026EV129", "2017 BU236   +   2026 EV129", "11–12 May 2018"),
        ]
    ):
        os.chdir(root / pair)
        a = pd.read_csv("images.csv")
        a = a[a.band == "VR"].sort_values("mjd")
        y = 215 + j * 248
        for l, k in enumerate([a.key.iloc[0], a.key.iloc[-1]]):
            x = 42 + l * 238
            f.paste(tile(pixel(k), 220, 1.65), (x, y))
            mark(d, x + 110, y + 110, 29)
        put(d, (535, y + 48), label, 22, white, True)
        put(d, (535, y + 92), dates, 22, muted)
        put(
            d,
            (535, y + 134),
            ("Two nights", "One night", "Prior link by J. Mifflin")[j],
            21,
            mint,
            True,
        )
for quality in [90, 80, 68, 55]:
    dst = out / "nights.webp"
    f.save(dst, quality=quality, method=5)
    if dst.stat().st_size < 151000:
        break
print("fields", dst.stat().st_size)
