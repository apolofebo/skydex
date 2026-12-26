"""Show the actual cross-correlation peaks and compare the velocity spans."""

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.lines import Line2D

paper = "#faf8f1"
ink = "#192d40"
blue = "#12509c"
red = "#b63c15"
light = "#d7d6cd"
gray = "#526271"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "text.color": ink,
        "axes.labelcolor": ink,
        "xtick.color": gray,
        "ytick.color": gray,
        "axes.facecolor": paper,
        "axes.edgecolor": light,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)
out = (
    Path(__file__).resolve().parents[2]
    / "assets"
    / Path(__file__).resolve().parent.name
)
if not out.exists():
    out = Path(".")


def save(f, n):
    f.savefig(out / n, dpi=142, pil_kwargs={"quality": 88, "method": 6})


def draw():
    v = pd.read_csv("peaks.csv")
    s = pd.read_csv("spans.csv")
    c = pd.read_csv("cross.csv")
    offsets = c.columns.astype(float).values
    cc = c.to_numpy().reshape(len(v), 3, -1).mean(axis=1)
    f = plt.figure(figsize=(13, 8.3), facecolor=paper)
    f.text(
        0.065,
        0.924,
        "APOGEE  DR17      /      GAIA  DR4                                      DOUBLE-LINED BINARIES",
        size=12,
        color=blue,
        weight="bold",
    )
    f.text(
        0.065,
        0.845,
        "Both stars exceed Gaia’s full velocity range",
        size=24,
        weight="bold",
    )
    f.text(
        0.065,
        0.785,
        "Each pair of peaks comes from one infrared spectrum. The taller peak changes sides between visits.",
        color=gray,
        size=13,
    )
    for i, (name, dates) in enumerate(
        [("HD 80234", [1, 7]), ("KIC 7271556", [12, 14])]
    ):
        left = 0.075 + 0.483 * i
        ax = f.add_axes([left, 0.455, 0.39, 0.225])
        q = s.query('method=="combined"').iloc[i]
        ax.set_title(name, loc="left", pad=12, size=16, weight="bold")
        ax.set(
            xlim=(-59, 50),
            ylim=(-0.27, 1.08),
            yticks=[-0.2, 0, 0.2, 0.4, 0.6, 0.8],
            xlabel="Velocity relative to the template (km/s)",
        )
        if i == 0:
            ax.set_ylabel("Cross-correlation")
        ax.grid(axis="y", alpha=0.42, c=light)
        for j, (d, col) in enumerate(zip(dates, [blue, red])):
            a = v.iloc[d]
            ax.plot(
                offsets,
                cc[d],
                lw=2.1,
                color=col,
                ls=["-", "--"][j],
                label=f"MJD {a.mjd:.1f}",
            )
            for peak, mark in [(a.bright0, "o"), (a.faint0, "s")]:
                ax.scatter(
                    peak,
                    np.interp(peak, offsets, cc[d]),
                    marker=mark,
                    color=col,
                    edgecolor=paper,
                    zorder=4,
                    s=60,
                )
        ax.legend(
            frameon=False, fontsize=10, loc="upper right", ncol=2, handlelength=1.5
        )
        b = f.add_axes([left, 0.12, 0.39, 0.19])
        b.set(xlim=(-0.5, 46), ylim=(-0.6, 2.8), xticks=[], yticks=[], frame_on=False)
        for y, (label, val, col) in enumerate(
            [
                ("Gaia orbit, full range", q.limit, gray),
                ("Weaker peak", q.weak, ink),
                ("Stronger peak", q.strong, ink),
            ]
        ):
            b.plot([0, val], [y, y], lw=12, c=col, solid_capstyle="butt")
            b.text(0.5, y, label, color="white", va="center", size=10)
            b.text(
                val + 0.6,
                y,
                f"{val:.1f}",
                weight="bold",
                va="center",
                color=col,
                size=12,
            )
        b.text(0, 2.72, "Velocity change (km/s)", weight="bold", size=13)
    f.text(
        0.074,
        0.056,
        "The full range of a Keplerian velocity is twice its semi-amplitude. Comparing visits assumes that peak strength tracks identity.",
        color=gray,
        size=11,
    )
    save(f, "spans.webp")


if __name__ == "__main__":
    draw()
