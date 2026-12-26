#!/usr/bin/env python3
"""Draws the figure from the tables in this folder: python3 make_figure.py figure.webp   (needs numpy, matplotlib and Pillow)"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); T = lambda n: list(csv.DictReader(open(os.path.join(H, n), newline="", encoding="utf-8")))
B, O, K = "#0b5fa5", "#c24e00", "#222222"
plt.rcParams.update({"font.size": 17, "axes.spines.top": False, "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 20, "axes.titlelocation": "left"})
fig, (a, b) = plt.subplots(2, 1, figsize=(10, 11), gridspec_kw=dict(height_ratios=[1.1, 1], hspace=.36))

g = T("gaia_g.csv"); a.plot([float(r["year"]) for r in g], [float(r["G_mag"]) for r in g], "o", color=B, ms=8, alpha=.75, mew=0)
P = (("mag_december_2015", 2015.93), ("mag_august_september_2016", 2016.67)); D = {}
for r in T("decam.csv"): D.setdefault(r["filter"], []).append(r)
for i, f in enumerate("gr"):
    s = D[f][0]; y = [0]
    for p, _ in P: y.append(float(s[p]) - float(s["mag_december_2014"]) - np.median([float(r[p]) - float(r["mag_december_2014"]) for r in D[f][1:] if r[p]]))
    a.plot(np.array([2014.96] + [t for _, t in P]) + (i - .5) * .07, np.array(y) + 19.42, "s", color=O, ms=11, mfc="white", mew=2.5)
a.set_xlim(2014.4, 2020.2); a.set_ylim(20.5, 19.2); a.set_yticks([19.5, 20, 20.5]); a.set_ylabel("magnitude (up = brighter)"); a.set_title("Two telescopes see the star fade")
a.text(2017.0, 19.3, "dots: Gaia", color=B, weight="bold", va="center"); a.text(2017.0, 19.37, "squares: DECam, green and red,\nset to Gaia in December 2014", color=O, weight="bold", va="top")

s = T("muse_spectrum.csv"); l = np.array([float(r["wavelength_air_A"]) for r in s]); f = np.array([float(r["star"]) for r in s])
n = np.array([f[i] / np.median(f[max(0, i - 90):i + 91]) for i in range(len(f))]); k = (l > 4780) & (l < 6780)
b.plot(l[k] / 10, n[k], color=K, lw=1); b.set_ylim(.4, 6.3); b.set_xlim(478, 678); b.set_yticks([1, 3, 5]); b.set_ylabel("light (starlight = 1)"); b.set_xlabel("wavelength (nm)")
b.set_title("The VLT spectrum shows a star in NGC 253")
for x, y, t in ((488.5, 3.6, "hydrogen"), (516.6, 2.15, "iron"), (532.5, 2.5, "iron"), (569, 2.15, "nitrogen"), (596, 2.15, "helium"), (610, 5.6, "hydrogen (Hα)\npeak: 30"), (669.5, 3.3, "sulfur")): b.text(x, y, t, color="#555555", ha="left" if x in (488.5, 610) else "center", va="center")

fig.subplots_adjust(left=.105, right=.985, top=.955, bottom=.07); fig.savefig(sys.argv[1] + ".png", dpi=100); Image.open(sys.argv[1] + ".png").convert("RGB").save(sys.argv[1], quality=84, method=6)
