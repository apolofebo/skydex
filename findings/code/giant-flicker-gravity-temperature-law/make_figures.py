"""Draws the still figures from the star tables, results.json and pysr_front.csv.

Usage: python3 make_figures.py [FOLDER] [OUT_DIR]
FOLDER holds full_dr20.csv and full_dr17.csv; without it the attached random subsets are drawn."""

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

HERE = Path(__file__).resolve().parent
FULL = Path(sys.argv[1]) if len(sys.argv) > 1 else None
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
COLOR = {"K2": "#257de0", "SDSS DR20, new stars": "#f47230", "APOGEE DR17": "#00b894"}
SHORT = {"K2": "K2 (seismology)", "SDSS DR20, new stars": "SDSS DR20", "APOGEE DR17": "APOGEE DR17"}
TSTEPS = ["#84b9f3", "#257de0", "#0e3d7e"]  # light to dark: warm to cool star
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10.5,
        "text.color": INK,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.edgecolor": "#c9c9c9",
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.titlesize": 11.5,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "legend.frameon": False,
    }
)
R = json.loads((HERE / "results.json").read_text())
C = R["constants"]["LAW  g^-1/2 T^-4"][0]


def load(path):
    d = pd.read_csv(path)
    d = d[(d.numax > 1) & (d.numax < 12) & (d.teff > 3500) & (d.teff < 5000) & d.feh.notna()].copy()
    d["y"] = 0.5 * np.log10(np.maximum(d.scatter**2 - d.floor**2, (0.3 * d.floor) ** 2))
    d["law"] = C - 0.5 * (d.logg - 1.5) - 4 * np.log10(d.teff / 4400)
    return d


SETS = {
    "K2": load(HERE / "k2.csv").dropna(subset="mass"),
    "SDSS DR20, new stars": load(FULL / "full_dr20.csv" if FULL else HERE / "sdss_dr20_part.csv"),
    "APOGEE DR17": load(FULL / "full_dr17.csv" if FULL else HERE / "apogee_dr17_part.csv"),
}
KEPLER = load(HERE / "kepler.csv")


def style(p, title):
    p.set_title(title, pad=9)
    p.grid(color=GRID, lw=0.8)
    p.set_axisbelow(True)
    p.tick_params(length=3, color="#c9c9c9")


def log_axis(axis, values):
    axis.set_major_locator(FixedLocator(np.log10(values)))
    axis.set_major_formatter(FuncFormatter(lambda v, _: f"{10**v:g}"))
    axis.set_minor_locator(NullLocator())


def binned(x, y, edges, least=8):
    g = pd.DataFrame({"x": x, "y": y}).groupby(pd.cut(x, edges), observed=True)
    q = g.agg(x=("x", "median"), y=("y", "median"), n=("y", "size"))
    return q[q.n >= least]


def save(fig, name):
    fig.savefig(OUT / name, dpi=150, facecolor="white", pil_kwargs={"quality": 82, "method": 6})
    plt.close(fig)


def figure_law():
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5.1), constrained_layout=True)
    # a: flicker against gravity in three temperature bands
    every = pd.concat([KEPLER, *SETS.values()])
    style(a, "Cooler giants of the same gravity flicker more")
    bands = [(4500, 4700), (4100, 4300), (3700, 3900)]
    for (lo, hi), color in zip(bands, TSTEPS):
        d = every[every.teff.between(lo, hi)]
        q = binned(d.logg, d.y, np.arange(0.8, 2.01, 0.1), 25)
        x = np.array([q.x.min() - 0.05, q.x.max() + 0.05])
        a.plot(x, C - 0.5 * (x - 1.5) - 4 * np.log10((lo + hi) / 8800), color=color, lw=2)
        a.scatter(q.x, q.y, s=46, color=color, edgecolor="white", linewidth=1.2, zorder=3)
        side = -1 if lo == 3700 else 1
        end = q.iloc[-1] if side > 0 else q.iloc[0]
        a.annotate(
            f"{(lo + hi) // 2} K",
            (x[1], C - 0.5 * (x[1] - 1.5) - 4 * np.log10((lo + hi) / 8800)),
            xytext=(5, 0),
            textcoords="offset points",
            va="center",
            fontweight="bold",
        )
    a.set_xlim(0.78, 2.17)
    a.set_xlabel("surface gravity, log g   (smaller, denser star to the right)")
    a.set_ylabel("flicker in Gaia (thousandths of a magnitude)")
    log_axis(a.yaxis, [1, 1.5, 2, 3, 4, 6, 8, 10])
    a.text(0.03, 0.05, "points: medians of real stars\nlines: the law, one constant for all", transform=a.transAxes, color=MUTED)
    # b: all test stars against the law
    test = pd.concat(SETS.values())
    style(b, f"One constant fits {round(len(test), -3):,} giants it never saw")
    ramp = LinearSegmentedColormap.from_list("ink", ["#eef0f3", "#c3c9d2", "#8d96a3"])
    lim = np.log10([1.0, 12])
    b.hexbin(test.law, test.y, gridsize=70, extent=(*lim, *lim), cmap=ramp, bins="log", mincnt=1, linewidths=0.1)
    b.plot(lim, lim, color=INK, lw=1.5, zorder=3)
    for (name, d), marker in zip(SETS.items(), "sDo"):
        q = binned(d.law, d.y, np.arange(0.1, 1.05, 0.1))
        b.scatter(q.x, q.y, s=52, marker=marker, color=COLOR[name], edgecolor="white", linewidth=1.2, zorder=4, label=f"{SHORT[name]}, {len(d):,}")
    b.set_xlim(lim)
    b.set_ylim(lim)
    log_axis(b.xaxis, [1, 2, 3, 5, 10])
    log_axis(b.yaxis, [1, 2, 3, 5, 10])
    b.set_xlabel("flicker predicted by the law (thousandths of a magnitude)")
    b.set_ylabel("flicker measured by Gaia")
    b.legend(loc="upper left", handletextpad=0.3, title="medians of", alignment="left")
    save(fig, "law.webp")


