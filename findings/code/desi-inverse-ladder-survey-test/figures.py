"""Generate both plots, and optionally regenerate two archival finder charts."""

import sys
from pathlib import Path
from build import fetch
from PIL import Image, ImageFilter
import numpy as np, pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.special import ndtr

root = Path(__file__).resolve().parent
out = Path(sys.argv[1])
out.mkdir(exist_ok=True, parents=True)
bg = "#071729"
fg = "#f1f5fb"
gray = "#adc1d4"
grid = "#263d54"
coral = "#ffb05f"
mint = "#64e6cf"
purple = "#b9a2fb"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11.8,
        "axes.facecolor": bg,
        "figure.facecolor": bg,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
        "axes.labelcolor": gray,
        "xtick.color": gray,
        "ytick.color": gray,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "text.color": fg,
        "axes.axisbelow": True,
    }
)


def write(x, y, s, size=12, color=fg, b=False, ha="left"):
    fig.text(
        x,
        y,
        s,
        fontsize=size,
        color=color,
        weight="bold" if b else "normal",
        ha=ha,
        va="center",
    )


def save(name):
    fig.canvas.draw()
    img = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:, :, :3])
    img.save(out / (name + ".webp"), quality=91, method=6)
    plt.close(fig)


fit = pd.read_csv(root / "fits.csv")
fits = fit[fit.degree == 4].set_index("sample")
comp = pd.read_csv(root / "comparison.csv").set_index("sample")
d = pd.read_csv(root / "draws.csv")
a = comp.loc["test"]
fig = plt.figure(figsize=(9.4, 8.8), dpi=145)
write(
    0.054, 0.949, "INVERSE DISTANCE LADDER     /     TYPE Ia SUPERNOVAE", 11, mint, True
)
write(0.052, 0.887, "Which distance curve fits 431 other explosions?", 18.5, fg, True)
write(
    0.054,
    0.841,
    "Relative distances within each survey, with the mean brightness fitted separately",
    11.8,
    gray,
)
ax = fig.add_axes([0.072, 0.544, 0.87, 0.221])
x = np.linspace(-0.9, 2.18, 420)
for group, col in [("full", mint), ("des_only", coral)]:
    al = d[d["sample"] == group].alpha.values
    y = (
        np.exp(-0.5 * ((x[:, None] - al) / a.sigma) ** 2).mean(1)
        / np.sqrt(2 * np.pi)
        / a.sigma
    )
    ax.plot(x, y, color=col, lw=2.4)
    ax.fill_between(x, y, color=col, alpha=0.17)
    ax.fill_between(x, y, where=(x < a.alpha), color=col, alpha=0.32)
ax.axvline(a.alpha, lw=1.4, color="white", ls="--")
ax.text(a.alpha - 0.035, 1.58, "Observed", color=fg, ha="right", weight="bold")
ax.text(0.15, 1.45, "DES + legacy", color=mint, weight="bold")
ax.text(1.22, 1.04, "DES only", color=coral, weight="bold")
ax.set_xlim(x.min(), x.max())
ax.set_ylim(0, 1.79)
ax.set_xticks(np.arange(-0.5, 2.01, 0.5))
ax.set_yticks([])
ax.axhline(0, color=gray, lw=1)
ax.set_xlabel(
    "Distance curve contrast    ·    0 = DES + legacy      1 = DES only", labelpad=8
)
write(0.054, 0.412, "Expansion rate with the same DESI ruler", 16.5, fg, True)
write(
    0.054,
    0.367,
    "Quartic fits to supernovae and BAO     /     H₀ in km s⁻¹ Mpc⁻¹     /     Local 1σ errors",
    11.6,
    gray,
)
ax = fig.add_axes([0.319, 0.078, 0.451, 0.246])
ax.set_xlim(65, 81)
ax.set_xticks([66, 69, 72, 75, 78, 81])
ax.set_ylim(-0.55, 4.55)
ax.set_yticks([])
ax.grid(axis="x", color=grid)
for j, (name, label, col) in enumerate(
    [
        ("D_DES", "DES only", coral),
        ("D_all", "DES + legacy", mint),
        ("SDSS", "SDSS", purple),
        ("PS1", "Pan-STARRS1", purple),
        ("test", "Both test surveys", fg),
    ]
):
    r = fits.loc[name]
    ax.errorbar(r.H0, 4 - j, xerr=r.se, fmt="o", ms=7.7, capsize=4, lw=2.1, color=col)
    ax.text(
        -0.044,
        4 - j,
        label,
        transform=ax.get_yaxis_transform(),
        va="center",
        ha="right",
        weight="bold",
        color=col,
    )
    ax.text(
        1.065,
        4 - j,
        f"{r.H0:.2f} ± {r.se:.2f}",
        transform=ax.get_yaxis_transform(),
        va="center",
        color=col,
        weight="bold",
    )
save("ladder")

fig = plt.figure(figsize=(10.2, 6.65), dpi=145)
write(
    0.055, 0.934, "REDSHIFT TEST     /     241 SDSS  +  190 PAN-STARRS1", 11, mint, True
)
write(0.054, 0.856, "Where the two predictions separate", 21.5, fg, True)
write(
    0.055,
    0.79,
    "Distance modulus relative to the DES + legacy fit, centered in each survey (mag)",
    12,
    gray,
)
bins = pd.read_csv(root / "bins.csv")
for j, (survey, label) in enumerate([(1, "SDSS"), (15, "Pan-STARRS1")]):
    ax = fig.add_axes([0.105 + 0.443 * j, 0.298, 0.394, 0.367])
    pts = bins[bins.survey == survey]
    ax.grid(axis="y", color=grid)
    ax.axhline(0, color=mint, lw=1.7)
    ax.plot(pts.z, pts.prediction, color=coral, lw=2.0, marker="s", ms=5)
    ax.errorbar(
        pts.z,
        pts.measurement,
        yerr=pts.se,
        color=fg,
        fmt="o",
        lw=1.3,
        capsize=3,
        ms=7,
        markeredgecolor=bg,
    )
    ax.set_xlim(0.08, 0.52)
    ax.set_ylim(-0.073, 0.073)
    ax.set_xticks([0.1, 0.2, 0.3, 0.4, 0.5])
    ax.set_xlabel("Redshift", labelpad=5)
    ax.set_yticks([-0.06, -0.03, 0, 0.03, 0.06])
    if j:
        ax.set_yticklabels([])
    ax.set_title(label, fontsize=14, color=fg, loc="left", weight="bold", pad=7)
write(0.105, 0.144, "●   Supernovae, binned ± 1σ", 11.5, fg, True)
write(0.45, 0.144, "■   DES only", 11.5, coral, True)
write(0.68, 0.144, "━   DES + legacy", 11.5, mint, True)
write(
    0.057,
    0.065,
    "Removing the 75 events below z = 0.15 reduces the unbinned χ² difference from 16.25 to 1.04.",
    11.7,
    gray,
)
save("redshift")

if len(sys.argv) > 2:
    cache = Path(sys.argv[2])
    fetch(cache, images=True)
    for cid in ["370098", "000011"]:
        im = Image.open(cache / (cid + ".jpg"))
        assert im.size == (512, 512)
        im.filter(ImageFilter.GaussianBlur(0.95)).save(
            out / (cid + ".webp"), quality=94, method=6
        )
