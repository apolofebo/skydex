"""Regenerate both figures from the supplied measured data."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
import numpy as np
import pandas as pd

D = Path(__file__).resolve().parent
out = D.parent.parent / "assets" / D.name
out.mkdir(parents=True, exist_ok=True)
ink, muted, gold, mint, bg, grid = (
    "#f1f5fb",
    "#b6cad7",
    "#ffb968",
    "#62e4d0",
    "#0c2132",
    "#334757",
)
plt.rcParams.update(
    {
        "font.size": 12,
        "text.color": ink,
        "xtick.color": muted,
        "ytick.color": muted,
        "axes.labelcolor": ink,
        "axes.facecolor": bg,
        "figure.facecolor": bg,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
    }
)


def frame(kicker, title):
    fig = plt.figure(figsize=(9.2, 6.7))
    fig.text(0.063, 0.935, kicker, color=mint, fontsize=11, weight="bold")
    fig.text(0.063, 0.858, title, fontsize=22, weight="bold")
    return fig


def box(rect):
    ax = plt.gcf().add_axes(rect)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, pad=6)
    ax.grid(axis="y", color=grid)
    return ax


def finish(fig, name):
    fig.savefig(
        out / name, dpi=140, pil_kwargs={"quality": 94, "method": 6, "exact": True}
    )
    plt.close(fig)


b = pd.read_csv(D / "bins.csv").iloc[:6]
t = pd.read_csv(D / "dr2.csv")
f = frame(
    "FAST    /    ALFALFA       •       2,393 BROAD H I LINES",
    "The width gap grows with redshift",
)
f.text(
    0.064, 0.798, "Median FAST / Arecibo width at half peak", color=muted, fontsize=14
)
ax = box([0.135, 0.225, 0.816, 0.495])
ax.set(
    xlim=(0, 17999),
    ylim=(0.824, 1.037),
    xticks=np.arange(0, 18000, 3000),
    yticks=[0.85, 0.90, 0.95, 1.00],
)
ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
ax.set_xlabel("Arecibo recession velocity  (km/s)", labelpad=10)
x = b.median_cz
xx = np.arange(18000)
ax.plot(xx, (1 + xx / 299792.458) ** -2, ls="--", color=muted, lw=1.6)
ax.axhline(1, lw=0.9, color=muted, ls=":")
ax.errorbar(
    x,
    b["median"],
    yerr=[b["median"] - b.p16, b.p84 - b["median"]],
    fmt="o",
    lw=1.4,
    capsize=4,
    color=gold,
    ms=8,
    mec=bg,
)
ax.plot(x, b.mapped, "D", ms=8, color=mint, mec=bg)
ax.text(7550, 1.015, "After multiplying FAST by (1 + z)²", color=mint, weight="bold")
ax.text(9430, 0.857, "As published", color=gold, weight="bold")
ax.text(3200, 0.875, "Expected ratio   (1 + z)⁻²", color=muted)
ax.annotate(
    "",
    xy=(6710, 0.954),
    xytext=(6660, 0.893),
    arrowprops=dict(arrowstyle="->", color=muted),
)
for a, n in zip(x, b["count"]):
    ax.text(a, 0.826, str(n), color=muted, ha="center", fontsize=10)
f.text(
    0.064,
    0.037,
    "Bars span the 16th to 84th percentiles. Counts appear beneath each bin.",
    color=muted,
)
finish(f, "widths.webp")

s = pd.read_csv(D / "example.csv")
r = pd.read_csv(D / "edges.csv").query("AGCNr==5632").iloc[0]
a = t.query("AGCNr==5632").iloc[0]
C, NU = 299792.458, 1420.40575177
f = frame(
    "AGC 5632    /    FASHI 20260087954       •       ARECIBO 21 CM SPECTRUM",
    "One frequency interval, two widths",
)
ax = box([0.126, 0.42, 0.825, 0.361])
ax.set_ylabel("Flux density  (mJy)", labelpad=7)
ax.set(
    xlim=(1362.95, 1365.78),
    ylim=(-2, 24),
    xticks=np.arange(1363, 1366, 0.5),
    yticks=[0, 5, 10, 15, 20],
)
ax.ticklabel_format(axis="x", style="plain", useOffset=False)
ax.set_xlabel("Frequency  (MHz)", labelpad=6)
ax.fill_between(s.MHz, s.mJy, 0, color=mint, alpha=0.13)
ax.plot(s.MHz, s.mJy, color=mint, lw=2)
ax.axhline(0, color=muted, lw=0.7)
for x, y in [(r.blue, r.blue_level), (r.red, r.red_level)]:
    ax.vlines(x, 0, 21, color=gold, ls=":", lw=1.4)
    ax.plot(x, y, "o", ms=8, color=gold, mec=bg)
ax.annotate(
    "",
    xy=(r.blue, 21),
    xytext=(r.red, 21),
    arrowprops=dict(arrowstyle="<->", color=gold),
)
ax.text(
    (r.blue + r.red) / 2,
    21.05,
    f"{r.blue - r.red:.3f} MHz",
    color=gold,
    va="center",
    ha="center",
    weight="bold",
    bbox=dict(fc=bg, ec="none", pad=3),
)
for x, label in [
    (0.062, "Scale"),
    (0.325, "From Arecibo edges"),
    (0.69, "Catalog width"),
]:
    f.text(x, 0.227, label, fontsize=11, color=muted)
for i, (key, w, lab) in enumerate(
    [
        ("Radio", C * (r.blue - r.red) / NU, f"FAST   {a.W_50:.2f}"),
        ("Optical", C * NU * (1 / r.red - 1 / r.blue), f"ALFALFA   {a.W50:.0f}"),
    ]
):
    yy = 0.162 - i * 0.063
    f.text(0.062, yy, key, weight="bold", fontsize=14)
    f.text(0.325, yy, f"{w:.1f} km/s", weight="bold", color=gold, fontsize=14)
    f.text(0.69, yy, lab + " km/s", fontsize=13)
f.text(
    0.062,
    0.028,
    "Gold marks each outer half-peak crossing in the smoothed ALFALFA profile.",
    color=muted,
)
finish(f, "spectrum.webp")
