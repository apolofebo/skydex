#!/usr/bin/env python3
"""Draws figure.webp from the tables of this folder (needs numpy, matplotlib, pillow).  python3 make_figure.py OUT.webp"""
import csv, os, sys, io
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec, GridSpecFromSubplotSpec
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__)) + "/"
rd = lambda n: list(csv.DictReader(open(H + n)))
C = (255 - np.loadtxt(H + "cutouts.csv", delimiter=",", dtype=int)).astype("uint8")   # 0 white to 255 black, inverse hyperbolic sine scale; columns: stars 1 to 3; rows: Hubble, Euclid
HU, EU, GA, ZR, SP = "#1f1f1f", "#b0207a", "#1f6fd0", "#d1471b", "#8a7a1a"
plt.rcParams.update({"font.size": 11.5, "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 12.5, "font.family": "DejaVu Sans"})
fig = plt.figure(figsize=(10, 10.2))
G = GridSpec(3, 3, figure=fig, width_ratios=[1, 1, 2.35], left=.012, right=.985, top=.945, bottom=.055, wspace=.06, hspace=.42)


def pic(ax, i, j, half, title):
    n = 91 if i == 0 else 129   # pixels of 0.1 (star 1) or 0.05 arcsec
    ax.imshow(C[j * 129:j * 129 + n, i * 129:i * 129 + n], cmap="gray", vmin=0, vmax=255, extent=[half, -half, -half, half])
    th = np.linspace(0, 2 * np.pi, 90); r = half * .16
    ax.plot(r * np.cos(th), r * np.sin(th), color=EU, lw=1.8)
    ax.plot([half * .9, half * .9 - 1], [-half * .88] * 2, color="k", lw=2.5); ax.text(half * .9 - .5, -half * .82, '1"', ha="center", va="bottom", fontsize=11)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_title(title, fontsize=11.5, pad=4)
    for s in ax.spines.values(): s.set_visible(True); s.set_color("#888")


def frac(d):
    import datetime as D
    a = D.date.fromisoformat(d); return a.year + (a.timetuple().tm_yday - .5) / 365.25


yr = lambda m: 2000 + (float(m) - 51544.5) / 365.25
B = rd("brightness.csv")
heads = ["1  Nova M81 2024-12a = M81 J095619.39+690234.3: a dusty star flares up", "2  M81 J095601.44+690416.4: down to about an eighth", "3  M81 J095512.32+685911.9: up and down"]
for i, (half, t1, t2) in enumerate(((4.5, "Hubble, 1.6 µm, 2010", "Euclid, 1.8 µm, 2024"), (3.2, "Hubble, 0.6 µm, 2006", "Euclid, 0.7 µm, 2024"), (3.2, "Hubble, 0.6 µm, 2005", "Euclid, 0.7 µm, 2024"))):
    p1, p2 = fig.add_subplot(G[i, 0]), fig.add_subplot(G[i, 1]); pic(p1, i, 0, half, t1); pic(p2, i, 1, half, t2)
    fig.text(.012, p1.get_position().y1 + .030, heads[i], fontsize=13.5, fontweight="bold", va="bottom")

# star 1: quiet years and outburst on one scale (magnitudes above the quiet level)
g = GridSpecFromSubplotSpec(1, 2, subplot_spec=G[0, 2], width_ratios=[1, 1.25], wspace=.08)
bb = G[0, 2].get_position(fig)
q, o = fig.add_subplot(g[0]), fig.add_subplot(g[1])
med = {}
for b, m, c, l in (("3.6um", "s", SP, "Spitzer 3.6 µm"), ("4.5um", "D", "#c9b74a", "Spitzer 4.5 µm")):
    S = [r for r in rd("spitzer_star1.csv") if r["band"] == b]
    q.errorbar([float(r["year"]) for r in S], [2.5 * np.log10(float(r["flux_over_median"])) for r in S], [1.086 * float(r["scatter_of_like_stars"]) for r in S], fmt=m, ms=4.5, color=c, lw=.8, label=l)
q.plot([2002.4, 2004.7], [.1, 0], "o", color=HU, ms=6.5, label="Hubble 0.8 µm")
z = [r for r in rd("ztf_stacks_star1.csv") if r["band"] == "r" and float(r["flux_above_2022_2024_zp25"]) != 0]
quiet = 23.71
for r in z:
    f, e = float(r["flux_above_2022_2024_zp25"]) * 1.35, float(r["error"]) * 1.35; x0, x1 = yr(r["mjd_first"]), yr(r["mjd_last"]); x = (x0 + x1) / 2
    if f > 3 * e:
        y = quiet - (25 - 2.5 * np.log10(f)); o.errorbar([x], [y], xerr=[[x - x0], [x1 - x]], yerr=1.086 * e / f, fmt="o", color=ZR, ms=7, lw=1.5, label="ZTF, red light" if r is z[1] else None)
    else:
        y = quiet - (25 - 2.5 * np.log10(3 * e)); o.plot([x0, x1], [y, y], color=ZR, lw=1.5); o.annotate("", (x, y - .5), (x, y), arrowprops=dict(arrowstyle="-|>", color=ZR, lw=1.5))
o.errorbar([frac("2024-10-20") - .025], [1.80], .28, fmt="*", color=EU, ms=15, label="Euclid 1.8 µm"); o.errorbar([frac("2024-10-20") + .025], [1.74], .20, fmt="*", mfc="w", color=EU, ms=13, label="Euclid 0.7 µm")
o.axvline(frac("2024-12-27"), color="#777", lw=1, ls=(0, (4, 3))); o.text(frac("2024-12-27") + .03, 4.05, "reported as\nprobable nova", fontsize=10.5, color="#444", va="top")
for a_ in (q, o): a_.set_ylim(-.75, 4.1); a_.axhline(0, color="#bbb", lw=.8, zorder=0)
q.set_xlim(2001.5, 2020.7); q.set_xticks([2005, 2012, 2019]); o.set_xlim(2024.62, 2026.12); o.set_xticks([2025, 2026]); o.spines["left"].set_visible(False); o.tick_params(left=False, labelleft=False)
q.set_ylabel("magnitudes brighter\nthan before"); q.legend(loc="upper left", fontsize=10.5, frameon=False, handletextpad=.2, borderpad=0); o.legend(loc="lower right", fontsize=10.5, frameon=False, handletextpad=.2, borderpad=.1, bbox_to_anchor=(1.02, .0))

# star 2
a = fig.add_subplot(G[1, 2]); Q = [r for r in rd("gaia_dr4.csv") if r["star"] == "2"]
a.errorbar([float(r["year"]) for r in Q], [float(r["g_mag"]) + .105 for r in Q], [float(r["g_mag_error"]) for r in Q], fmt="o", ms=4, lw=.7, color=GA, label="Gaia")
S = [r for r in B if r["star"] == "2" and r["telescope"] == "Hubble" and r["band"] != "F435W"]
a.plot([frac(r["date"]) for r in S], [float(r["mag_ab_aperture"]) for r in S], "o", color=HU, ms=8, label="Hubble"); a.plot([frac("2024-10-20")], [21.50], "*", color=EU, ms=16, label="Euclid")
a.set_ylim(21.95, 18.8); a.set_xlim(2003.5, 2026.2); a.legend(loc="upper right", fontsize=11, frameon=False); a.set_ylabel("magnitude (AB)")

# star 3
a = fig.add_subplot(G[2, 2]); Q = [r for r in rd("gaia_dr4.csv") if r["star"] == "3"]
a.errorbar([float(r["year"]) for r in Q], [float(r["g_mag"]) + .105 for r in Q], [float(r["g_mag_error"]) for r in Q], fmt="o", ms=4, lw=.7, color=GA, label="Gaia")
Z = [r for r in rd("ztf_star3.csv") if r["band"] == "r"]; t = np.array([float(r["year"]) for r in Z]); m = np.array([float(r["mag"]) for r in Z])
bins = np.arange(2018, 2026.01, 1 / 3); lab = "ZTF, red light"
for b0 in bins:
    k = (t >= b0) & (t < b0 + 1 / 3)
    if k.sum() >= 4: a.errorbar([np.median(t[k])], [np.median(m[k])], 1.25 * m[k].std(ddof=1) / k.sum() ** .5, fmt="s", ms=6, color=ZR, lw=1.2, label=lab); lab = None
S = [r for r in B if r["star"] == "3" and r["telescope"] == "Hubble" and r["band"] == "F606W"]
a.plot([frac(r["date"]) for r in S], [float(r["mag_ab_aperture"]) for r in S], "o", color=HU, ms=8, label="Hubble"); a.plot([frac("2024-10-20")], [21.75], "*", color=EU, ms=16, label="Euclid")
a.set_ylim(22.1, 19.75); a.set_xlim(2003.5, 2026.2); a.legend(loc="lower left", fontsize=11, frameon=False, ncol=2, columnspacing=1, bbox_to_anchor=(.08, .0)); a.set_ylabel("magnitude (AB)")
for ax in fig.axes:
    if ax.get_ylabel(): p = ax.get_position(); ax.set_position([p.x0 + .055, p.y0, p.width - .055, p.height])
buf = io.BytesIO(); fig.savefig(buf, dpi=160, format="png"); buf.seek(0)
out = sys.argv[1] if len(sys.argv) > 1 else "figure.webp"; Image.open(buf).convert("RGB").save(out, quality=88, method=6); print(out, os.path.getsize(out))
