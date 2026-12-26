"""Render the two plates from derived tables. North is up and east is left."""

from io import BytesIO

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle
from PIL import Image

from replay import IQ, LINES, ROOT

A = ROOT.parents[1] / "assets" / ROOT.name
A.mkdir(parents=True, exist_ok=True)
bg = "#081521"
fg = "#f0f4f0"
soft = "#a3bfcc"
gold = "#f9bb61"
teal = "#5fecd3"
muted = "#546f89"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "figure.facecolor": bg,
        "axes.facecolor": bg,
        "text.color": fg,
        "axes.labelcolor": soft,
        "xtick.color": soft,
        "ytick.color": soft,
        "axes.edgecolor": muted,
        "axes.spines.right": False,
        "axes.spines.top": False,
    }
)
colors = LinearSegmentedColormap.from_list(
    "contrast",
    [
        (0.0, "#13527a"),
        (0.29, "#081521"),
        (0.48, "#873252"),
        (0.7, "#fd9441"),
        (1.0, "#fffbc7"),
    ],
)
spec = pd.read_csv(ROOT / "spectra.csv")
stamps = pd.read_csv(ROOT / "stamps.csv")
visits = pd.read_csv(ROOT / "visits.csv").set_index("key")
scores = pd.read_csv(ROOT / "scores.csv")
keys = ["jw3", "jw4", "jw5", "jw6"]
dates = ["03 FEB", "04 FEB", "06 FEB", "10 JUN"]


def image(fig):
    out = BytesIO()
    fig.savefig(out, format="png", dpi=100)
    plt.close(fig)
    out.seek(0)
    return Image.open(out).convert("RGB")


def frame(j):
    key = keys[j]
    z = stamps[stamps.key == key]
    fig = plt.figure(figsize=(7.2, 7.2))
    fig.text(
        0.055,
        0.938,
        "JWST   /   NIRSpec     •     3.313 µm",
        color=teal,
        size=13,
        weight="bold",
    )
    fig.text(0.055, 0.875, "Methane near Makemake", size=24, weight="bold")
    fig.text(0.952, 0.938, dates[j] + "  2026", size=13, ha="right", weight="bold")
    ax = fig.add_axes([0.07, 0.188, 0.68, 0.68])
    p = z.pivot(index="dy", columns="dx", values="Q")
    x = p.columns.values * 0.1
    y = p.index.values * 0.1
    im = ax.imshow(
        p.values,
        extent=[x[0] - 0.05, x[-1] + 0.05, y[0] - 0.05, y[-1] + 0.05],
        origin="lower",
        interpolation="bilinear",
        cmap=colors,
        vmin=-0.16,
        vmax=0.39,
    )
    ax.set(xlim=(-0.5, 0.5), ylim=(-0.5, 0.5))
    ax.set_axis_off()
    ax.add_patch(Circle((0, 0), 0.22, ec=fg, lw=1.5, fill=False))
    v = visits.loc[key]
    mx, my = -v.east_mas / 1000, v.north_mas / 1000
    ax.scatter(mx, my, marker="+", s=240, color=teal, lw=2.3)
    ax.plot([-0.44, -0.24], [-0.437, -0.437], color=fg, lw=2.5)
    ax.text(-0.34, -0.405, "0.2″", size=13, ha="center")
    ax.text(0.46, 0.425, "N ↑", size=13, ha="right")
    fig.text(0.78, 0.78, "Excess", size=13, weight="bold")
    fig.text(0.78, 0.744, "µJy / pixel", size=12, color=soft)
    cb = fig.colorbar(
        im, cax=fig.add_axes([0.79, 0.33, 0.028, 0.38]), ticks=[-0.1, 0, 0.1, 0.2, 0.3]
    )
    cb.ax.tick_params(labelsize=12, length=0, pad=6)
    cb.outline.set_visible(False)
    fig.text(0.065, 0.12, "○   Makemake aperture", size=14)
    fig.text(0.541, 0.12, "+   Predicted moon", size=14, color=teal)
    fig.text(
        0.065,
        0.057,
        "Continuum removed     /     0.1″ pixels, interpolated",
        color=soft,
        size=13,
    )
    return image(fig)


def spectra():
    fig = plt.figure(figsize=(9.2, 8.6))
    fig.text(
        0.078,
        0.938,
        "MAKEMAKE      /      JWST  G395H      /      2026",
        color=teal,
        size=15,
        weight="bold",
    )
    fig.text(0.078, 0.869, "The peak returns on four dates", size=27, weight="bold")
    fig.text(
        0.078,
        0.82,
        "Central 0.22″ radius   •   flux density in µJy",
        size=15,
        color=soft,
    )
    for j, k in enumerate(keys):
        ax = fig.add_axes(
            [0.16 + 0.455 * (j % 2), 0.622 - 0.208 * (j // 2), 0.338, 0.158]
        )
        z = spec[(spec.key == k) & (spec.um > 3.302) & (spec.um < 3.324)]
        x = (z.um.values - LINES[IQ]) * 1000
        y = z.r22.values
        b = (abs(x) >= 2) & (abs(x) < 4)
        ax.axvspan(-2, 2, color=gold, alpha=0.18)
        ax.plot(x, y, color=fg, lw=1.7)
        ax.scatter(x[b], y[b], color=teal, s=24, zorder=4)
        ax.plot(
            [-3.8, 3.8],
            np.polyval(np.polyfit(x[b], y[b], 1), [-3.8, 3.8]),
            color=teal,
            lw=1.6,
            ls="--",
        )
        ax.set(xlim=(-9, 9), ylim=(3, 11.5), xticks=[-8, 0, 8], yticks=[4, 7, 10])
        ax.tick_params(labelsize=12)
        ax.text(
            0.02,
            0.86,
            dates[j],
            transform=ax.transAxes,
            size=13,
            weight="bold",
            color=gold,
        )
    fig.text(
        0.56, 0.347, "Offset from 3.31283 µm  (nm)", size=14, ha="center", color=soft
    )
    fig.text(0.078, 0.266, "Nine more methane groups", size=20, weight="bold")
    fig.text(
        0.078,
        0.222,
        "Mean excess across the four dates, excluding the central peak",
        size=13,
        color=soft,
    )
    ax = fig.add_axes([0.125, 0.081, 0.826, 0.112])
    table = pd.read_csv(ROOT / "lines.csv").iloc[:, 1:].to_numpy()
    keep = np.arange(10) != IQ
    ax.bar(np.arange(9), table[:, keep].mean(axis=0), width=0.54, color=teal)
    ax.set(ylim=(0, 0.85), yticks=[0, 0.4, 0.8])
    ax.set_xticks(np.arange(9), [f"{k:.3f}" for k in LINES[keep]])
    ax.tick_params(labelsize=11, length=0, pad=5)
    ax.set_ylabel("µJy", size=13)
    ax.set_xlabel("Wavelength  (µm)", size=12)
    return image(fig)


if __name__ == "__main__":
    frames = [frame(j) for j in range(4)]
    frames[0].save(
        A / "line.webp",
        save_all=True,
        append_images=frames[1:],
        duration=1800,
        loop=0,
        quality=86,
        method=6,
    )
    spectra().save(A / "spectra.webp", quality=90, method=6)
