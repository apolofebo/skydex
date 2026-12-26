#!/usr/bin/env python3
"""Draws the figure from the tables beside this file (numpy, matplotlib).  python3 make_figure.py OUT.webp"""
import csv
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

H = Path(__file__).resolve().parent
P, T0 = 0.08699791, 4020.04064
INK, BLUE, ORANGE, GREY = "#222222", "#0072B2", "#D55E00", "#8a8a8a"
plt.rcParams.update({"font.size": 13, "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 13.5,
                     "axes.titlelocation": "left", "axes.edgecolor": "#555555", "font.family": "DejaVu Sans"})


def tab(n):
    return np.genfromtxt(H / n, delimiter=",", names=True)


def quiet(n):
    d = tab(n)
    t, y = d["btjd_tdb"], d["flux_small"]
    level = np.median(y)
    m = int(0.6 / np.median(np.diff(t))) | 1
    out = np.full(len(y), np.nan)
    for g in np.split(np.arange(len(t)), np.where(np.diff(t) > 0.3)[0] + 1):
        if len(g) > m:
            p = np.pad(y[g], m // 2, mode="edge")
            out[g] = y[g] - np.median(np.lib.stride_tricks.sliding_window_view(p, m), 1)
    k = np.isfinite(out)
    t, y = t[k], out[k]
    sd = 1.4826 * np.median(abs(y - np.median(y)))
    k = (y > -6 * sd) & (y < 4 * sd)
    return t[k], 100 * (y[k] - np.median(y[k])) / level, 100 * sd / level


fig = plt.figure(figsize=(11, 8.6), facecolor="white")
gs = fig.add_gridspec(1, 2, left=0.085, right=0.59, top=0.95, bottom=0.525, wspace=0.08)
gc = fig.add_gridspec(1, 1, left=0.675, right=0.99, top=0.95, bottom=0.525)
gb = fig.add_gridspec(1, 1, left=0.085, right=0.985, top=0.385, bottom=0.05)

# (a)
ax0 = None
for i, (n, title, c) in enumerate((("tess_sector098.csv", "(a) TIC 56130899", BLUE), ("comparison_star_sector098.csv", "comparison star", GREY))):
    ax = fig.add_subplot(gs[0, i], sharey=ax0)
    t, y, sd = quiet(n)
    nb = 50
    k = (((t - T0) / P + 0.5) % 1 * nb).astype(int)
    N = np.bincount(k, minlength=nb)
    m, x, e = np.bincount(k, y, nb) / N, (np.arange(nb) + 0.5) / nb - 0.5, sd / np.sqrt(N)
    ax.axhline(0, color="#cccccc", lw=0.8, zorder=0)
    ax.errorbar(np.r_[x, x + 1], np.r_[m, m], np.r_[e, e], fmt="o", ms=4, color=c, lw=1)
    ax.set_xlim(-0.5, 1.5)
    ax.set_xticks([0, 1])
    ax.set_xlabel("orbits of 125.277 min")
    ax.set_title(title)
    if i == 0:
        ax0 = ax
        ax.set_ylim(-0.125, 0.125)
        ax.set_yticks([-0.1, -0.05, 0, 0.05, 0.1])
        ax.set_ylabel("change (% of the star's light)")
        ax.annotate("eclipse", (0.03, -0.088), (0.27, -0.108), color=INK, va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=1))
        ax.text(0.72, 0.092, "hump", color=INK, ha="center")
    else:
        ax.tick_params(labelleft=False)

# (c)
ax = fig.add_subplot(gc[0, 0])
th = np.linspace(0, 2 * np.pi, 200)
ax.fill(np.r_[0.4 * np.cos(th), 0.3 * np.cos(th[::-1])], np.r_[0.4 * np.sin(th), 0.3 * np.sin(th[::-1])], color="#e4e4e4", lw=0, zorder=0)
ax.plot(0, 0, "*", ms=24, color="#F0B400", mec=INK, mew=0.8)
ax.text(0.0, -0.105, "G star", ha="center", va="center")
# results of verify.py: ZTF second fit, and Gaia without the scan of March 2017
for band, mk, lab, xy, v in (("g", "s", "ZTF g", (-0.31, 0.385), (-0.235, 0.040, 0.322, 0.046)), ("r", "o", "ZTF r", (-0.34, 0.20), (-0.250, 0.061, 0.225, 0.094))):
    ax.errorbar(v[0], v[2], v[3], v[1], fmt=mk, color=ORANGE, ms=8, lw=1.8, capsize=3, mfc="white" if band == "r" else ORANGE)
    ax.text(*xy, lab, color=ORANGE, va="center")
ax.errorbar(-0.165, 0.195, 0.034, 0.038, fmt="D", color=BLUE, ms=7, lw=2, zorder=5)
ax.text(-0.105, 0.20, "Gaia", color=BLUE, ha="right", va="center")
ax.plot(-0.631, 0.347, "x", ms=11, mew=2.4, color=INK)
ax.text(-0.79, 0.53, "background star\nwould be here", ha="right", va="center", linespacing=1.1)
ax.text(0.0, -0.35, "0.3 to 0.4″", color="#666666", ha="center", va="center")
ax.set_xlim(0.47, -0.82)
ax.set_ylim(-0.45, 0.62)
ax.set_aspect("equal", adjustable="box")
ax.set_xlabel("arcsec east (+) / west (−)")
ax.set_ylabel("arcsec north", labelpad=2)
ax.set_title("(c) where the extra light is")

# (b)
ax = fig.add_subplot(gb[0, 0])
d = tab("asassn_nights.csv")


def yr(b):
    return 2000 + (b - 2451545) / 365.25


for a, b in ((1438.0, 1464.3), (2174.2, 2200.2), (3988.5, 4046.0), (4318.6, 4345.4), (4345.5, 4371.0)):
    ax.axvspan(yr(a + 2457000) - 0.012, yr(b + 2457000) + 0.012, color=BLUE, alpha=0.28, lw=0, zorder=0)
for x, lab in ((2018.9, "TESS 5"), (2020.93, "TESS 32"), (2025.6, "TESS 98"), (2026.9, "109, 110")):
    ax.text(x, 0.375, lab, color=BLUE, ha="center", va="bottom")
up = d["brightening_mag"] > 0.045
ax.plot(yr(d["bjd"][~up]), d["brightening_mag"][~up], ".", ms=3, color="#b0b0b0")
ax.plot(yr(d["bjd"][up]), d["brightening_mag"][up], "o", ms=4.5, color=ORANGE)
ax.plot([2015.216, 2015.680, 2016.563, 2017.184], [0.33] * 4, "v", ms=9, color=INK)
ax.text(2014.98, 0.33, "Gaia", ha="right", va="center")
ax.set_ylim(-0.06, 0.37)
ax.set_xlim(2013.8, 2027.3)
ax.set_xticks(range(2014, 2028, 2))
ax.set_ylabel("brighter by (mag)")
ax.set_title("(b) outbursts in ASAS-SN, 2013 to 2026", pad=26)
fig.savefig(sys.argv[1], dpi=125, pil_kwargs={"quality": 88})