def figure_rivals():
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5.6), constrained_layout=True, width_ratios=[1.06, 1])
    style(a, "Typical error compared with the law")
    groups = [
        (
            "gravity and temperature",
            [
                ("Corsaro+2013  numax^-0.524 T^-3.68", "Corsaro 2013, dwarfs + giants (1)"),
                ("Corsaro+2013 giants  numax^-0.548 T^-7.75", "Corsaro 2013, giants alone (1)"),
                ("Tayar+2019  g^-0.271 T^-5.056 [M/H]", "Tayar 2019, with metals (1)"),
                ("2nd-degree polynomial", "flexible polynomial (10)"),
            ],
        ),
        (
            "little or no temperature",
            [
                ("Corsaro+2017 form  numax, M, [Fe/H]", "numax, mass, metals (4)"),
                ("Corsaro+2017 form  numax, [Fe/H]", "numax, metals (3)"),
                ("numax, free power", "numax, free power (2)"),
                ("Kallinger+2014  numax^-0.609", "Kallinger 2014: numax (1)"),
                ("Kallinger+2014  g^-0.556 M^-0.24 T^-0.75", "Kallinger 2014: gravity, mass (1)"),
                ("g^-1/2", "gravity only (1)"),
            ],
        ),
        ("no gravity", [("temperature only", "temperature only (2)")]),
    ]
    y0, ticks, labels = 0, [], []
    for n, (title, rows) in enumerate(groups):
        a.axhspan(y0 - 0.95, y0 + len(rows) - 0.45, color="#eaf2fc" if n == 0 else "#f6f6f6", zorder=0, lw=0)
        a.text(1.705, y0 - 0.62, title, ha="right", va="center", color="#1b5fae" if n == 0 else MUTED, fontweight="bold", fontsize=9.5)
        for i, (key, label) in enumerate(rows):
            for j, (name, marker) in enumerate(zip(SETS, "sDo")):
                m = R["scores"][name]["models"].get(key)
                if m:
                    y = y0 + i + (j - 1) * 0.22
                    a.errorbar(m["rel"], y, xerr=m["rel_err"], color=COLOR[name], lw=1.5, zorder=2)
                    a.scatter(m["rel"], y, s=42, marker=marker, color=COLOR[name], edgecolor="white", linewidth=1, zorder=3)
            ticks.append(y0 + i)
            labels.append(label)
        y0 += len(rows) + 0.6
    a.axvline(1, color=INK, lw=1.5)
    a.set_yticks(ticks, labels, color=INK)
    a.set_ylim(y0 - 1.0, -1.0)
    a.set_xlim(0.95, 1.72)
    a.xaxis.set_major_formatter(FuncFormatter(lambda v, _: "same" if abs(v - 1) < 1e-6 else f"{100 * (v - 1):+.0f}%"))
    a.set_xlabel("error on test stars relative to the law")
    handles = [plt.Line2D([], [], ls="", marker=m, color=COLOR[n], markeredgecolor="white", markersize=8, label=SHORT[n]) for n, m in zip(SETS, "sDo")]
    a.legend(handles=handles, loc="center right", bbox_to_anchor=(1, 0.36), handletextpad=0.2)
    style(b, "Where it stops: the largest giants")
    b.axvspan(np.log10(0.2), 0, color="#f4f4f4", zorder=0)
    b.axhline(0, color=INK, lw=1.5)
    lines = [("Kepler seismology vs numax", "Kepler giants", INK, "o"), ("LMC vs numax", "Large Magellanic Cloud", "#6a4ce2", "s"), ("SMC vs numax", "Small Magellanic Cloud", "#f2a600", "D")]
    for key, label, color, marker in lines:
        t = np.array(R["trends"][key])
        b.plot(0.5 * np.log10(t[:, 0] * t[:, 1]), t[:, 2], color=color, lw=2, marker=marker, ms=7, mec="white", mew=1.1, label=label)
    log_axis(b.xaxis, [0.2, 0.5, 1, 2, 5, 10])
    b.set_xlim(np.log10(0.2), np.log10(12))
    b.yaxis.set_major_locator(FixedLocator(np.log10([0.8, 1, 1.25, 1.5, 2, 2.5])))
    b.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{10**v:g}×"))
    b.set_ylim(np.log10(0.78), np.log10(2.9))
    b.set_xlabel("oscillation frequency numax (µHz)")
    b.set_ylabel("measured flicker / law")
    b.text(np.log10(1.08), np.log10(0.815), "law fitted here", color=MUTED)
    b.text(np.log10(0.95), np.log10(0.815), "larger stars", color=MUTED, ha="right")
    b.legend(loc="upper right", bbox_to_anchor=(1, 0.97))
    save(fig, "rivals.webp")


