"""Render observations, width predictions and inferred blend colours."""

from check import *
from PIL import Image
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Arc
import datetime

navy = "#081424"
line = "#22374f"
white = "#f4f7ff"
lilac = "#a3b2cf"
blue = "#74b6ff"
gold = "#ffba6f"
mint = "#67e3ce"
rose = "#ff948a"
folder = ROOT.parents[1] / "assets" / ROOT.name
folder.mkdir(exist_ok=True, parents=True)


def fig():
    return Figure(figsize=(6, 6), dpi=180, facecolor=navy)


def text(f, x, y, msg, size=10, col=white, w="normal", ha="left"):
    f.text(x, y, msg, va="center", ha=ha, size=size, color=col, weight=w)


def axis(f, b, grid=True):
    ax = f.add_axes(b, facecolor=navy, axisbelow=True)
    ax.tick_params(colors=lilac, length=0, pad=4, labelsize=9)
    for s in ax.spines.values():
        s.set_color(line)
    if grid:
        ax.grid(True, color=line, lw=0.75)
    return ax


def frame(f, d):
    c = FigureCanvasAgg(f)
    c.draw()
    return Image.fromarray(np.asarray(c.buffer_rgba())[:, :, :3]).resize((d, d), Image.Resampling.LANCZOS)


def animate():
    pix = data("field_pixels")[["i", "r", "g"]].to_numpy().reshape(76, 76, 3)
    v = np.maximum(0, pix - np.median(pix, axis=(0, 1))) / [1.8, 1.35, 0.58]
    view = np.clip(np.arcsinh(3 * v) / 3.85, 0, 1)
    view = np.maximum(view, np.array([0.03, 0.07, 0.13]))
    scans = data("event_scans")
    phot = data("colours")
    bg = phot[phot.t_gaia_d < 3325][["g_mag", "bp_mag", "rp_mag"]].median()
    seq = []
    cm = LinearSegmentedColormap.from_list("heat", [navy, "#193d6b", "#287b9a", mint, "#fff5bd"])
    for visit, g in scans.groupby("epoch"):
        f = fig()
        dt = g.t.mean()
        day = datetime.date(2010, 1, 1) + datetime.timedelta(days=float(dt))
        text(f, 0.052, 0.945, "Arawnisia in three colours", 16, white, "bold")
        text(f, 0.95, 0.944, day.strftime("%d %b %Y"), 10.3, mint, "bold", "right")
        text(f, 0.05, 0.878, "SDSS   /   2003 field", 10.5, lilac, "bold")
        text(f, 0.525, 0.878, "Gaia   /   detector rows", 10.5, lilac, "bold")
        ax = axis(f, [0.05, 0.43, 0.41, 0.41], False)
        ax.imshow(view, origin="lower", extent=(-15, 15, -15, 15), interpolation="bicubic")
        ax.set_xticks([])
        ax.set_yticks([])
        for a in [0, 90, 180, 270]:
            ax.add_patch(Arc((0, 0), 5.2, 5.2, theta1=a - 17, theta2=a + 17, color=gold, lw=1.35))
        ax.plot([-13, -8], [-12, -12], lw=1.4, color=white)
        ax.text(-7, -12, "5″", color=white, size=9, va="center")
        ax.text(-13, 12, "N ↑   E ←", color=white, size=9, va="center")
        ax = axis(f, [0.525, 0.43, 0.423, 0.41], False)
        im = np.full((8, 12), np.nan)
        for _, r in g.iterrows():
            im[int(r.ccd) - 2] = r[["p" + str(k) for k in range(12)]].to_numpy() - r.bg
        ax.imshow(
            np.arcsinh(im / 1300.0), cmap=cm, vmin=0, vmax=3.0, aspect="auto", interpolation="nearest"
        )
        for i in range(7):
            ax.axhline(i + 0.5, lw=1.4, color=navy)
        ax.set_xticks([])
        ax.set_yticks([])
        text(f, 0.05, 0.379, "Flux relative to baseline", 10.6, white, "bold")
        for x, c, name in [(0.57, blue, "BP"), (0.706, mint, "G"), (0.816, rose, "RP")]:
            text(f, x, 0.379, "● " + name, 10.5, c, "bold")
        ax = axis(f, [0.12, 0.128, 0.824, 0.20])
        ax.axvline(dt - 3524.7613, color=gold, lw=1.3)
        for c, k in [(mint, "g_mag"), (rose, "rp_mag"), (blue, "bp_mag")]:
            t = phot.t_gaia_d.to_numpy()
            flux = 10 ** (0.4 * (bg[k] - phot[k].values))
            ok = (t > 3415) & (flux < 2.05)
            ax.scatter(t[ok] - 3524.7613, flux[ok], color=c, s=14, alpha=0.85)
            near = ok & (abs(t - dt) < 1)
            ax.scatter(
                np.median(t[near]) - 3524.7613, np.median(flux[near]), s=65, color=c, ec=navy, lw=0.9
            )
        ax.set(xlim=(-100, 155), ylim=(0.89, 2.06), xticks=[-80, -40, 0, 40, 80, 120], yticks=[1, 1.5, 2])
        text(f, 0.53, 0.056, "Days from the ZTF peak   /   2019", 10.5, lilac, "normal", "center")
        seq.append(frame(f, 512))
    seq[0].save(
        folder / "event.webp",
        save_all=True,
        append_images=seq[1:],
        loop=0,
        duration=[1100, 750, 750, 1500, 750, 750, 750, 1200],
        method=6,
        quality=88,
    )


