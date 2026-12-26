#!/usr/bin/env python3
"""Rebuild the figure from the tables in this folder (needs matplotlib and Pillow).

    python3 findings/code/v2896-cyg-eclipses-switched-on/figure.py
"""
import csv
import io
import math
import os
import statistics as st

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "assets", "v2896-cyg-eclipses-switched-on", "figure.webp")


def read(name):
    with open(os.path.join(HERE, name), newline="") as fh:
        return list(csv.DictReader(fh))


P = [r for r in read("plates.csv") if r["depth_aperture_A"]]
for r in P:
    r["y"] = float(r["year"]); r["d"] = float(r["depth_aperture_A"]); r["ph"] = float(r["phase_linear"])
T = read("tess_template.csv")
tph = [float(r["phase"]) for r in T]; tdm = [float(r["depth_mag"]) for r in T]
S = read("tess_depths.csv")

BLUE, ORANGE, INK, GREY = "#257de0", "#e4572e", "#191919", "#9a9a9a"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
fig = plt.figure(figsize=(9.6, 6.4), dpi=100)
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], hspace=0.42, wspace=0.22)
YLIM = (0.75, -0.45)


def fold(ax, sel, color, title):
    ax.plot(tph, tdm, color=GREY, lw=1.4, zorder=1, label="today's eclipses (TESS)")
    x = [r["ph"] for r in P if sel(r["y"])]; y = [r["d"] for r in P if sel(r["y"])]
    out = [(a, b) for a, b in zip(x, y) if b > YLIM[0]]
    ax.scatter(x, [min(b, YLIM[0] - 0.02) for b in y], s=26, color=color, edgecolor="white", lw=0.5, zorder=3,
               label="Harvard plates")
    for a, b in out:
        ax.annotate("%+.2f" % b, (a, YLIM[0] - 0.02), xytext=(6, 2), textcoords="offset points", fontsize=8, color=color)
    ax.axhline(0, color=GREY, lw=0.6, ls=":")
    ax.set_xlim(-0.5, 0.5); ax.set_ylim(*YLIM)
    ax.set_xlabel("Orbital phase (0 = main eclipse; TESS clock)")
    ax.set_title(title, loc="left", fontsize=11)


ax1 = fig.add_subplot(gs[0, 0])
fold(ax1, lambda y: y < 1954, BLUE, "1896-1953: no eclipse")
ax1.set_ylabel("Fainter by (mag)")
ax1.legend(loc="lower left", frameon=False, fontsize=8.5)
ax2 = fig.add_subplot(gs[0, 1])
fold(ax2, lambda y: y > 1978.5, ORANGE, "1979-1989: eclipses")

# bottom: depth of the main eclipse by year
ax3 = fig.add_subplot(gs[1, :])
refs = [r["d"] for r in P if r["reference_plate"] == "1"]
sdr = 1.4826 * st.median([abs(v) for v in refs])


def era(lo, hi, key):
    d = [float(r["depth_aperture_A"]) for r in P
         if lo < r["y"] < hi and float(r["tess_depth_at_phase_" + key]) > 0.15]
    yr = [r["y"] for r in P if lo < r["y"] < hi and float(r["tess_depth_at_phase_" + key]) > 0.15]
    return st.mean(yr), st.mean(d), max(st.stdev(d), sdr) / math.sqrt(len(d)), len(d)


pts = [(1890, 1954, "linear", BLUE, "1896-1953\nn = 16", (0, 14)),
       (1954, 1970, "linear", BLUE, "1954-1969\nn = 5", (0, 14)),
       (1970, 1978.5, "quadratic", ORANGE, "1970-1978\nn = 9, weak", (26, 4)),
       (1978.5, 1990, "quadratic", ORANGE, "1979-1989\nn = 9", (-34, 8))]
for lo, hi, key, c, lab, off in pts:
    x, y, e, n = era(lo, hi, key)
    weak = lo == 1970
    ax3.errorbar(x, y, yerr=e, fmt="o", ms=7, color=c, mfc="white" if weak else c, capsize=3, lw=1.3)
    ax3.annotate(lab, (x, y), xytext=off, textcoords="offset points", ha="center", fontsize=8, color=c)
ty = [float(r["year"]) for r in S]
ax3.plot(ty, [float(r["primary_depth_r2.5px"]) for r in S], "s", ms=5, color=INK, label="TESS, main eclipse")
ax3.plot(ty, [float(r["secondary_depth_r2.5px"]) for r in S], "s", ms=5, mfc="white", color=INK,
         label="TESS, second eclipse")
ax3.errorbar([], [], fmt="o", color=BLUE, label="Harvard plates, main eclipse (open: weak)")
ax3.axhline(0, color=GREY, lw=0.6, ls=":")
ax3.set_xlim(1885, 2030); ax3.set_ylim(-0.12, 0.45)
ax3.set_xlabel("Year"); ax3.set_ylabel("Eclipse depth (mag)")
ax3.set_title("Depth by year: none before 1954, about 0.25 mag in the 1980s, shallower in TESS since 2019",
              loc="left", fontsize=11)
ax3.legend(loc="upper left", frameon=False, fontsize=8.5)

buf = io.BytesIO()
fig.savefig(buf, format="png", dpi=100, bbox_inches="tight")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
Image.open(buf).convert("RGB").save(OUT, "WEBP", quality=80, method=6)
print(OUT, os.path.getsize(OUT), "bytes")