def figure_trends():
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(11, 3.9), constrained_layout=True)
    ratio = [0.7, 0.8, 0.9, 1, 1.1, 1.25]
    for p in (a, b):
        p.axhline(0, color=INK, lw=1.5)
        p.yaxis.set_major_locator(FixedLocator(np.log10(ratio)))
        p.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{10**v:.2g}×" if 10**v != 1.25 else "1.25×"))
        p.set_ylim(np.log10(0.7), np.log10(1.3))
    style(a, "Mass still matters a little")
    t = np.array(R["trends"]["mass, Kepler"])
    a.plot(np.log10(np.sqrt(t[:, 0] * t[:, 1])), t[:, 2], color=INK, lw=2, marker="o", ms=7, mec="white", label=f"all {R['n_train']:,} Kepler giants")
    d = KEPLER[KEPLER.mass_err / KEPLER.mass < 0.1]
    q = binned(np.log10(d.mass), d.y - d.law, np.log10([0.5, 0.9, 1.1, 1.3, 1.6, 2.1, 5]))
    a.plot(q.x, q.y, color="#257de0", lw=2, marker="s", ms=6.5, mec="white", label=f"{len(d)} with masses good to 4%")
    log_axis(a.xaxis, [0.6, 1, 1.5, 2, 3, 4])
    a.set_xlabel("stellar mass (Suns)")
    a.set_ylabel("measured flicker / law")
    a.legend(loc="lower left")
    style(b, "Metals: worst below 1/30 solar")
    for name, key, marker in (("SDSS DR20, new stars", "[Fe/H], DR20", "D"), ("APOGEE DR17", "[Fe/H], DR17", "o")):
        t = np.array(R["trends"][key])
        b.plot((t[:, 0] + t[:, 1]) / 2, t[:, 2], color=COLOR[name], lw=2, marker=marker, ms=7, mec="white", label=SHORT[name])
    b.set_xlabel("metal content [Fe/H] (0 = Sun)")
    b.legend(loc="lower right")
    style(c, "The formula search")
    f = pd.read_csv(HERE / "pysr_front.csv")
    c.plot(f.complexity, f.loss, color="#257de0", lw=2, marker="o", ms=6, mec="white")
    q = f[f.complexity == 7].iloc[0]
    c.scatter([7], [q.loss], s=110, color="#f47230", edgecolor="white", linewidth=1.3, zorder=4)
    c.annotate("numax$^{-0.47}$ T$^{-4.7}$; refitted\nand rounded, it became\nthe law", (7, q.loss), xytext=(4, 48), textcoords="offset points", arrowprops={"arrowstyle": "-", "color": "#999999"})
    c.set_yscale("log")
    c.yaxis.set_major_locator(FixedLocator([3, 5, 10, 20]))
    c.yaxis.set_minor_locator(NullLocator())
    c.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    c.set_xlabel("formula length (symbols)")
    c.set_ylabel("loss on Kepler giants (×1000)")
    save(fig, "checks.webp")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    figure_law()
    figure_rivals()
    figure_trends()
    print("\n".join(f"{p.name} {p.stat().st_size // 1024} KB" for p in sorted(OUT.glob("*.webp"))))
