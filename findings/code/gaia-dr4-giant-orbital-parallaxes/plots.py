"""Figures from measured velocities, orbit sizes and angular parallaxes."""

import matplotlib.pyplot as plt
import matplotlib.ticker as ticks
import pandas as pd
import numpy as np
from pathlib import Path
from PIL import Image
import io

ROOT = (
    Path(__file__).resolve().parents[2]
    / "assets"
    / Path(__file__).resolve().parent.name
)
ink = "#14283c"
muted = "#415870"
blue = "#245caf"
red = "#b54b1a"
teal = "#007467"
line = "#d5dbde"
paper = "#fbfaf6"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 12.0,
        "axes.spines.right": False,
        "axes.spines.top": False,
        "axes.labelcolor": ink,
        "axes.edgecolor": line,
        "xtick.color": muted,
        "ytick.color": muted,
        "text.color": ink,
        "axes.facecolor": paper,
        "figure.facecolor": paper,
        "axes.titleweight": "bold",
        "xtick.labelsize": 11,
        "ytick.labelsize": 11,
    }
)


def save(f, name):
    b = io.BytesIO()
    f.savefig(b, format="png", dpi=150)
    im = Image.open(b).convert("RGB")
    for q in (92, 88, 84, 80, 76):
        im.save(ROOT / name, quality=q, method=6)
        if (ROOT / name).stat().st_size < 148000:
            break
    plt.close(f)


def canvas(top, title, subtitle):
    f = plt.figure(figsize=(12.5, 7.6))
    f.text(0.069, 0.922, top, size=12, weight="bold", color=blue)
    f.text(0.069, 0.834, title, size=23, weight="bold")
    f.text(0.069, 0.777, subtitle, size=13, color=muted)
    return f


def label(ax, s):
    ax.text(0, 1.06, s, transform=ax.transAxes, weight="bold", fontsize=14, va="bottom")
    ax.set_axisbelow(True)


def hero():
    x = pd.read_csv("catalog.csv")
    s = pd.read_csv("speeds.csv")
    f = canvas(
        "GAIA DR4     /     GIANT BINARIES                                   DISTANCE SCALE",
        "How far away are the fastest binaries?",
        "A larger parallax brings the stars closer. The same motion across the sky then implies a lower speed.",
    )
    a = f.add_axes([0.085, 0.219, 0.396, 0.435])
    b = f.add_axes([0.566, 0.219, 0.385, 0.435])
    label(a, "8,101 giants with measured orbits")
    bins = np.arange(-96, 153, 6)
    a.axvline(0, color=ink, lw=1.15, ls="--")
    for d, c, lab in [(x.delta, red, "Raw"), (x.resid, blue, "Corrected")]:
        count, edges = np.histogram(d, bins)
        a.stairs(count, edges, fill=True, color=c, alpha=0.16)
        a.stairs(count, edges, color=c, label=lab, lw=1.8)
    a.set_ylabel("Binaries per 6 µas bin")
    a.set_xlabel("Orbital minus catalogue parallax (µas)", labelpad=8)
    a.set_xlim(-85, 146)
    a.set_xticks([-80, -40, 0, 40, 80, 120])
    a.grid(axis="y", color=line, lw=0.6)
    a.legend(frameon=False, loc="upper right", fontsize=10, handlelength=1.5)
    label(b, "11 above 500 km/s before correction")
    y = np.arange(len(s))[::-1]
    for iy, r in zip(y, s.itertuples()):
        b.plot(
            [min(r.v_orbit, r.v_corrected), r.v_raw], [iy, iy], color="#bfcbd1", lw=1.6
        )
    b.axvline(500, color=ink, lw=1.15, ls="--")
    b.scatter(s.v_raw, y, c=red, s=53, label="Raw", zorder=3, ec=paper)
    b.scatter(s.v_corrected, y, c=blue, s=56, label="Corrected", zorder=3, ec=paper)
    b.scatter(
        s.v_orbit, y, marker="D", c=teal, s=39, label="Orbital", zorder=4, ec=paper
    )
    b.set_xlim(289, 646)
    b.set_ylim(-0.7, 12.45)
    b.set_yticks([])
    b.set_xlabel("Galactocentric speed (km/s)", labelpad=8)
    b.set_xticks([300, 400, 500, 600])
    b.legend(
        loc="upper center",
        ncol=3,
        frameon=True,
        facecolor=paper,
        edgecolor=paper,
        framealpha=1,
        fontsize=10,
        handlelength=0.95,
        columnspacing=1,
    )
    f.text(
        0.07,
        0.092,
        "The corrected distances use Gaia’s tentative parallax bias. Orbital estimates assume the visible giant supplies the light.",
        size=11.7,
        color=muted,
    )
    f.text(
        0.07,
        0.046,
        "Each row on the right is one binary. The field shows the top one. Distant tails of the histogram lie outside the plot.",
        size=11.7,
        color=muted,
    )
    save(f, "scale.webp")


