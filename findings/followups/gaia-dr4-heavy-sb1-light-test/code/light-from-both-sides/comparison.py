"""Which luminous controls escape the screen?"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ink = "#f4f8ff"
grey = "#afc3dc"
aqua = "#66e3d0"
amber = "#ffbe73"
panel = "#101c31"
plt.rcParams.update(
    {
        "font.size": 12,
        "text.color": ink,
        "axes.labelcolor": grey,
        "xtick.color": grey,
        "ytick.color": grey,
        "axes.facecolor": panel,
        "axes.edgecolor": "#39516d",
    }
)
fig = plt.figure(figsize=(13.5, 8.4), facecolor="#0a1324")
fig.text(
    0.065,
    0.924,
    "GAIA DR4    /    APOGEE DR16    /    TESS",
    weight="bold",
    color=aqua,
    size=13,
)
fig.text(
    0.065, 0.842, "When a second source of light goes unflagged", size=25, weight="bold"
)
fig.text(
    0.065,
    0.785,
    "Each line runs from the measured orbit-size ratio to its maximum inside the error box.",
    color=grey,
    size=14,
)
a = pd.read_csv("reversals.csv")
a = a[(a["sample"] == "DR16_reversals_sum") & a.consistent].sort_values("r3")
b = pd.read_csv("crossmatch.csv")
b = (
    b[b.grade.notna()]
    .sort_values("maximum_k3")
    .rename(columns={"ratio": "r", "maximum_k3": "r3"})
)
for i, g in enumerate([a, b]):
    ax = fig.add_axes([[0.075, 0.164, 0.36, 0.515], [0.605, 0.435, 0.348, 0.244]][i])
    ax.set_title(
        ["25 double-lined binaries", "6 triple candidates"][i],
        loc="left",
        size=15,
        weight="bold",
        pad=13,
    )
    ax.axvline(1, ls="--", color=ink, lw=1.15)
    for j, p in enumerate(g.itertuples()):
        c = aqua if p.r3 < 1 else amber
        ax.plot([p.r, p.r3], [j, j], lw=1.8, c=c, alpha=0.75)
        ax.scatter(p.r, j, color=c, s=33)
        ax.scatter(p.r3, j, color=c, s=83, marker="|")
    ax.set(
        xlim=(0, max(1.4, g.r3.max() * 1.08)),
        ylim=(-0.9, len(g) - 0.1),
        yticks=[],
        xlabel="Photocentre orbit / inferred stellar orbit",
    )
    ax.grid(axis="x", alpha=0.13)
    if i:
        ax.set_yticks(range(6), ["TIC " + str(int(t)) for t in g.tic], size=10)
        for tick, f in zip(ax.get_yticklabels(), g.flag_k3):
            tick.set_color(aqua if f else amber)
fig.text(
    0.503,
    0.292,
    "Unflagged at the conservative threshold",
    weight="bold",
    size=14,
    color=amber,
)
fig.text(0.503, 0.240, "15 of 25  •  APOGEE sees both stars move.", size=13)
fig.text(0.503, 0.193, "4 of 6  •  TESS sees an eclipse clock shift.", size=13)
fig.text(
    0.503,
    0.105,
    "Only the teal intervals stay below one. The samples\nhave very different spectroscopic mass functions.",
    size=11,
    color=grey,
    linespacing=1.6,
)
fig.text(
    0.075,
    0.044,
    "Gaia / DPAC   ·   Kounkel et al. (2021)   ·   Boubée (2026)   ·   Three quoted errors per parameter",
    color=grey,
    size=10,
)
out = (
    Path(__file__).resolve().parents[2]
    / "assets"
    / Path(__file__).resolve().parent.name
)
fig.savefig(out / "controls.webp", dpi=130, pil_kwargs={"quality": 87})
