#!/usr/bin/env python3
"""Draws second_round.webp from second_round.json and second_round_results.json. Needs numpy, matplotlib, Pillow."""
import io
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(H, "second_round.json")))
R = json.load(open(os.path.join(H, "second_round_results.json")))
BG, TX, MU, GR = "#191919", "#efefef", "#9c9c9c", "#333333"
BLUE, ORANGE, AQUA = "#338ced", "#e76624", "#00a888"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TX, "axes.edgecolor": GR, "xtick.color": MU, "ytick.color": MU, "axes.labelcolor": MU, "axes.facecolor": BG})
fig = plt.figure(figsize=(12, 8.2), facecolor=BG)
fig.text(0.05, 0.952, "How often do quiet Sun-like stars really superflare?", fontsize=18.5, weight="bold")
fig.text(0.05, 0.917, "A new search of 681,000 Kepler and 144,000 TESS light curves", fontsize=11.5, color=MU)

ax = fig.add_axes([0.07, 0.60, 0.40, 0.25])
ax.set_title("The false flares stop dead, real ones fade", loc="left", fontsize=12.5, color=TX, pad=9)
for v, c, name in (("star", BLUE, "light spread like the star"), ("one pixel", ORANGE, "light in one pixel")):
    s = D["light_curve_shape"][v]
    ax.errorbar(range(4), s["mean"], 2 * np.array(s["error"]), color=c, lw=2, marker="o", ms=8, mec=BG, mew=1.5)
    ax.text(2.12 if v == "star" else 1.02, 0.30 if v == "star" else 0.07, f"{name} ({s['events']})", fontsize=10, ha="left" if v == "star" else "right")
ax.axhline(0, color=GR, lw=1, zorder=0)
ax.set_xticks(range(4), ["1st", "2nd", "3rd", "4th"])
ax.set_yticks([0, 0.5, 1])
ax.set_ylim(-0.08, 1.08)
ax.set_xlabel("half-hour reading of a published flare (brightest = 1)", fontsize=10)
fig.text(0.55, 0.855, "What the new search changes", fontsize=12.5, weight="bold")
fig.text(0.55, 0.835, "On the stars of the 2024 study it finds 2.5 flares per\n1,000 years where 9.3 were published.\n\nMost real flares come from fast-spinning stars and from\nstars that Gaia marks as having a companion.\n\nTESS reads every 2 minutes or 200 seconds, so a double\nhit cannot fake a flare there. It is consistent with Kepler.", fontsize=11, va="top", linespacing=1.45)

ax = fig.add_axes([0.355, 0.085, 0.445, 0.40])
fig.text(0.05, 0.515, "Flares of 10³⁴ to 10³⁵ erg per star per 1,000 years, with 95% ranges", fontsize=12.5)
T = " [1e34-1e35]"
rows = [("Published rate (2024)", None, MU), ("Kepler, stars of the 2024 study", "Kepler, published sample", MU), ("Kepler, no companion mark, not fast", "Kepler, no mark, no short period", BLUE), ("    of these, slow period measured", "Kepler, published period of 20 d or more", BLUE), ("    of these, no period known", "Kepler, no published period", BLUE), ("Kepler, companion mark, not fast", "Kepler, companion mark, no short period", ORANGE), ("Kepler, no mark, spins in under 20 days", "Kepler, no mark, fast", ORANGE), ("Kepler, no mark, any spin", "Kepler, no mark, any rotation", AQUA), ("TESS, no mark, any spin", "TESS, no mark, any rotation", AQUA)]
for i, (lab, key, c) in enumerate(rows):
    y = -i
    d = R[key + T] if key else dict(rate=9.31, low=8.71, high=9.91)
    lo, hi = d["low"], d["high"]
    if key == "Kepler, no mark, no short period":
        lo, hi = 0.4, 3.6  # joined with the separate recalculation, see notes.md
    ax.plot([lo, hi], [y, y], color=c, lw=3, solid_capstyle="round")
    ax.plot(d["rate"], y, "o", color=c, ms=10, mec=BG, mew=1.8)
    ax.text(-0.02, y, lab, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=10.5, color=TX)
    ax.text(1.02, y, (f"{d['rate']:.1f}" if d['rate'] > 1 else f"{d['rate']:.2f}") + (f"   {d['flares']} flares, {d['stars']} stars" if key else ""), transform=ax.get_yaxis_transform(), va="center", fontsize=10.5, color=MU)
ax.set_xscale("log")
ax.set_xlim(0.04, 90)
ax.set_ylim(-len(rows) + 0.4, 0.6)
ax.set_yticks([])
ax.set_xticks([0.1, 1, 10], ["0.1", "1", "10"])
ax.grid(axis="x", color=GR, lw=0.8)
ax.set_axisbelow(True)
for a in fig.axes:
    for s in ("top", "right"):
        a.spines[s].set_visible(False)
ax.spines["left"].set_visible(False)
b = io.BytesIO()
fig.savefig(b, dpi=100, facecolor=BG)
Image.open(b).convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 else "second_round.webp", quality=88, method=6)
