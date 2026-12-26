"""Draws the figure from the tables in this folder. Needs numpy, matplotlib and pillow.
Usage: python3 make_figure.py OUTPUT.webp"""
import csv
import datetime as dt
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as md
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
BLUE, ORANGE, AQUA, INK, SOFT, GRID = "#257de0", "#f47230", "#00b894", "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"font.size": 11.5, "axes.edgecolor": "#b5b5b5", "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False, "axes.spines.right": False})


def rows(name):
    return list(csv.DictReader(open(HERE / name)))


def day(mjd):
    return dt.datetime(1858, 11, 17) + dt.timedelta(days=float(mjd))


def bins(t, f, e, width):
    t, f, e = (np.array(x, float) for x in (t, f, e))
    out = []
    for k in np.unique(t // width):
        z = t // width == k
        w = e[z] ** -2.0
        scatter = 1.2533 * 1.4826 * np.median(abs(f[z] - np.median(f[z]))) / z.sum() ** 0.5
        out.append((t[z].mean(), np.median(f[z]) if z.sum() > 2 else (f[z] * w).sum() / w.sum(), max(w.sum() ** -0.5, scatter)))
    return np.array(out).T


def dots(ax, t, f, e, color, label, marker="o", line=False, size=6.5):
    ax.errorbar([day(x) for x in t], f, e, fmt=marker + ("-" if line else ""), ms=size, lw=1.6 if line else 0, elinewidth=1.2,
                color=color, label=label, mec="white", mew=0.8, zorder=3)


def dress(ax, ylabel):
    ax.grid(axis="y", color=GRID, lw=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.set_ylabel(ylabel)


fig = plt.figure(figsize=(10, 11.6))
top = fig.add_gridspec(3, 1, left=0.112, right=0.985, top=0.945, bottom=0.475, hspace=0.12)
low = fig.add_gridspec(2, 3, left=0.112, right=0.985, top=0.375, bottom=0.045, hspace=0.14, wspace=0.27, height_ratios=[1.25, 1])

# AT 2022czy
a = [fig.add_subplot(top[i]) for i in range(3)]
v = rows("at2022czy_visible.csv")
s = [r for r in v if r["telescope"].startswith("ATLAS") and r["filter"] == "orange"]
dots(a[0], *bins([r["mjd"] for r in s], [r["flux_uJy"] for r in s], [r["error_uJy"] for r in s], 7), BLUE, "ATLAS")
s = [r for r in v if "Lemmon" in r["telescope"]]
dots(a[0], *bins([r["mjd"] for r in s], [r["flux_uJy"] for r in s], [r["error_uJy"] for r in s], 1), ORANGE, "Catalina (Mt Lemmon)", "s")
dress(a[0], "Visible light\n(µJy, with galaxy)")
a[0].set_ylim(90, 222)
u = [r for r in rows("at2022czy_ultraviolet.csv") if r["sharp_image"] == "yes"]
for band, color, label, mk in (("uvm2", AQUA, "Swift, 225 nm", "o"), ("u", SOFT, "Swift, 350 nm", "D")):
    s = [r for r in u if r["filter"] == band]
    f = np.array([10 ** (-0.4 * (float(r["mag_ab"]) - 23.9)) for r in s])
    e = np.array([float(r["error"]) / float(r["rate_corrected_by_stars"] or r["rate"]) for r in s]) * f
    dots(a[1], [r["mjd"] for r in s], f, e, color, label, mk)
dress(a[1], "Ultraviolet\n(µJy, with galaxy)")
a[1].set_ylim(0, 108)
x = rows("at2022czy_xrays.csv")
n = [r for r in x if r["telescope"] == "NICER"]
s = [r for r in x if r["telescope"].startswith("Swift")]
back = np.average([float(r["rate"]) for r in n if float(r["mjd"]) < 59800], weights=[float(r["exposure_s"]) for r in n if float(r["mjd"]) < 59800])
on = np.average([float(r["rate"]) for r in n if 60350 < float(r["mjd"]) < 60430], weights=[float(r["exposure_s"]) for r in n if 60350 < float(r["mjd"]) < 60430]) - back
t, f, e = bins([r["mjd"] for r in n], [r["rate"] for r in n], [r["error"] for r in n], 1)
dots(a[2], t, (f - back) / on, e / on, BLUE, "NICER, 0.4 to 1 keV")
son = [r for r in s if 60000 < float(r["mjd"]) < 60440]
base = sum(float(r["rate"]) * float(r["exposure_s"]) for r in son) / sum(float(r["exposure_s"]) for r in son)
dots(a[2], [r["mjd"] for r in s], [float(r["rate"]) / base for r in s], [float(r["error"]) / base for r in s], ORANGE, "Swift, 0.3 to 2 keV", "s")
dress(a[2], "X-rays\n(level before = 1)")
a[2].set_ylim(-0.12, 1.55)
for i, q in enumerate(a):
    q.set_xlim(dt.datetime(2023, 6, 1), dt.datetime(2024, 12, 31))
    q.axvspan(day(60442.58), day(60456.45), color="#f2d8a0", alpha=0.75, lw=0, zorder=1)
    q.xaxis.set_major_locator(md.MonthLocator(bymonth=(1, 4, 7, 10)))
    q.xaxis.set_major_formatter(md.DateFormatter("%b %Y"))
    q.legend(loc="upper right", frameon=False, ncol=1, handletextpad=0.3, borderaxespad=0.1)
    if i < 2:
        q.tick_params(labelbottom=False)
a[0].set_title("AT 2022czy: the second flare rises (visible, ultraviolet) while the X-rays go out", loc="left", fontsize=13.5, fontweight="bold")
a[2].annotate("X-rays go out between\n12 and 26 May 2024", (day(60456.45), 0.5), (14, 0), textcoords="offset points", va="center", color=INK)

# the three candidates
T = [("AT 2022jai", (2018, 3), (2025, 6)), ("2MASX J1304−2027", (2009, 6), (2025, 6)), ("WISEA J0617−5818", (2009, 6), (2025, 6))]
b = [[fig.add_subplot(low[j, i]) for i in range(3)] for j in range(2)]
z = rows("at2022jai_visible.csv")
for band, color, lab, mk in (("g", AQUA, "ZTF green", "o"), ("r", ORANGE, "ZTF red", "s")):
    s = [r for r in z if r["filter"] == band]
    t, f, e = (np.array([float(r[k]) for r in s]) for k in ("mjd", "flux_uJy", "error_uJy"))
    q = (t < 59660) | (t > 60200)
    level = (f[q] * e[q] ** -2).sum() / (e[q] ** -2).sum()
    t, f, e = bins(t, f / level, e / level, 14)
    dots(b[0][0], t, f, e, color, lab, mk, size=5)
s = [r for r in rows("j1304_panstarrs.csv") if r["filter"] == "r" and float(r["mjd"]) < 56900]
t, f, e = (np.array([float(r[k]) for r in s]) for k in ("mjd", "flux_uJy", "error_uJy"))
level = np.median(f[t < 55800])
t, f, e = bins(t, f / level, np.full(len(f), 0.013), 60)
dots(b[0][1], t, f, e, ORANGE, "Pan-STARRS red", "s", True)
for i, nm in ((1, "2MASX J13042654-2027357"), (2, "WISEA J061745.68-581822.6")):
    s = [r for r in rows("wise.csv") if r["object"] == nm]
    t, m, e = (np.array([float(r[k]) for r in s]) for k in ("mjd", "w2_mag", "w2_error"))
    q = t < (55800 if i == 1 else 59700)
    f = 10 ** (-0.4 * (m - np.median(m[q])))
    dots(b[0][i], t, f, e * f / 1.0857, BLUE, "WISE 4.6 µm", "o", True)
X = {"AT 2022jai": ([("2019-11-05", 1.0372e-14, 0.32e-14, "eROSITA"), ("2022-12-02", 4.787e-13, 0.17e-13, "XMM-Newton")], []),
     "2MASX J1304−2027": ([("2013-01-20", 1.808e-12, 6.36e-13, "XMM-Newton"), ("2020-09-15", 2.62e-14, 0.89e-14, "eROSITA")], []),
     "WISEA J0617−5818": ([("2023-08-14", 2.083e-12, 7.0e-13, "XMM-Newton")], [("2020-04-20", 2.4e-14, "eROSITA")])}
for i, (nm, lo, hi) in enumerate(T):
    p, q = b[0][i], b[1][i]
    dress(p, "Brightness (quiet = 1)" if i == 0 else "")
    dress(q, "X-rays\n(erg/s/cm²)" if i == 0 else "")
    p.set_title(nm, loc="left", fontsize=12.5, fontweight="bold")
    p.legend(loc="upper left" if i != 1 else "upper right", frameon=False, handletextpad=0.3, borderaxespad=0.1)
    for d, f, e, lab in X[nm][0]:
        d = dt.datetime.fromisoformat(d)
        q.errorbar([d], [f], [e], fmt="o", ms=7, color=BLUE if lab.startswith("XMM") else ORANGE, mec="white", mew=0.8, elinewidth=1.2, zorder=3)
        left = d.year > 2018 and not (i == 0 and lab.startswith("eR"))
        q.annotate(lab, (d, f), (-8 if left else 8, 0), textcoords="offset points", ha="right" if left else "left", va="center")
    for d, f, lab in X[nm][1]:
        d = dt.datetime.fromisoformat(d)
        q.errorbar([d], [f], [f * 0.45], uplims=True, fmt="_", ms=11, mew=1.8, color=ORANGE, elinewidth=1.4, capsize=3, zorder=3)
        q.annotate(lab + "\nlimit", (d, f), (-10, -4), textcoords="offset points", ha="right", va="center")
    q.set_yscale("log")
    q.set_ylim(5e-15, 6e-12)
    for k in (p, q):
        k.set_xlim(dt.datetime(*lo, 1), dt.datetime(*hi, 1))
        k.xaxis.set_major_locator(md.YearLocator(2 if i == 0 else 4))
        k.xaxis.set_major_formatter(md.DateFormatter("%Y"))
    p.tick_params(labelbottom=False)
b[0][0].set_ylim(0.3, 6.2)
b[0][1].set_ylim(0.8, 3.3)
b[0][2].set_ylim(0.85, 1.62)
fig.text(0.112, 0.413, "Three candidates: a galaxy's centre flares in visible or infrared light, and in X-rays", fontsize=13.5, fontweight="bold")
png = Path(sys.argv[1]).with_suffix(".png")
fig.savefig(png, dpi=150, facecolor="white")
from PIL import Image
Image.open(png).convert("RGB").save(sys.argv[1], quality=88)
