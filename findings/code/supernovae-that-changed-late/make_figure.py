"""Draws the figure from the tables in this folder. Usage: python3 make_figure.py out.webp"""
import csv, os, sys
sys.dont_write_bytecode = True
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import ztf_lightcurve as z

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda f: list(csv.DictReader(open(os.path.join(HERE, f))))
VLA, ASK, INK, GREY = "#1f5fa8", "#c4551c", "#222222", "#9a9a9a"
plt.rcParams.update({"font.size": 15, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#555555",
                     "font.family": "DejaVu Sans"})
EXPL = {"SN 2004et": (2004, 9, 22), "PTF10xfl": (2010, 9, 17)}


def age(name, date):
    from datetime import date as D
    return (D.fromisoformat(date) - D(*EXPL[name])).days / 365.25


fig = plt.figure(figsize=(15, 10.4))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.02], hspace=0.42, wspace=0.17, left=0.065, right=0.985, top=0.925, bottom=0.075)

ax = fig.add_subplot(gs[0, 0])
R = [r for r in read("radio.csv") if r["object"] == "SN 2004et" and r["telescope"] == "VLASS"]
x = [age("SN 2004et", r["date"]) for r in R]
ax.errorbar(x, [float(r["flux_mJy"]) for r in R], [float(r["error_mJy"]) for r in R], fmt="o-", ms=11, lw=2.5, color=VLA, capsize=4)
ax.set(xlim=(13.8, 20.6), ylim=(0, 3.3), xlabel="years since the explosion", ylabel="brightness at 3 GHz (mJy)")
ax.set_title("SN 2004et brightens in radio", loc="left", fontsize=18, fontweight="bold")
ax.text(14.75, 0.62, "2019", color=INK, ha="center"); ax.text(17.1, 1.12, "2021", color=INK, ha="center"); ax.text(19.85, 2.33, "2024", color=INK, ha="center")
ax.text(14.1, 2.85, "VLASS, the only telescope\nthat shows the rise", color=VLA)

ax = fig.add_subplot(gs[0, 1])
P = [r for r in read("radio.csv") if r["object"] == "PTF10xfl"]
for tel, c, m, lab in (("VLASS", VLA, "o", "VLASS, 3 GHz"), ("ASKAP", ASK, "s", "ASKAP, 0.9 and 1.4 GHz")):
    q = [r for r in P if r["telescope"] == tel]
    ax.errorbar([age("PTF10xfl", r["date"]) for r in q], [float(r["flux_mJy"]) for r in q], [float(r["error_mJy"]) for r in q],
                fmt=m + ("-" if tel == "VLASS" else ""), ms=11, lw=2.5, color=c, capsize=4)
ax.axhline(0, color=GREY, lw=1)
ax.text(6.45, 0.93, "VLASS, 3 GHz", color=VLA); ax.text(10.6, 1.46, "ASKAP, 0.9 and 1.4 GHz", color=ASK)
ax.set(xlim=(6.3, 15.8), ylim=(-0.05, 1.75), xlabel="years since the explosion", ylabel="brightness (mJy)")
ax.set_title("PTF10xf\u200cl shines late, then fades", loc="left", fontsize=18, fontweight="bold")

sub = gs[1, :].subgridspec(1, 2, width_ratios=[1.75, 1], wspace=0.17)
ax = fig.add_subplot(sub[0])
rows = z.load(); c = z.corrected(rows, z.zero_levels(rows))
e = [r for r in c if r["f"] == "r" and -900 < r["day"] < 700]
ax.plot([r["day"] for r in e], [r["s"] for r in e], ".", color="#d9a9a0", ms=6, zorder=1)
for field, fill in (("1594", "white"), ("598", "#b0281a")):
    B = [z.binned(c, "r", a, b, field) for a, b in z.SPANS]; B = [b for b in B if b]
    ax.errorbar([b[0] for b in B], [b[1] for b in B], [b[2] for b in B], fmt="o", ms=9, color="#b0281a", mfc=fill, mew=2, capsize=4, lw=2, zorder=3)
import math
t = [120 + 5 * i for i in range(118)]
s0 = z.binned(c, "r", 150, 185)
ax.plot(t, [s0[1] * math.exp(-(d - s0[0]) / 111.3) for d in t], "--", color=INK, lw=1.8)
ax.annotate("what radioactive decay\nalone would leave", (232, 39), (128, 5), color=INK, fontsize=14, arrowprops=dict(arrowstyle="-", color=INK, lw=1))
B = [z.binned(c, "g", a, b) for a, b in ((150, 185), (315, 350), (400, 480), (480, 560))]; B = [b for b in B if b]
ax.errorbar([b[0] for b in B], [b[1] for b in B], [b[2] for b in B], fmt="s", ms=8, color="#2e7d32", capsize=4, lw=2, zorder=3)
ax.text(562, 13, "green light", color="#2e7d32"); ax.text(556, 84, "red light", color="#b0281a")
ax.axhline(0, color=GREY, lw=1)
ax.set(xlim=(110, 700), ylim=(-8, 118), xlabel="days since the top of July 2024", ylabel="light above the galaxy (µJy)")
ax.set_title("SN 2024pkt grows brighter again: ZTF ...", loc="left", fontsize=18, fontweight="bold")

ax = fig.add_subplot(sub[1])
S = read("spherex_exposures.csv")
def epochs(name):
    o = []
    for a, b in ((60700, 60960), (60960, 61090), (61090, 61260)):
        v = [r for r in S if r["object"] == name and a < float(r["mjd"]) < b]
        w = [1 / float(r["error_fit"]) ** 2 for r in v]; f = [float(r["flux_fit_mJy"]) for r in v]
        m = sum(p * q for p, q in zip(w, f)) / sum(w)
        chi = sum(p * (q - m) ** 2 for p, q in zip(w, f)) / (len(v) - 1)
        o.append((sum(float(r["mjd"]) for r in v) / len(v) - z.PEAK, m, (max(1, chi) / sum(w)) ** .5))
    return o
for i in range(1, 5):
    o = epochs(f"galaxy {i}"); ax.plot([p[0] for p in o], [p[1] - o[0][1] for p in o], "-", color=GREY, lw=1.8)
o = epochs("SN 2024pkt")
ax.errorbar([p[0] for p in o], [p[1] - o[0][1] for p in o], [p[2] for p in o], fmt="o-", ms=11, lw=2.5, color="#6a3d9a", capsize=4)
ax.text(330, -0.135, "four other galaxies", color="#6f6f6f", fontsize=14)
ax.set(xlim=(300, 760), ylim=(-0.17, 0.42), xlabel="days since the top", ylabel="infrared change, 3.8 to 5 µm (mJy)")
ax.set_title("... and SPHEREx", loc="left", fontsize=18, fontweight="bold")
fig.savefig(sys.argv[1], dpi=107, facecolor="white", pil_kwargs={"quality": 80, "method": 6} if sys.argv[1].endswith(".webp") else {})
