"""Show the 206 no-shift measurements and the covariance test, using only supplied data."""

from replay import Path, np, load
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import sys

root = Path(__file__).resolve().parent
out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
out.mkdir(exist_ok=True, parents=True)
u, t, C = load(root)
night = "#071522"
aqua = "#75dedf"
amber = "#ffbf6c"
white = "#f0f5f6"
dim = "#aac1d1"
grid = "#22394b"
mpl.rcParams.update(
    {
        "text.color": white,
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.facecolor": night,
        "figure.facecolor": night,
        "ytick.color": dim,
        "xtick.color": dim,
        "axes.labelcolor": dim,
        "axes.spines.top": False,
        "axes.spines.bottom": False,
        "axes.spines.left": False,
        "axes.spines.right": False,
    }
)
fig = plt.figure(figsize=(9.5, 8.6), dpi=132)


def label(x, y, s, size=12, c=white, bold=False):
    fig.text(x, y, s, fontsize=size, color=c, weight="bold" if bold else "normal")


delta = 1000 * (np.sqrt(t.total_variance) - t.MUERR)
label(0.055, 0.94, "UNITE     /     TYPE Ia SUPERNOVAE", 11, aqua, True)
label(0.055, 0.874, "When the total error is smaller", 24, white, True)
label(
    0.055,
    0.823,
    "206 distances above redshift 0.2 with zero lensing correction",
    14,
    dim,
)
ax = fig.add_axes([0.103, 0.423, 0.84, 0.318])
ax.set_axisbelow(True)
ax.grid(axis="y", color=grid, lw=1)
ax.set(xlim=(0.15, 1.62), ylim=(-16, 47), xlabel="Hubble diagram redshift")
ax.xaxis.set_major_locator(MultipleLocator(0.2))
ax.set_yticks([-10, 0, 10, 20, 30, 40])
ax.tick_params(length=0, pad=6)
ax.axhline(0, color=dim, lw=1, ls=(0, (4, 3)))
for sel, c in [(delta >= 0, aqua), (delta < 0, amber)]:
    ax.scatter(
        t.zHD[sel], delta[sel], color=c, alpha=0.86, s=23, edgecolors=night, lw=0.5
    )
for name, c, xx, yy in [("Primo", aqua, 1.39, 13), ("Aphrodite", amber, 1.36, -8)]:
    i = t.index[t.CID == name][0]
    p = t.zHD[i], delta[i]
    ax.scatter(*p, s=85, facecolors="none", edgecolors=c, lw=1)
    ax.annotate(
        name,
        p,
        xytext=(xx, yy),
        color=c,
        fontsize=11,
        weight="bold",
        arrowprops={"arrowstyle": "-", "color": c, "lw": 1, "shrinkB": 6},
    )
label(
    0.10,
    0.765,
    "Total − tabulated statistical uncertainty   (millimagnitudes)",
    12,
    white,
)
label(0.615, 0.709, f"{sum(delta>=0)} at or above zero", 12, aqua, True)
label(0.615, 0.676, f"{sum(delta<0)} below zero", 12, amber, True)
label(0.055, 0.296, "How much lensing variance was removed?", 15, white, True)
label(
    0.055,
    0.251,
    "Negative eigenvalues after subtracting the statistical variance from the total covariance",
    11,
    dim,
)
V = C - np.diag(t.MUERR**2)
J = np.diag((0.055 * t.zHD) ** 2)
for index, f in enumerate([0, 0.5, 0.99, 1]):
    n = int(sum(np.linalg.eigvalsh(V + f * J) < -1e-8))
    y = 0.196 - index * 0.047
    label(0.057, y, f"{f:.0%} restored", 11, dim)
    bar = 0.224 + 0.63 * n / 206
    col = aqua if n == 0 else amber
    fig.add_artist(
        mpl.lines.Line2D(
            [0.224, 0.854],
            [y + 0.006] * 2,
            transform=fig.transFigure,
            lw=8,
            color=grid,
            solid_capstyle="butt",
        )
    )
    if n:
        fig.add_artist(
            mpl.lines.Line2D(
                [0.224, bar],
                [y + 0.006] * 2,
                transform=fig.transFigure,
                lw=8,
                color=col,
                solid_capstyle="butt",
            )
        )
    label(0.879, y, str(n), 12, col, True)
fig.savefig(out / "variance.webp", pil_kwargs={"quality": 91, "method": 6})
