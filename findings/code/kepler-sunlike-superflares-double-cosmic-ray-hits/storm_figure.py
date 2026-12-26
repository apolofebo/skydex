"""Draws the storm figure from days.csv (same folder)."""
import os, sys
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "storm.webp")
BG, TX, T2, BL, OR, GR = "#191919", "#efefef", "#9c9c9c", "#338ced", "#e76624", "#383838"
plt.rcParams.update({"font.family": "DejaVu Sans", "figure.facecolor": BG, "axes.facecolor": BG, "text.color": TX, "axes.labelcolor": T2, "xtick.color": T2, "ytick.color": T2, "axes.edgecolor": GR})
d = pd.read_csv(os.path.join(HERE, "days.csv")).set_index("day_bkjd")
yr = 2009 + (d.index + 0.5) / 365.25
x = d.hits_times_normal
fig = plt.figure(figsize=(12, 8.2), dpi=100)
fig.text(.05, .955, "When our own Sun erupts, thousands of Sun-like stars seem to flare", fontsize=17, weight="bold")
fig.text(.05, .923, "Each dot is one day of Kepler data, 2009 to 2013. Same days, two separate measurements.", fontsize=11, color=T2)
a = fig.add_axes([.07, .655, .90, .215])
b = fig.add_axes([.07, .40, .90, .215], sharex=a)
ok = d.readings >= 20
a.plot(yr[ok], x[ok], ".", color=BL, ms=3.5)
b.plot(yr[ok], d.candidates[ok].clip(lower=.8), ".", color=OR, ms=3.5)
for z, t in ((a, "Particle hits on the detector, times normal"), (b, "Candidate flares per day on the 56,450 stars (two bright readings in a row)")):
    z.set_yscale("log"); z.spines[["top", "right"]].set_visible(False); z.grid(axis="y", color="#262626")
    z.set_title(t, loc="left", fontsize=11.5, color=TX, pad=5); z.tick_params(length=0)
a.set_ylim(.55, 28); a.set_yticks([1, 3, 10]); a.set_yticklabels(["1", "3", "10"]); a.tick_params(labelbottom=False)
b.set_ylim(2, 9000); b.set_yticks([10, 100, 1000]); b.set_yticklabels(["10", "100", "1,000"]); b.set_xlim(2009.3, 2013.42); b.set_xticks(range(2010, 2014))
L = {888: ("Jun 2011", "right"), 944: ("Aug 2011", "right"), 978: ("Sep 2011", "left"), 1122: ("Jan 2012", "right"), 1167: ("Mar 2012", "right"), 1231: ("17 May 2012", "right"), 1284: ("Jul 2012", "left"), 1561: ("Apr 2013", "right")}
for k, (s, ha) in L.items():
    for z, c in ((a, "hits_times_normal"), (b, "candidates")):
        z.plot(yr[d.index == k], d[c][k], "o", ms=7, color=BL if z is a else OR, mec=BG, mew=1.2)
        dy = -13 if (k == 888 and z is a) else 6 if (k == 944 and z is a) else -11 if (k == 1122 and z is b) else 3
        z.annotate(s, (2009 + (k + .5) / 365.25, d[c][k]), xytext=(-7 if ha == "right" else 7, dy), textcoords="offset points", ha=ha, fontsize=9.5, color=TX)
c = fig.add_axes([.07, .075, .42, .235])
drop = d.dropped_by_the_paper > 0
absent = d.index.isin([1231, 1232, 250])  # no flares shown in the paper's figure on these days
kept = d[(d.readings >= 30) & x.notna() & ~drop & ~absent]
edge = [.75, .85, .92, .97, 1.03, 1.1, 1.25, 1.5, 2.5]
for lo, hi in zip(edge, edge[1:]):
    g = kept[(kept.hits_times_normal >= lo) & (kept.hits_times_normal < hi)]
    days = g.readings.sum() / 48.94
    y, e = g.published.sum() / days, np.sqrt(g.published.sum()) / days
    c.errorbar(g.hits_times_normal.mean(), y, e, fmt="o", color=OR, ms=6, elinewidth=1.5)
c.plot(x[drop], d.dropped_by_the_paper[drop], "o", mfc=BG, mec=OR, mew=1.6, ms=6)
n = kept[kept.hits_times_normal < 1.1]
base = n.published.sum() / (n.readings.sum() / 48.94)
h = np.geomspace(.7, 20, 100)
c.plot(h, base * (.16 + .84 * h**2), color=TX, lw=1.6, zorder=0)
c.set_xscale("log"); c.set_yscale("log"); c.set_xlim(.65, 22); c.set_ylim(1, 900)
c.set_xticks([1, 3, 10]); c.set_xticklabels(["1", "3", "10"]); c.set_xticks([], minor=True); c.set_yticks([1, 10, 100]); c.set_yticklabels(["1", "10", "100"]); c.set_yticks([], minor=True)
c.spines[["top", "right"]].set_visible(False); c.grid(color="#262626"); c.tick_params(length=0, which="both")
c.set_xlabel("particle hits, times normal")
c.set_title("The paper's own flares per day grow the same way", loc="left", fontsize=11.5, color=TX, pad=5)
c.text(.72, 330, "filled: days kept in the list\nopen: the 11 days it dropped\nline: 16% steady, 84% × hits²", fontsize=9.5, color=TX, va="center", linespacing=1.4)
k2 = kept[(kept.hits_times_normal >= 1.25) & (kept.hits_times_normal < 2.5)]
fig.text(.55, .318, "Why the square matters", fontsize=11.5, weight="bold")
fig.text(.55, .062, "One hit cannot fake a flare: the software removes it, and the\nsearch asks for two bright half hours in a row. Two hits in a\nrow in one pixel can. Three times more hits make nine times\nmore such pairs. Flares on other stars would not care about\nour Sun at all.\n\nThe paper dropped its 11 busiest days as instrument trouble.\nThe effect is also there on days it kept: %d days with 1.25 to\n2.5 times the normal hits have %d listed flares instead of %d." % (len(k2), k2.published.sum(), round(base * k2.readings.sum() / 48.94)), fontsize=10.8, color=TX, va="bottom", linespacing=1.36)
png = OUT.replace(".webp", ".png")
fig.savefig(png)
Image.open(png).convert("RGB").save(OUT, quality=80, method=6)
print(os.path.getsize(OUT), len(k2), k2.published.sum(), base * k2.readings.sum() / 48.94)
