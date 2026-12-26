"""A figure from TESS pixel values and model timings only."""

from replay import *
import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt, ticker
from matplotlib.colors import LinearSegmentedColormap
from scipy.stats import binned_statistic
from matplotlib.lines import Line2D

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "text.color": "#ecf4ff",
        "axes.labelcolor": "#cadaef",
        "xtick.color": "#aebfd6",
        "ytick.color": "#aebfd6",
        "axes.facecolor": "#101c31",
        "axes.edgecolor": "#39516d",
    }
)
aqua = "#66e3d0"
amber = "#ffbe73"
white = "#f7fbff"
grey = "#aebfd6"
fig = plt.figure(figsize=(14, 9), facecolor="#0a1324")
fig.text(
    0.065,
    0.934,
    "TIC 401855239     /     TESS SECTOR 111     /     GAIA DR4",
    color=aqua,
    fontsize=13,
    weight="bold",
)
fig.text(
    0.065,
    0.865,
    "The eclipses arrived 22 seconds after prediction",
    fontsize=27,
    weight="bold",
)
fig.text(
    0.065,
    0.818,
    "A 285.8-day outer orbit changes the light travel time from a pair of stars that eclipse every 1.077 days.",
    fontsize=14,
    color=grey,
)
ax = fig.add_axes([0.083, 0.485, 0.535, 0.245])
t, x = np.loadtxt("s111.csv", delimiter=",", skiprows=1, unpack=True)
dt = 0
b = pd.read_csv("holdout.csv").iloc[0].corrected_s
phase = ((t + dt - 2000 - b / 86400) * F + 0.25) % 1 - 0.25
y = (x - 1) * 100
ax.scatter(phase, y, s=1, color="#589fe4", alpha=0.22)
z, e, _ = binned_statistic(phase, y, bins=180, range=(-0.25, 0.75), statistic="median")
ax.plot((e[1:] + e[:-1]) / 2, z, color=aqua, lw=2.0)
ax.set(
    xlabel="Phase of the inner orbit",
    ylabel="Relative flux change (%)",
    xlim=(-0.25, 0.75),
    ylim=(-9.4, 2.4),
)
ax.set_xticks([-0.25, 0, 0.25, 0.5, 0.75])
ax.grid(alpha=0.12)
ax.set_title("6,851 TESS measurements", loc="left", fontsize=14, pad=12, weight="bold")
ax.text(0.98, 0.12, "Sector 111", transform=ax.transAxes, ha="right", color=aqua)
ax = fig.add_axes([0.681, 0.485, 0.237, 0.245])
im = np.loadtxt("difference.csv", delimiter=",")
cm = LinearSegmentedColormap.from_list(
    "c", ["#101c31", "#374c87", "#a375ce", "#ffab77", "#fff1c8"]
)
ax.imshow(im, origin="lower", cmap=cm, interpolation="nearest")
ax.set(xticks=[], yticks=[])
ax.scatter(2.996, 2.076, facecolor="none", edgecolor="#fff", s=480, lw=1.5)
ax.text(
    0.02, 0.04, "5 × 5 TESS pixels", transform=ax.transAxes, fontsize=10, color=white
)
ax.set_title("Light lost in eclipse", fontsize=14, pad=12, weight="bold")
fig.text(0.80, 0.453, "Circle marks the target", color=grey, ha="center")
ax = fig.add_axes([0.083, 0.111, 0.535, 0.238])
q = pd.read_csv("training.csv")
tt = np.linspace(1500, 4400, 1800)
ax.axhline(0, c="#70819a", ls="--", lw=1)
ax.plot(tt, predict(q, tt, "delay") - predict(q, tt, "linear"), lw=1.9, c=aqua)
ax.scatter(
    q.btjd,
    q.offset_sec - predict(q, q.btjd, "linear"),
    s=39,
    color=white,
    zorder=5,
    edgecolor="#101c31",
    linewidth=0.7,
)
tx = 4380.613541495574
ax.scatter(
    tx, b - predict(q, [tx], "linear")[0], marker="*", s=200, color=amber, zorder=6
)
ax.set(
    xlabel="Time (BJD − 2,457,000)",
    ylabel="Timing shift (seconds)",
    xlim=(1445, 4510),
    ylim=(-545, 650),
)
ax.set_title(
    "Timing relative to a linear clock", fontsize=14, pad=12, loc="left", weight="bold"
)
ax.legend(
    handles=[
        Line2D([], [], color=aqua, label="Orbit model"),
        Line2D([], [], color=white, ls="", marker="o", label="Earlier sectors"),
        Line2D([], [], color=amber, ls="", marker="*", ms=12, label="Sector 111"),
    ],
    frameon=False,
    ncol=3,
    loc="upper left",
    fontsize=10,
    handlelength=1.3,
)
ax = fig.add_axes([0.686, 0.111, 0.245, 0.238])
ax.set_axis_off()
ax.text(0, 1.07, "Forecast errors", fontsize=14, weight="bold")
for i, (name, val) in enumerate(
    [("Orbit model", 22.36), ("Linear clock", 245.75), ("Quadratic clock", 525.83)]
):
    yy = 0.82 - 0.315 * i
    c = aqua if i == 0 else grey
    ax.text(0, yy, name, color=c, fontsize=12)
    ax.text(0.98, yy, f"{val:.0f} s", color=c, ha="right", fontsize=13, weight="bold")
    ax.add_patch(
        plt.Rectangle(
            (0, yy - 0.115), 0.98, 0.055, transform=ax.transAxes, fc="#23344e"
        )
    )
    ax.add_patch(
        plt.Rectangle((0, yy - 0.115), val / 540, 0.055, transform=ax.transAxes, fc=c)
    )
fig.text(
    0.93,
    0.026,
    "TESS / MIT QLP / MAST  ·  Gaia / DPAC",
    ha="right",
    color=grey,
    fontsize=9,
)
out = (
    Path(__file__).resolve().parents[2]
    / "assets"
    / Path(__file__).resolve().parent.name
)
fig.savefig(out / "forecast.webp", dpi=135, pil_kwargs={"quality": 87})
