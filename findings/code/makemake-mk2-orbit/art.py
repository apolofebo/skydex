"""Measured cutouts and tests. Uses DejaVu Sans, Pillow, SciPy, NumPy and pandas."""

from replay import *
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import map_coordinates
import sys

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
OUT.mkdir(exist_ok=True, parents=True)
white = "#f5f6f5"
aqua = "#61ebdb"
amber = "#ffbe73"
dim = "#a3bacd"
bg = "#07121f"
grid = "#213248"


def font(n, b=False):
    return ImageFont.truetype("DejaVuSans" + ("-Bold" if b else "") + ".ttf", n)


def label(d, x, y, t, n, col=white, b=False, align="lm"):
    d.text((x, y), t, font=font(n, b), anchor=align, fill=col)


def blink():
    data = np.loadtxt("stamps.csv", delimiter=",").reshape(4, 2, 77, 77)
    e = pd.read_csv("exposures.csv")
    frames = []
    for j, ((res, raw), r) in enumerate(zip(data, obs.tail(4).itertuples())):
        g = e[e.visit == r.visit]
        cd = g[["xx", "xy", "yx", "yy"]].mean().values.reshape(2, 2)
        yy, xx = np.mgrid[:512, :512]
        scale = 1.92 / 512
        east = (255.5 - xx) * scale
        north = (255.5 - yy) * scale
        X, Y = np.linalg.solve(cd, [east.ravel(), north.ravel()]).reshape(2, 512, 512)
        rad = np.hypot(X, Y)
        smooth = lambda im: map_coordinates(im, [Y + 38, X + 38], order=3)
        a = np.clip((np.arcsinh(smooth(res) / 18) + 0.28) / 2.7, 0, 1)
        b = np.clip(np.arcsinh(np.maximum(0, smooth(raw)) / 6500) / 3.5, 0, 1)
        weight = np.clip((rad - 8.0) / 1.4, 0, 1)
        v = a * weight + b * (1 - weight)
        ramp = np.array(
            [
                [4, 9, 19],
                [9, 23, 41],
                [28, 69, 97],
                [69, 146, 164],
                [185, 235, 222],
                [255, 252, 217],
            ]
        )
        rgb = np.stack(
            [np.interp(v, [0, 0.12, 0.29, 0.53, 0.8, 1], col) for col in ramp.T],
            axis=-1,
        )
        im = Image.fromarray(rgb.astype("uint8"))
        d = ImageDraw.Draw(im)
        date = (dt.date(1858, 11, 17) + dt.timedelta(days=r.mjd)).strftime("%d %b %Y")
        label(d, 19, 27, date, 19, white, True)
        label(d, 494, 27, "HST   /   F350LP", 16, dim, False, "rm")
        x = 255.5 - r.east / 1000 / scale
        y = 255.5 - r.north / 1000 / scale
        for t in (0, 90, 180, 270):
            d.arc((x - 24, y - 24, x + 24, y + 24), t + 26, t + 64, fill=amber, width=2)
        label(d, x + 35, y, "MK2", 17, amber, True)
        label(d, 20, 483, "N ↑    E ←", 16, dim)
        for k in range(4):
            d.ellipse(
                (229 + k * 17, 480, 235 + k * 17, 486), aqua if j == k else "#45586c"
            )
        d.line((422, 492, 422 + 0.25 / scale, 492), fill=white, width=3)
        label(d, 455, 475, "0.25″", 16, white, False, "mm")
        frames.append(im)
    frames[0].save(
        OUT / "blink.webp",
        save_all=True,
        append_images=frames[1:],
        duration=1400,
        quality=84,
        method=6,
        loop=0,
    )


def chart():
    im = Image.new("RGB", (760, 760), bg)
    d = ImageDraw.Draw(im)
    label(d, 38, 37, "MAKEMAKE   /   MOON ORBIT", 17, aqua, True)
    label(d, 38, 86, "Two orbits, four new tests", 40, white, True)
    label(d, 39, 135, "2018–19 fits  •  prediction error in milliarcseconds", 22, dim)
    miss = independent()
    x = lambda t: 218 + t * 4.34
    for t in range(0, 101, 25):
        d.line((x(t), 174, x(t), 356), grid, 2)
        label(d, x(t), 375, str(t), 17, dim, False, "mm")
    for k, date in enumerate(
        ["28 Dec 2025", "07 Jan 2026", "08 Mar 2026", "04 Apr 2026"]
    ):
        y = 194 + 47 * k
        label(d, 39, y, date, 20, white)
        aa, bb = miss[:, k]
        d.line((x(aa), y, x(bb), y), "#4b677a", 3)
        for v, c in zip((aa, bb), (aqua, amber)):
            d.ellipse((x(v) - 8, y - 8, x(v) + 8, y + 8), fill=c)
        label(d, x(aa) - 14, y, "%.1f" % aa, 17, aqua, True, "rm")
        label(d, x(bb) + 15, y, "%.1f" % bb, 17, amber, True)
    label(d, 39, 410, "●  Preferred orbit", 19, aqua, True)
    label(d, 337, 410, "●  Mirror solution", 19, amber, True)
    d.line((38, 440, 720, 440), grid, 2)
    label(d, 38, 475, "Closest possible approach on the sky", 28, white, True)
    label(
        d, 39, 515, "All 11 positions  •  Earth view  •  center to center (km)", 20, dim
    )
    f = fit(seeds()[0], offset, u)
    dates, yrs, sight = track()
    jd = lambda y: (dt.date(y, 1, 1) - dt.date(1858, 11, 17)).days
    x = lambda t: 113 + (t - jd(2012)) * 600 / (jd(2028) - jd(2012))
    y = lambda s: 700 - s * 0.027
    for m in (0, 2500, 5000):
        label(d, 100, y(m), f"{m:,}", 17, dim, False, "rm")
        d.line((112, y(m), 713, y(m)), grid, 2)
    for j in [2012, 2016, 2020, 2024, 2028]:
        label(d, x(jd(j)), 725, str(j), 18, dim, False, "mm")
    low = f.x[1] * abs(sight @ pole(f.x))
    pts = [(x(t), y(m)) for t, m in zip(dates, low) if t < jd(2028)]
    d.line(pts, aqua, 4)
    d.line((113, y(900), 713, y(900)), amber, 2)
    label(d, 705, y(900) - 20, "900 km overlap scale", 17, amber, True, "rm")
    im.save(OUT / "orbit.webp", quality=90, method=6)


if __name__ == "__main__":
    blink()
    chart()
