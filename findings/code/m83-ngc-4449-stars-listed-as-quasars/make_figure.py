#!/usr/bin/env python3
"""Draws the figure from the tables in this folder: python3 make_figure.py figure.webp   (needs numpy, matplotlib and Pillow)"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); T = lambda n: list(csv.DictReader(open(os.path.join(H, n), newline="", encoding="utf-8")))
O, G = "#c24e00", "#00785a"
plt.rcParams.update({"font.size": 17, "axes.spines.top": False, "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 20, "axes.titlelocation": "left"})
fig, (b, c) = plt.subplots(2, 1, figsize=(10, 12), gridspec_kw=dict(height_ratios=[1.05, 1.2], hspace=.34))

h = T("hubble.csv"); W = {"F275W": (271, 20), "F336W": (335.5, 25), "F435W": (433, 35), "F438W": (432.5, 30), "F502N": (501, 4), "F547M": (545, 32), "F550M": (558, 27), "F555W": (536, 50), "F657N": (656.7, 6), "F658N": (658.4, 4), "F660N": (660, 2), "F673N": (676.6, 6), "F814W": (805, 75)}
def seds(name, dates, col, mark, dy):
    for r in h:
        if r["star"] == name and (r["date"], r["filter"]) in dates:
            x, w = W[r["filter"]]; y = float(r["mag_AB"]) + dy; z = r["filter"] in ("F657N", "F658N", "F660N")
            b.errorbar(x, y, xerr=w, fmt=mark, color=col, ms=15 if z else 9, mfc="white" if z else col, mew=2.5, lw=2)
seds("J133654.85-294815.3", {("2012-07-22", "F336W"), ("2012-08-27", "F435W"), ("2012-08-31", "F502N"), ("2012-08-31", "F547M"), ("2012-08-27", "F658N"), ("2012-07-22", "F657N"), ("2012-08-31", "F673N"), ("2012-08-27", "F814W")}, G, "s", 0)
seds("J122809.11+440640.3", {("2014-07-09", "F336W"), ("2014-07-09", "F275W"), ("2005-11-10", "F435W"), ("2005-11-18", "F502N"), ("2005-11-18", "F550M"), ("2005-11-17", "F658N"), ("2005-11-18", "F660N"), ("2005-11-17", "F814W")}, O, "o", 1)
b.axvspan(240, 490, color="#e9e4f2", zorder=0); b.text(250, 18.55, "a quasar at Gaia's redshift\nof 4.4 would be dark here", color="#5b3f8c", va="center"); b.axvline(656.5, color="#888888", ls=":", lw=1.5); b.text(668, 18.55, "Hα", color="#555555", va="center")
b.set_xlim(240, 890); b.set_ylim(22.6, 18.1); b.set_yticks([19, 20, 21, 22]); b.set_ylabel("magnitude (up = brighter)"); b.set_xlabel("wavelength (nm)"); b.set_title("M83 and NGC 4449: light at Hα in Hubble's filters")
b.text(886, 19.55, "M83, 2012", color=G, weight="bold", ha="right"); b.text(886, 22.15, "NGC 4449, 2005 and 2014 (drawn 1 mag lower)", color=O, weight="bold", ha="right")

g = T("gaia_g.csv")
for name, col, mk in (("J122809.11+440640.3", O, "o"), ("J133654.85-294815.3", G, "o")):
    c.plot([float(r["year"]) for r in g if r["star"] == name], [float(r["G_mag"]) for r in g if r["star"] == name], mk, color=col, ms=5, alpha=.75, mew=0)
yr = lambda d: int(d[:4]) + (int(d[5:7]) - .5) / 12
for name, col, dd in (("J133654.85-294815.3", G, ("2004-07-28", "2012-08-27")), ("J122809.11+440640.3", O, ("2005-11-10",))):
    p = [(yr(r["date"]), float(r["mag_AB"])) for r in h if r["star"] == name and r["filter"] == "F555W" and r["date"] in dd]; c.plot(*zip(*p), "D", color=col, ms=13, mfc="white", mew=3)
z = {}
for r in T("ztf_ngc4449_star.csv"):
    if r["band"] == "g": z.setdefault(int(float(r["year"])), []).append(float(r["mag"]))
c.plot([y + .3 for y in z], [np.median(v) for v in z.values()], "^", color=O, ms=11)
d = T("decam_m83.csv"); k = [n for n in d[0] if n.startswith("mag_")]; w = []
for s in ("1", "2"):
    q = [n for n in k if n.startswith(f"mag_{s}arc")]
    for p in q[3:]: w.append(float(d[0][p]) - float(d[0][q[0]]) - np.median([float(r[p]) - float(r[q[0]]) for r in d[1:] if r[p] and r[q[0]]]))
now = np.median([float(r["G_mag"]) for r in g if r["star"].startswith("J133654") and 2018 < float(r["year"]) < 2018.6]); c.plot([2013.36, 2018.24], [now - np.mean(w), now], "s", color=G, ms=12, mfc="white", mew=3)
c.set_xlim(2003.3, 2026.4); c.set_ylim(21.5, 18.5); c.set_yticks([19, 20, 21]); c.set_xticks([2005, 2010, 2015, 2020, 2025]); c.set_ylabel("magnitude (up = brighter)"); c.set_title("Both changed strongly")
c.text(2021.2, 18.83, "NGC 4449", color=O, weight="bold"); c.text(2020.6, 20.2, "M83", color=G, weight="bold")
c.text(2003.7, 18.82, "diamonds: Hubble  dots: Gaia  triangles: ZTF\nsquares: DECam, set to Gaia in 2018", color="#555555", va="center")
fig.subplots_adjust(left=.105, right=.985, top=.96, bottom=.045); fig.savefig(sys.argv[1] + ".png", dpi=100); Image.open(sys.argv[1] + ".png").convert("RGB").save(sys.argv[1], quality=84, method=6)
