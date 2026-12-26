"""Sky and spectra plots from measured outline runs, context pixels and channel data."""

import matplotlib

matplotlib.use("Agg")
import numpy as np
from astropy.coordinates import SkyCoord
from astropy.wcs import WCS
from matplotlib import patheffects as pe
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle
from scipy.ndimage import gaussian_filter

bg = "#081524"
white = "#F8FBFC"
muted = "#AFC5D9"
sea = "#5CEAD3"
gold = "#FFCA72"
rose = "#FC8E88"


def draw(data):
    D = data["D"]
    out = D.parents[1] / "assets" / D.name
    out.mkdir(exist_ok=True, parents=True)

    def finish(fig, name):
        fig.savefig(
            out / (name + ".webp"), dpi=135, pil_kwargs={"quality": 89, "method": 6}
        )
        plt.close(fig)

    plt.rcParams.update(
        {
            "figure.facecolor": bg,
            "axes.facecolor": bg,
            "font.size": 11,
            "axes.edgecolor": "#455A70",
            "text.color": white,
            "xtick.color": muted,
            "ytick.color": muted,
            "axes.labelcolor": white,
            "font.family": "DejaVu Sans",
        }
    )
    origin = data["origin"]

    def offset(coord):
        east, north = origin.spherical_offsets_to(coord)
        return east.arcmin, north.arcmin

    fig = plt.figure(figsize=(8.5, 9.8))
    ax = fig.add_axes([0.04, 0.105, 0.92, 0.787])
    fig.text(
        0.047, 0.947, "AGC 219134 in the Abell 1367 field", fontsize=21, weight="bold"
    )
    fig.text(
        0.048,
        0.905,
        "AGES H I outlines   /   6,500–6,850 km/s     •     Legacy Surveys DR10   /   grz",
        color=muted,
        fontsize=12,
    )
    # Draw the 4.5 arcsec display grid in its tangent-plane projection
    w = WCS(naxis=2)
    w.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    w.wcs.crval = [174.125, 19.927]
    w.wcs.crpix = [165.5, 165.5]
    w.wcs.cdelt = [-4.5 / 3600, 4.5 / 3600]
    sky = np.loadtxt(D / "sky.csv", delimiter=",")
    edges = np.linspace(-0.5, 329.5, 331)
    xy = offset(w.pixel_to_world(*np.meshgrid(edges, edges)))
    cmap = LinearSegmentedColormap.from_list(
        "sky", ["#081524", "#0b192a", "#26374a", "#8894a3", "#fff8e0"]
    )
    ax.pcolormesh(*xy, sky, cmap=cmap, vmin=0, vmax=99, rasterized=True)
    # Convert digitized contours into the same sky coordinates
    x = (np.arange(300) - data["fx"][1]) / data["fx"][0]
    y = (np.arange(277) - data["fy"][1]) / data["fy"][0]
    grid = SkyCoord(*np.meshgrid((41820 + x) / 240, 20 + y / 60), unit="deg")
    xy = offset(grid)
    for name in ["middle", "north", "south"]:
        field = gaussian_filter(data["traces"][195, name].astype(float), 0.72)
        field[210:, :] = np.nan  # avoid printed optical labels in the original image
        if name == "middle":
            ax.contourf(*xy, field, levels=[0.5, 1.1], colors=[sea], alpha=0.105)
        ax.contour(
            *xy,
            field,
            levels=[0.5],
            colors=[sea],
            linewidths=1.8,
            linestyles="solid" if name == "middle" else "dashed",
        )
    ax.set(xlim=(14, -6), ylim=(-14.3, 5.45))
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])

    def tag(x, y, s, col=white, size=12, ha="left", weight="bold"):
        ax.text(
            x,
            y,
            s,
            fontsize=size,
            ha=ha,
            va="center",
            weight=weight,
            color=col,
            path_effects=[pe.withStroke(linewidth=3, foreground=bg)],
        )

    ax.scatter([0], [0], marker="o", s=210, fc="none", ec=gold, lw=2.2, zorder=5)
    ax.plot([0, 0, 1.7], [0.31, 2.65, 3.60], color=gold, lw=1.2)
    tag(1.9, 3.65, "AGC 219134", gold, 14, "right")
    tag(1.9, 2.92, "ALFALFA   6,640 km/s", white, 10, "right", "normal")
    for i, g in enumerate(data["g"]):
        x, y = offset(g)
        ax.scatter(x, y, marker="D", s=39, c=sea, edgecolor=bg, lw=0.8, zorder=4)
        dest = (-2.42, -1.35) if i == 0 else (-1.02, -8.4)
        ax.plot([x, dest[0] + 0.2], [y, dest[1]], color=sea, lw=1)
        tag(*dest, "AGES " + ("N" if i == 0 else "S"), sea)
        tag(
            dest[0],
            dest[1] - 0.63,
            ("6,713" if i == 0 else "6,609") + " km/s",
            white,
            10,
            weight="normal",
        )
    for i, (gal, *_) in enumerate(data["sdss"]):
        x, y = offset(gal)
        ax.scatter(x, y, marker="s", s=155, fc="none", ec=rose, lw=1.5)
        xp, yp = (13.3, 1.3) if i == 0 else (12.7, -10.95)
        tag(xp, yp, "CGCG 97-" + ("027" if i == 0 else "021"), rose)
        tag(
            xp,
            yp - 0.66,
            ("278" if i == 0 else "345") + " kpc projected",
            white,
            10,
            weight="normal",
        )
        if i == 1:
            ax.plot([7.9, x + 0.32], [yp, y], color=rose, lw=1)
    ax.add_patch(Circle((-3.37, -11.64), 1.75, ec=muted, fc="none", lw=1.2))
    tag(-3.37, -11.4, "3.5′", white, 13, "center")
    tag(-3.37, -12.06, "beam", muted, 10, "center", "normal")
    tag(13.35, 4.55, "N ↑   E ←", white)
    ax.plot([13.3, 9.84], [-13.27, -13.27], lw=2, color=white)
    tag(11.57, -12.72, "100 kpc", white, 10, "center", "normal")
    for x, lstyle, text in [(0.05, "solid", "0.3"), (0.225, "dashed", "0.5")]:
        fig.add_artist(
            plt.Line2D(
                [x, x + 0.055],
                [0.071] * 2,
                transform=fig.transFigure,
                color=sea,
                ls=lstyle,
                lw=1.8,
            )
        )
        fig.text(x + 0.072, 0.065, text, color=sea, weight="bold", fontsize=12)
    fig.text(
        0.37,
        0.065,
        "Jy km/s per beam    •    traced from Cortese et al. (2008)",
        color=muted,
        fontsize=11,
    )
    fig.text(
        0.048,
        0.028,
        "Outlines stop at +19°50′ to avoid map labels. Projected distances assume 99.5 Mpc.",
        color=muted,
        fontsize=10,
    )
    finish(fig, "field")

    fig, axs = plt.subplots(
        3, 1, sharex=True, figsize=(9, 8.4), gridspec_kw={"height_ratios": [1.42, 1, 1]}
    )
    fig.subplots_adjust(left=0.115, right=0.96, top=0.836, bottom=0.151, hspace=0.38)
    fig.text(
        0.065,
        0.94,
        "Three spectra on the same velocity scale",
        weight="bold",
        fontsize=20,
    )
    fig.text(
        0.067,
        0.892,
        "Shading marks the AGES map interval. The dotted line marks AGC 219134 at 6,640 km/s.",
        color=muted,
        fontsize=11,
    )
    for ax in axs:
        ax.spines[["top", "right"]].set_visible(False)
        ax.axvspan(6500, 6850, color=sea, alpha=0.12)
        ax.axvline(6640, color=white, lw=1.1, ls=":", alpha=0.8)
        ax.set_axisbelow(True)
        ax.grid(axis="y", lw=0.65, color="#25374B")
        ax.set_xlim(6100, 7200)
        ax.set_xticks(np.arange(6200, 7201, 200))

    def labels(ax, left, right, col):
        ax.text(
            0, 1.08, left, transform=ax.transAxes, color=col, weight="bold", fontsize=12
        )
        ax.text(
            1, 1.08, right, transform=ax.transAxes, color=white, ha="right", fontsize=11
        )

    v = data["v"]
    y = data["radio"].mJy.to_numpy()
    m = (v > 6070) & (v < 7230)
    axs[0].step(v[m], y[m], where="mid", color=gold, lw=1.15)
    axs[0].axhline(0, color=muted, lw=0.9)
    axs[0].set_ylabel("Flux density  (mJy)")
    labels(
        axs[0],
        "ALFALFA   /   H I   /   AGC 219134",
        f"{data['integrate'](6500, 6850):.3f} Jy km/s inside map interval",
        gold,
    )
    for i, (_, proj, t, center, error, p) in enumerate(data["sdss"]):
        ax = axs[i + 1]
        xx = t.wave.to_numpy() - data["expected"]
        k = data["C"] / data["rest"]
        z = np.linspace(-9, 9, 200)
        ax.errorbar(
            data["V"] + xx * k,
            t.flux,
            yerr=t.sigma,
            fmt="o",
            ms=4.8,
            color=white,
            capsize=2,
            lw=1,
            ecolor=muted,
        )
        ax.plot(data["V"] + z * k, data["model"](z, *p), color=rose, lw=2)
        ax.set_ylabel("Flux density¹")
        labels(
            ax,
            "SDSS   /   Hα   /   CGCG 97-" + ("027" if i == 0 else "021"),
            f"Fit   {center:,.0f} ± {error:.0f} km/s",
            rose,
        )
    axs[-1].set_xlabel("Heliocentric optical velocity  (km/s)", labelpad=10)
    fig.text(
        0.067,
        0.037,
        "¹  SDSS units are 10⁻¹⁷ erg s⁻¹ cm⁻² Å⁻¹. Points carry 1σ errors. Fits use ±9 Å around the expected Hα line.",
        color=muted,
        fontsize=10,
    )
    finish(fig, "spectra")
