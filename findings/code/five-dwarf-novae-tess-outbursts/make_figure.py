#!/usr/bin/env python3
"""Draws the figure from the tables in this folder (needs numpy, matplotlib and Pillow). Usage: python3 make_figure.py figure.webp"""
import csv, io, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
INK, INK2, GRID, AXIS = "#191919", "#5c5c5c", "#e7e7e7", "#c2c2c2"
STYLE = {"TESS": ("#257de0", "o"), "ZTF": ("#f47230", "s"), "Gaia": ("#00a383", "D"), "SkyMapper, ATLAS": ("#f2a600", "^")}
BLUE = STYLE["TESS"][0]


def table(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


column = lambda rows, k: np.array([float(r[k]) for r in rows])
fit = lambda X, y, w=1.0: np.linalg.solve(X.T @ (X * np.broadcast_to(w, len(y))[:, None]), X.T @ (np.broadcast_to(w, len(y)) * y))
waves = lambda p, n: np.array([np.ones(len(p))] + [g(2 * np.pi * k * p) for k in range(1, n + 1) for g in (np.cos, np.sin)]).T


def bins(phase, v, n, w=None):
    """Average in n equal parts of a cycle, with the standard error."""
    k = [(phase >= i / n) & (phase < (i + 1) / n) for i in range(n)]
    return np.array([phase[q].mean() for q in k]), np.array([np.average(v[q], weights=None if w is None else w[q]) for q in k]), np.array([v[q].std(ddof=1) / q.sum() ** 0.5 for q in k])


# Each fold returns the phase (top of the hump at half a cycle), the change of light in percent and its error.
def fold_j0856():
    r = table("gaia_j0856_tess_sector93.csv")
    t, f = column(r, "btjd"), column(r, "flux_e_per_s")
    k = (t > 3852.0) & (t < 3854.6)
    t, f = t[k], f[k]
    for _ in range(2):                                       # slow change: a cubic curve
        c = np.polyfit(t - 3853.3, f, 3)
        res = f - np.polyval(c, t - 3853.3)
        k = abs(res) < 4.5 * 1.4826 * np.median(abs(res))
        t, f, res = t[k], f[k], res[k]
    v = 100 * res / np.polyval(c, t - 3853.3)
    q = fit(waves(t * 24 / 2.132, 1), v)
    return bins((t * 24 / 2.132 - np.arctan2(q[2], q[1]) / 2 / np.pi + 0.5) % 1, v, 16)


def fold_ztf20aavtfxl(sector, a, b, minutes):
    r = [x for x in table("ztf20aavtfxl_tess_light.csv") if int(x["sector"]) == sector and a < float(x["time_btjd"]) < b]
    t, y = column(r, "time_btjd"), column(r, "star")
    slow = np.array([np.median(y[np.abs(t - x) < 0.2505]) for x in t])       # slow change: a running median over half a day
    v = 100 * (y - slow) / np.median(slow)
    k = np.abs(v) < 4 * 1.4826 * np.median(np.abs(v))
    p, v = (t[k] - t[0]) * 1440 / minutes, v[k]
    q = fit(waves(p, 1), v)
    return bins((p - np.arctan2(q[2], q[1]) / 2 / np.pi + 0.5) % 1, v, 12)


def fold_j114358(year, a, b):
    r = [x for x in table("j114358_tess_humps.csv") if x["outburst"] == year]
    o = [x for x in table("j114358_hump_times.csv") if x["outburst"] == year]
    t, f, level = (column(r, k) for k in ("bjd_minus_2457000", "flux_e_per_s", "level_e_per_s"))
    p = (t - t[0]) / 0.0643 - np.interp(t, column(o, "bjd_minus_2457000"), column(o, "late_by_cycles"))      # drift taken out
    k = (t > a) & (t < b)
    p, v, w = p[k], 100 * (f[k] / level[k] - 1), level[k] ** 2
    x = np.linspace(0, 1, 1000, endpoint=False)
    top = x[(waves(x, 3) @ fit(waves(p, 3), v, w)).argmax()]
    return bins((p - top + 0.5) % 1, v, 25, w)


plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": AXIS,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.labelcolor": INK2, "text.color": INK})
fig = plt.figure(figsize=(7.2, 13.0), facecolor="white")
head = lambda y, text, sub: (fig.text(0.02, y, text, fontsize=16, weight="bold", va="top"), fig.text(0.02, y - 0.0235, sub, fontsize=12.5, color=INK2, va="top"))