def sdss():
    d = pd.read_csv("infrared.csv")
    z = d[d.dp >= 1]
    a = d[d.dp >= 5]
    f = canvas(
        "SDSS DR17    /    APOGEE                                     INDEPENDENT VELOCITIES",
        "Do the stars move as Gaia predicts?",
        "For each binary, the Gaia orbit selects two infrared visits before their measured velocities enter the test.",
    )
    ax = f.add_axes([0.092, 0.217, 0.372, 0.437])
    bx = f.add_axes([0.578, 0.217, 0.364, 0.437])
    label(ax, "Velocity changes in 109 binaries")
    ax.plot([0, 39], [0, 39], color=muted, ls="--", lw=1.2)
    ax.scatter(z.dp, z.dv, c=blue, alpha=0.74, s=39, edgecolor=paper, lw=0.6)
    ax.set_xlim(0, 38)
    ax.set_ylim(0, 38)
    ax.set_xlabel("Predicted change (km/s)", labelpad=8)
    ax.set_ylabel("APOGEE change (km/s)")
    ax.grid(color=line, lw=0.65)
    ax.text(
        0.05,
        0.912,
        "All 109 have the expected sign.",
        transform=ax.transAxes,
        fontsize=11,
        color=ink,
    )
    label(bx, "Using the infrared velocity scale")
    for key, c, l in [("diff", red, "Raw"), ("residual", blue, "Corrected")]:
        values = np.sort(abs(a[key].values))
        bx.step(
            np.r_[0, values],
            np.arange(len(values) + 1) / len(values),
            where="post",
            color=c,
            lw=2.1,
            label=l,
        )
        bx.scatter([np.median(values)], [0.5], s=69, c=c, edgecolor=paper, zorder=4)
        bx.text(
            np.median(values) + 3,
            0.455,
            f"{np.median(values):.1f}",
            color=c,
            weight="bold",
        )
    bx.axhline(0.5, color=muted, ls="--", lw=1)
    bx.set_xlim(0, 140)
    bx.set_ylim(0, 1.05)
    bx.set_xlabel("Absolute parallax difference (µas)", labelpad=8)
    bx.set_ylabel("Fraction within this difference")
    bx.yaxis.set_major_formatter(ticks.PercentFormatter(1))
    bx.legend(loc="lower right", frameon=False, fontsize=11)
    f.text(
        0.07,
        0.092,
        "Left, predicted change ≥1 km/s. Right, 53 binaries spanning at least 5 km/s in the model. Dots mark median differences.",
        size=11.7,
        color=muted,
    )
    f.text(
        0.07,
        0.046,
        "Only the velocity scale changes. The period, shape, inclination and angular orbit still come from Gaia.",
        size=11.7,
        color=muted,
    )
    save(f, "infrared.webp")


if __name__ == "__main__":
    hero()
    sdss()
