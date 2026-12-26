"""Display numerical HST cutouts and summary diagnostics. No aesthetic rescaling enters the tests."""

import numpy as np, pandas as pd
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Arc
from scipy.ndimage import gaussian_filter, map_coordinates
from PIL import Image
from benchmark import dframes, d, matrix, X, Y

gold = "#ffcd74"
teal = "#4bd6c6"
muted = "#a5bdd2"
light = "#f3f7fa"
bg = "#071625"
cm = LinearSegmentedColormap.from_list(
    "flux",
    [
        "#030b15",
        "#0c233f",
        "#1c4e76",
        "#5cbac2",
        "#ccf0d9",
        "#fff5bb",
        "#ffe294",
        "#fffef0",
    ],
)


def package(fig):
    fig.canvas.draw()
    im = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy())
    plt.close(fig)
    return im


def draw(root):
    out = root.parents[1] / "assets" / root.name
    out.mkdir(exist_ok=True, parents=True)
    M = matrix(d[d.visit == "j9fs07"].iloc[0])
    n, e = np.mgrid[0.40:-0.40:800j, 0.40:-0.40:800j]
    u, v = (np.linalg.inv(M) @ np.vstack([e.ravel(), n.ravel()])).reshape(2, *e.shape)
    a = 0.22 * np.sin(np.radians(321))
    b = 0.22 * np.cos(np.radians(321))
    rows = dframes()
    k, keys, x, y, f, c, z, keep = next(s for s in rows if s[0] == "2003AZ84")
    ref = np.median([s[5] for s in rows if s[0] != k], 0)
    pred = map_coordinates(ref, [Y + 32 - y, X + 32 - x], order=3)
    clean = np.where(keep, z.mean(0), z.min(0))
    sm = gaussian_filter(clean, 0.5)
    rem = gaussian_filter(clean - pred, 0.55)
    frames = []
    for lab, img, scale, level in [
        ("F606W", sm, 0.00011, 6.4),
        ("Glare removed", rem, 0.000085, 3.9),
    ]:
        p = map_coordinates(img, [v + y + 32, u + x + 32], order=3)
        val = np.arcsinh(p / scale) / level
        fig = plt.figure(figsize=(8, 8), dpi=100, facecolor=bg)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.axis("off")
        ax.imshow(
            val,
            extent=(0.4, -0.4, -0.4, 0.4),
            cmap=cm,
            vmin=-0.24,
            vmax=1,
            origin="upper",
        )
        for i in range(4):
            ax.add_patch(
                Arc(
                    (a, b),
                    0.151,
                    0.151,
                    theta1=17 + i * 90,
                    theta2=73 + i * 90,
                    color=gold,
                    lw=2.3,
                )
            )
        ax.text(
            0.5,
            0.085,
            lab,
            transform=ax.transAxes,
            ha="center",
            va="center",
            color=light,
            size=21,
            weight="bold",
            bbox=dict(
                boxstyle="round,pad=.4",
                facecolor="#041427",
                edgecolor="none",
                alpha=0.80,
            ),
        )
        frames.append(package(fig))
    frames[0].save(
        out / "achlys.webp",
        save_all=True,
        append_images=frames[1:],
        quality=87,
        method=6,
        loop=0,
        duration=[1750, 2050],
    )
    plt.rcParams.update(
        {
            "text.color": light,
            "font.family": "DejaVu Sans",
            "axes.labelcolor": muted,
            "xtick.color": muted,
            "ytick.color": muted,
            "axes.edgecolor": muted,
            "axes.facecolor": bg,
            "font.size": 13,
        }
    )
    fig = plt.figure(figsize=(12, 9.8), dpi=110, facecolor=bg)
    fig.text(
        0.08, 0.936, "HUBBLE   /   2005 – 2007", color=teal, weight="bold", size=13
    )
    fig.text(0.08, 0.876, "A second test of the Achlys signal", size=28, weight="bold")
    fig.text(
        0.08,
        0.826,
        "2005    ·    How much light matched a shifted copy of the primary?",
        size=16,
        weight="bold",
    )
    q = pd.read_csv("sensitivity.csv").query("target=='2003AZ84'").copy()
    q["fit"] = q[["clean1", "clean2"]].min(1) * 100
    g = q.pivot(index="field", columns="channel", values="fit")
    ax = fig.add_axes([0.15, 0.505, 0.76, 0.26])
    ax.axvline(0, lw=0.9, color="#395771")
    ax.axhline(0, lw=0.9, color="#395771")
    ax.scatter(g.direct, g.prism, c=teal, alpha=0.87, s=70)
    t = g.loc["2003AZ84"]
    ax.scatter(t.direct, t.prism, s=160, c=gold, zorder=4)
    ax.text(
        t.direct - 0.026,
        t.prism - 0.015,
        "Achlys",
        ha="right",
        va="center",
        size=14,
        color=gold,
        weight="bold",
    )
    ax.text(
        0.04, 0.84, "14 comparison fields", color=teal, transform=ax.transAxes, size=13
    )
    ax.set(xlabel="Direct images (%)", ylabel="Prism images (%)")
    fig.text(
        0.08,
        0.374,
        "2007    ·    How often did the later camera find a simulated moon?",
        size=16,
        weight="bold",
    )
    ax2 = fig.add_axes([0.15, 0.134, 0.76, 0.19])
    s = pd.read_csv("inject.csv")
    s = s[s.visit.str.startswith("u")]
    s["got"] = s.max_paired >= 4
    t = s.groupby("sep").got.sum()
    ax2.bar(
        t.index,
        t.values,
        width=0.039,
        color=[gold if x == 0.22 else "#298888" for x in t.index],
    )
    for xx, yy in t.items():
        ax2.text(xx, yy + 5, str(yy), ha="center", size=13, weight="bold")
    ax2.set(
        xlim=(0.115, 0.545),
        ylim=(0, 120),
        xticks=t.index,
        yticks=[0, 40, 80, 120],
        xlabel="Separation from Achlys (arcseconds)",
        ylabel="Found in 120 tests",
    )
    for w in [ax, ax2]:
        w.spines["top"].set_visible(False)
        w.spines["right"].set_visible(False)
    fig.text(
        0.08,
        0.030,
        "Each dot uses the weaker fit of two exposures per mode. Simulated moons have 1% of the primary’s light.",
        color=muted,
        size=12,
    )
    package(fig).save(out / "controls.webp", quality=93, method=6)


if __name__ == "__main__":
    draw(Path(__file__).resolve().parent)