# 1. The superhumps
head(0.992, "Three dwarf novae with superhumps", "TESS, during long outbursts. Each hump is shown twice.")
rows = (("Gaia J0856\u22127423", "one hump every 2.13 hours", [("2025", fold_j0856())]),
        ("ZTF20aavtfxl", "every 89.0 and 89.5 minutes", [("2020", fold_ztf20aavtfxl(24, 1963.0, 1968.1, 88.89)), ("2024", fold_ztf20aavtfxl(77, 3421.0, 3423.6, 89.46))]),
        ("J114358", "every 92.6 minutes on average", [("2023", fold_j114358("2023", 3082.4, 3086.0)), ("2026", fold_j114358("2026", 4046.0, 4049.0))]))
for i, (star, what, folds) in enumerate(rows):
    y0 = 0.800 - 0.158 * i
    a = fig.add_axes([0.105, y0, 0.880, 0.104])
    a.grid(axis="y", color=GRID, lw=0.8)
    a.axhline(0, color=AXIS, lw=1, zorder=1)
    a.set_axisbelow(True)
    a.tick_params(length=0)
    for j, (year, (x, y, e)) in enumerate(folds):
        look = dict(color=BLUE, mfc=BLUE if j == 0 else "white", mec="white" if j == 0 else BLUE, mew=0.6 if j == 0 else 1.7)
        a.errorbar(np.r_[x, x + 1], np.r_[y, y], np.r_[e, e], fmt="o", ms=7 if j == 0 else 6.4, elinewidth=1.5, zorder=3 + j, **look)
        if len(folds) > 1:
            u = 0.812 + 0.108 * j
            fig.add_artist(plt.Line2D([u - 0.018], [y0 + 0.1155], marker="o", ms=8, ls="none", **look))
            fig.text(u, y0 + 0.1155, year, fontsize=12.5, va="center")
    name = fig.text(0.105, y0 + 0.1155, star, fontsize=13.5, weight="bold", va="center")
    a.annotate(what, (1, 0.5), xycoords=name, xytext=(10, 0), textcoords="offset points", fontsize=12.5, color=INK2, va="center", annotation_clip=False)
    a.set_xlim(0, 2)
    a.set_ylim(-13, 20)
    a.set_yticks([-10, 0, 10, 20])
    a.set_xticks([0, 0.5, 1, 1.5, 2])
    a.set_xticklabels(["0", "\u00bd", "1", "1\u00bd", "2"] if i == 2 else [])
    if i == 1:
        a.set_ylabel("Change of light (%)", labelpad=3)
    if i == 2:
        a.set_xlabel("Hump cycles", labelpad=2)

# 2. All outbursts
head(0.420, "All known outbursts of the five stars", "Marks above each other: one outburst, two telescopes.")
x = 0.03
for tel, (c, mk) in STYLE.items():
    fig.add_artist(plt.Line2D([x], [0.361], marker=mk, ms=11, color=c, mec="white", mew=1.2, ls="none"))
    fig.text(x + 0.022, 0.361, tel, va="center", fontsize=13)
    x += {"TESS": 0.140, "ZTF": 0.120, "Gaia": 0.130}.get(tel, 0)
year = lambda mjd: 2000 + (float(mjd) - 51544.5) / 365.25
out = table("outbursts.csv")
b = fig.add_axes([0.02, 0.026, 0.965, 0.320])
for i, star in enumerate(["Gaia J0856-7423", "ZTF20aavtfxl", "J114358", "AT 2022iwn", "ZTF19actnsda"]):
    b.plot([2014.4, 2027.0], [-i, -i], color=GRID, lw=1.6, zorder=0)
    b.text(2014.4, -i + 0.37, star.replace("J0856-", "J0856\u2212"), fontsize=13, va="center", weight="bold")
    done = set()
    for r in out:
        tel = r["telescope"] if r["telescope"] in STYLE else "SkyMapper, ATLAS"
        if r["star"] != star or (r["outburst"], tel) in done:
            continue
        done.add((r["outburst"], tel))
        both = len({v["telescope"] for v in out if v["star"] == star and v["outburst"] == r["outburst"]}) > 1
        up = 0 if not both else (0.15 if tel in ("TESS", "SkyMapper, ATLAS") else -0.15)
        b.plot(year(r["mjd"]), -i + up, STYLE[tel][1], ms=11, color=STYLE[tel][0], mec="white", mew=1.2, zorder=4)
        if "superhumps" in r["source"]:
            b.text(year(r["mjd"]), -i - (0.45 if both else 0.32), "superhumps", ha="center", va="center", fontsize=11.5, color=INK2)
b.set_xlim(2014.2, 2027.2)
b.set_ylim(-4.45, 0.6)
b.set_yticks([])
b.set_xticks(range(2015, 2027, 2))
b.text(year(59302), -0.72, "two", ha="center", va="center", fontsize=11.5, color=INK2)
b.spines["left"].set_visible(False)
b.tick_params(length=0)
buf = io.BytesIO()
fig.savefig(buf, dpi=150, format="png")
Image.open(buf).convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 else "figure.webp", "WEBP", quality=86, method=6)
