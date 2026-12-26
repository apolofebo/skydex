"""Three still figures from the tables in results/: histories of eight stations, the effect of time stamps
without fractions of a second, and four tests of the offsets.

Usage: python figure_stills.py OUTPUT_FOLDER
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RESULTS = Path(__file__).resolve().parent / "results"
EARLY, LATE, THIRD = "#338ced", "#e76624", "#00a888"
INK, INK_2, GRID, SURFACE = "#efefef", "#9c9c9c", "#252a34", "#0b0d12"
plt.rcParams.update({
    "font.family": ["Inter", "DejaVu Sans"], "font.size": 11, "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "text.color": INK, "axes.labelcolor": INK_2, "xtick.color": INK_2, "ytick.color": INK_2, "axes.edgecolor": GRID,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.axisbelow": True, "xtick.major.size": 0, "ytick.major.size": 0, "axes.titlelocation": "left"})

# station, title, what the panel shows; the two rows have different scales
PANELS = [[("704", "LINEAR", "6 s late until 1999"), ("703", "Catalina", "4.6 s late for half a year"),
           ("G37", "Lowell Discovery", "2.1 s early until 2018"), ("807", "Programme 0W, Cerro Tololo", "3 s early at New Year 2023")],
          [("G96", "Mt. Lemmon Survey", "early until mid 2016"), ("F51", "Pan-STARRS 1", "0.5 s early until September 2022"),
           ("J95", "Great Shefford", "on time since the end of 2014"), ("691", "Spacewatch", "early, less so in recent years")]]
LIMITS, TICKS, LARGEST_ERROR = [(-5.2, 7.4), (-2.6, 1.6)], [range(-4, 7, 2), (-2, -1, 0, 1)], (1, 0.5)      # one for each row


def decimal_year(day):
    t = pd.to_datetime(day)
    return t.dt.year + (t.dt.day_of_year - 0.5) / 365.25


def write(fig, path):
    from PIL import Image
    fig.savefig(path.with_suffix(".png"), dpi=150)
    Image.open(path.with_suffix(".png")).convert("RGB").save(path.with_suffix(".webp"), "WEBP", quality=88, method=6)
    path.with_suffix(".png").unlink()
    print(path.with_suffix(".webp"), path.with_suffix(".webp").stat().st_size // 1024, "KB")


def histories(target):
    offsets = pd.read_csv(RESULTS / "station_offsets.csv", dtype={"station": str, "programme": str}, keep_default_na=False,
                          na_values=[""]).fillna({"programme": ""})
    points = pd.read_csv(RESULTS / "station_history.csv", dtype={"station": str, "programme": str}).fillna({"programme": ""})
    offsets, points = offsets[offsets.programme == ""], points[points.programme == ""]
    fig, axes = plt.subplots(2, 4, figsize=(12, 6.9), sharex=True, sharey="row")
    fig.subplots_adjust(left=0.055, right=0.985, top=0.80, bottom=0.075, wspace=0.09, hspace=0.42)
    for row, limits, ticks, largest_error, stations in zip(axes, LIMITS, TICKS, LARGEST_ERROR, PANELS):
        for ax, (code, name, note) in zip(row, stations):
            g = points[(points.station == code) & (points.error_s < largest_error)]
            inside = g.offset_s.between(*limits)
            ax.axhline(0, color=INK, linewidth=1, alpha=0.55, zorder=1)
            ax.errorbar(g.year[inside], g.offset_s[inside], g.error_s[inside], fmt="o", color="#8b93a3", markersize=3.6, elinewidth=1,
                        alpha=0.75, zorder=2, markeredgewidth=0)
            rows = offsets[offsets.station == code]
            for p in rows.assign(a=decimal_year(rows.first_night), b=decimal_year(rows.last_night)).itertuples():
                colour = (EARLY if p.offset_s < 0 else LATE) if abs(p.offset_s) > 0.15 else INK
                ax.fill_between([p.a, p.b], p.offset_s - p.error_s, p.offset_s + p.error_s, color=colour, alpha=0.3, linewidth=0, zorder=3)
                ax.plot([p.a, p.b], [p.offset_s] * 2, color=colour, linewidth=2.6, solid_capstyle="butt", zorder=4)
            ax.set_ylim(*limits)
            ax.set_yticks(ticks)
            ax.set_xlim(1996.5, 2027.5)
            ax.set_xticks([2000, 2010, 2020])
            ax.set_title(f"{name} ({code})", fontsize=11.5, color=INK, fontweight="semibold", pad=20)
            ax.text(0, 1.035, note, transform=ax.transAxes, fontsize=10, color=INK_2)
            ax.grid(axis="x", visible=False)
            ax.tick_params(labelbottom=True)
        row[0].set_ylabel("reported minus true time (s)")
    fig.text(0.02, 0.945, "Time offsets of eight stations through the years", fontsize=17, fontweight="bold")
    fig.text(0.02, 0.905, "Lines: offset in each dated period. Blue: reported times too early, orange: too late, white: within 0.15 s. "
             "Dots: half-year means. The lower row is enlarged 3 times.", fontsize=9.8, color=INK_2)
    write(fig, target / "histories")


def square(ax, low, high, title, note):
    ax.plot([low, high], [low, high], color=INK, linewidth=1, alpha=0.5, zorder=1)
    ax.set_xlim(low, high)
    ax.set_ylim(low, high)
    ax.set_aspect("equal")
    heading(ax, title, note)


def heading(ax, title, note):
    ax.set_title(title, fontsize=11.5, color=INK, fontweight="semibold", pad=36 if "\n" in note else 21)
    ax.text(0, 1.035, note, transform=ax.transAxes, fontsize=9.6, color=INK_2, linespacing=1.35)


def cause(target):
    offsets, pairs = pd.read_csv(RESULTS / "whole_seconds_offsets.csv"), pd.read_csv(RESULTS / "whole_seconds_pairs.csv")
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.9), gridspec_kw=dict(width_ratios=[1.15, 1.05, 1.1]))
    fig.subplots_adjust(left=0.06, right=0.985, top=0.72, bottom=0.13, wspace=0.25)
    ax, rng = axes[0], np.random.default_rng(3)
    for x, kind, colour in ((0, "whole", EARLY), (1, "fraction", THIRD)):
        g = offsets[offsets.kind == kind]
        ax.scatter(x + rng.uniform(-0.17, 0.17, len(g)), g.offset_s, s=24, color=colour, alpha=0.8, linewidths=0.6, edgecolors=SURFACE, zorder=3)
        ax.plot([x - 0.3, x + 0.3], [g.offset_s.median()] * 2, color=INK, linewidth=2.4, zorder=4)
        ax.text(x + 0.33, g.offset_s.median(), f"{g.offset_s.median():+.2f} s".replace("-", "\u2212"), va="center", fontsize=11, color=INK, fontweight="semibold")
    ax.axhline(0, color=INK, linewidth=1, alpha=0.55, zorder=1)
    ax.set_xticks([0, 1], ["whole seconds", "with fractions"], fontsize=11)
    ax.set_xlim(-0.45, 1.65)
    ax.set_ylim(-2.1, 1.1)
    ax.grid(axis="x", visible=False)
    ax.set_ylabel("reported minus true time (s)")
    heading(ax, "Whole seconds come early", "Each dot is one station; the line is the median")

    ax, pairs = axes[1], pairs.sort_values("difference_s").reset_index(drop=True)
    ax.axvline(0, color=INK, linewidth=1, alpha=0.55, zorder=1)
    ax.axvline(-0.5, color=INK_2, linewidth=1.2, linestyle=(0, (4, 3)), zorder=1)
    ax.errorbar(pairs.difference_s, -pairs.index, xerr=pairs.difference_error_s, fmt="o", color=EARLY, markersize=6, elinewidth=1.2,
                markeredgecolor=SURFACE, markeredgewidth=0.6, zorder=3)
    ax.text(-0.5, 1.9, "expected if cut off", fontsize=9.5, color=INK_2, ha="center", va="center", bbox=dict(facecolor=SURFACE, edgecolor="none", pad=2))
    ax.set_yticks([])
    ax.set_ylim(-len(pairs) + 0.2, 3)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("whole seconds minus fractions (s)")
    heading(ax, "Also inside the same station", f"{len(pairs)} stations that have sent both kinds of times")

    ax, h = axes[2], pd.read_csv(RESULTS / "whole_seconds_histogram.csv")
    ax.axvline(0, color=INK, linewidth=1, alpha=0.55, zorder=1)
    for kind, colour, label in (("fraction", THIRD, "with fractions"), ("whole", EARLY, "whole seconds")):
        ax.stairs(100 * h[kind] / h[kind].sum(), np.r_[h.from_s, h.to_s.iloc[-1]], color=colour, linewidth=2, label=label, zorder=3)
    ax.set_xlim(-2.2, 1.2)
    ax.set_ylim(0)
    ax.set_xlabel("reported minus true time (s)")
    ax.set_ylabel("share of images (%)")
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper left", frameon=False, fontsize=9.5, borderpad=0, handlelength=1.2, labelcolor=INK_2)
    heading(ax, "Single images on fast flybys", "Asteroids faster than 2.5 arcsec per second")
    fig.text(0.02, 0.93, "One cause that can be measured: fractions that are cut off", fontsize=17, fontweight="bold")
    fig.text(0.02, 0.872, "Some stations send the time of an image in whole seconds. If the fraction is dropped and not rounded, the time comes out "
             "early by 0 to 1 s, half a second on average.", fontsize=10.2, color=INK_2)
    write(fig, target / "cause")


def tests(target):
    fig, axes = plt.subplots(1, 4, figsize=(13.4, 4.6))
    fig.subplots_adjust(left=0.045, right=0.985, top=0.7, bottom=0.125, wspace=0.27)

    def compare(ax, x, y, low, high, title, note, x_label, y_label):
        square(ax, low, high, title, note + f", correlation {np.corrcoef(x, y)[0, 1]:.2f}")
        ax.scatter(x, y, s=22, color=EARLY, alpha=0.75, linewidths=0.6, edgecolors=SURFACE, zorder=3)
        ax.set_xlabel(x_label)
        ax.set_ylabel(y_label)

    p = pd.read_csv(RESULTS / "all_periods.csv")
    p = p[(p.error_s != "above 0.25") & (p.second_program_error_s != "above 0.25") & (p.asteroids != "3 to 7")]
    compare(axes[0], p.offset_s, p.second_program_s, -4.6, 1.6, "Two programs agree", f"Written separately, with their own orbits;\n{len(p)} periods",
            "first program (s)", "second program (s)")
    h = pd.read_csv(RESULTS / "halves.csv")
    h = h[(h.residuals == "along the track") & (h.error_A < 0.15) & (h.error_B < 0.15)]
    compare(axes[1], h.offset_A, h.offset_B, -4.6, 1.6, "Two halves of the asteroids agree", f"Different asteroids in each half;\n{len(h)} periods",
            "offset from half 1 (s)", "offset from half 2 (s)")
    c = pd.read_csv(RESULTS / "satellites.csv")
    compare(axes[2], c.offset_s, c.direct_s, -4.6, 1.6, "Checked stations agree", f"Compared with four stations that test their\ntimes on satellites; {len(c)} periods",
            "offset from this work (s)", "direct comparison (s)")

    h = pd.read_csv(RESULTS / "heldout.csv")
    ax, x = axes[3], np.arange(len(h))
    heading(ax, "Errors shrink on new flybys", "Typical time error on flybys left out of the\nsolution, stations with a known offset")
    for i, row in h.iterrows():
        ax.plot([i, i], [row.typical_before_s, row.typical_after_s], color="#59606e", linewidth=2, zorder=2)
    ax.plot(x, h.typical_before_s, "o", color=LATE, markersize=8, label="as reported", zorder=3)
    ax.plot(x, h.typical_after_s, "o", color=EARLY, markersize=8, label="corrected", zorder=3)
    ax.set_xticks(x, ["up to 0.5", *(f"{a:g} to {b:g}" for a, b in zip(h.speed_from[1:-1], h.speed_to[1:-1])), "over 5"], fontsize=9)
    ax.set_xlabel("speed on the sky (arcsec per second)")
    ax.set_ylabel("typical time error (s)")
    ax.set_ylim(0, max(h.typical_before_s) * 1.25)
    ax.set_xlim(-0.5, len(h) - 0.5)
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper right", frameon=False, fontsize=9, handletextpad=0.2, borderpad=0, labelcolor=INK_2)
    fig.text(0.02, 0.93, "Four tests of the station offsets", fontsize=17, fontweight="bold")
    write(fig, target / "tests")


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    out.mkdir(parents=True, exist_ok=True)
    histories(out)
    cause(out)
    tests(out)