def plate():
    f = fig()
    t = data("solutions")
    q = best(t[t.label == "blind"])
    text(f, 0.058, 0.95, "How much light comes from the source?", 14, white, "bold")
    text(f, 0.057, 0.895, "Gaia image broadening before the peak", 11, white, "bold")
    text(f, 0.056, 0.842, "●  Observed", 9.5, white, "bold")
    for xx, c, frac in [(0.337, gold, 0.13), (0.524, mint, 0.5), (0.72, blue, 0.89)]:
        text(f, xx, 0.842, "●  " + str(round(100 * frac)) + "%", 10, c, "bold")
    ax = axis(f, [0.121, 0.568, 0.822, 0.233])
    x = np.arange(181)
    X = np.array([np.ones(len(x)), np.sin(np.radians(2 * x)), np.cos(np.radians(2 * x))]).T
    y = X @ Y * 1000
    bars = np.sqrt(((X @ np.cov(v0.T)) * X).sum(axis=1)) * 1000
    ax.fill_between(x, y - bars, y + bars, color=lilac, alpha=0.19, lw=0)
    ax.plot(x, y, color=white, lw=2.5)
    for c, frac in [(gold, 0.13), (blue, 0.89), (mint, 0.5)]:
        ax.plot(x, X @ q.loc[frac, ["B0", "Bs", "Bc"]].values, color=c, lw=2)
    ax.set(xlim=(0, 180), xticks=[0, 30, 60, 90, 120, 150, 180], ylim=(-12, 80), yticks=[0, 20, 40, 60])
    text(f, 0.53, 0.499, "Scan angle (degrees)   /   width in 0.001 pixels", 9.5, lilac, "normal", "center")
    text(f, 0.058, 0.44, "Would the lens resemble local stars?", 11.5, white, "bold")
    z = data("spectral")
    z = z[(z.fs < 0.94) & z.fs.isin([0.13, 0.35, 0.50, 0.65, 0.89])]
    ax = axis(f, [0.121, 0.137, 0.822, 0.254])
    for i, r in enumerate(z.itertuples()):
        ax.plot([i, i], [r.p10, r.p90], lw=8, color="#527499", solid_capstyle="round")
        ax.plot(i, r.p50, "o", color="#c5d9fe", mec=navy, ms=6)
        c = {0.13: gold, 0.50: mint, 0.89: blue}.get(r.fs, white)
        ax.plot(i, r.colour, "D", color=c, ms=8, mec=navy)
    ax.set(
        xlim=(-0.5, 4.5),
        ylim=(0.1, 2.85),
        xticks=np.arange(5),
        xticklabels=["13%", "35%", "50%", "65%", "89%"],
        yticks=[0.5, 1, 1.5, 2, 2.5],
    )
    text(
        f,
        0.058,
        0.061,
        "BP−RP colour     ◆  Implied lens      ●  Field stars, middle 80%",
        9.4,
        white,
        "normal",
    )
    frame(f, 880).save(folder / "comparison.webp", quality=91, method=6)


if __name__ == "__main__":
    animate()
    plate()
