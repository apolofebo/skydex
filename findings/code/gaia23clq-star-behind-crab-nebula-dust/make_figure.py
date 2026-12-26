"""Draws the figure from the tables in this folder (numpy, matplotlib)."""
import csv, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
grid = lambda n: np.loadtxt(os.path.join(HERE, n), delimiter=",")
year = lambda mjd: 2000 + (mjd - 51544.0) / 365.25
INK, SOFT, BLUE, ORANGE, AQUA = "#1f1f1f", "#6b6b6b", "#257de0", "#f47230", "#00a07f"
plt.rcParams.update({"font.size": 14, "axes.edgecolor": SOFT, "axes.labelcolor": INK, "text.color": INK, "xtick.color": INK,
                     "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 14.5})
fig = plt.figure(figsize=(13, 14.2))
top = fig.add_gridspec(1, 3, left=.065, right=.985, top=.975, bottom=.69, wspace=.07)
mid = fig.add_gridspec(1, 1, left=.075, right=.985, top=.62, bottom=.36)
low = fig.add_gridspec(1, 2, left=.075, right=.985, top=.285, bottom=.05, wspace=.17)

# maps: 4.8 arcsec to each side, east to the left
g = np.linspace(-4.8, 4.8, 121)
gas24 = grid("map_oi_2024.csv")
V = np.array([-0.0675, -0.0225])
for k, (name, title, hi) in enumerate((("map_oi_1999.csv", "Hubble, oxygen gas, October 1999", 97.5), ("map_oi_2024.csv", "Hubble, oxygen gas, February 2024", 97.5),
                                       ("map_jwst_21um_2023.csv", "Webb, 21 µm, dust and gas, Feb 2023", 98.5))):
    a = fig.add_subplot(top[0, k]); m = grid(name)
    a.imshow(m, origin="lower", extent=[-4.84, 4.84, -4.84, 4.84], cmap="gray", vmin=np.percentile(m, 5), vmax=np.percentile(m, hi))
    a.plot(0, 0, "o", mfc="none", mec=ORANGE, mew=2.6, ms=24)
    a.text(-.75, -.95, "star", color=ORANGE, fontsize=15, weight="bold", ha="left", va="top")
    if k == 0:
        p = np.array([2.35, 1.05]); q = p + V * 24.3
        a.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color="#6aabf1", lw=3, mutation_scale=20))
        a.text(1.7, 2.6, "motion in\n24 years", color="#84b9f3", fontsize=14, weight="bold", ha="center")
    if k == 2:
        r = np.hypot(*np.meshgrid(g, g)); c = np.where(r < .5, np.nan, gas24)
        a.contour(g, g, gas24, levels=[np.percentile(gas24, 88)], colors="#84b9f3", linewidths=1.6)
        a.text(4.4, -4.4, "blue line: the oxygen gas of 2024", color="#84b9f3", fontsize=13, ha="left")
    a.set_xlim(4.8, -4.8); a.set_ylim(-4.8, 4.8); a.set_title(title); a.set_xticks([4, 2, 0, -2, -4])
    a.set_yticks([-4, -2, 0, 2, 4] if k == 0 else []); a.set_xlabel("arcseconds east of the star")
    if k == 0: a.set_ylabel("arcseconds north")
    for s in a.spines.values(): s.set_visible(False)

# light curve
z = rows("ztf.csv"); h = rows("hubble_f550m.csv"); ga = rows("gaia_alerts.csv")
sel = lambda ob, b: np.array([(float(r["mjd"]), float(r["mag"])) for r in z if r["object"] == ob and r["band"] == b])
R, G, N = sel("star", "r"), sel("star", "g"), sel("neighbour", "r")
r0, g0 = np.median(R[year(R[:, 0]) < 2022, 1]), np.median(G[year(G[:, 0]) < 2022, 1])
H = np.array([(float(r["mjd"]), float(r["star_mag"])) for r in h]); h0 = np.median(H[year(H[:, 0]) > 2014.5, 1])
A = np.array([(float(r["jd_tcb"]) - 2400000.5, float(r["g_mag"])) for r in ga]); a0 = np.median(A[year(A[:, 0]) < 2022, 1])
def curves(a, big=1.0):
    a.plot(year(G[:, 0]), G[:, 1] - g0, "^", color=AQUA, ms=5 * big, mew=0, alpha=.8, label="ZTF, green light")
    a.plot(year(R[:, 0]), R[:, 1] - r0, "o", color=ORANGE, ms=4.5 * big, mew=0, alpha=.8, label="ZTF, red light")
    a.plot(year(A[:, 0]), A[:, 1] - a0, "D", color=INK, ms=6 * big, mec="white", mew=.6, label="Gaia")
a = fig.add_subplot(mid[0, 0]); curves(a)
a.plot(year(H[:, 0]), H[:, 1] - h0, "s", color=BLUE, ms=9, mec="white", mew=.8, label="Hubble, yellow light")
a.set_ylim(2.75, -.25); a.set_xlim(2010.5, 2026.2); a.set_xticks(range(2011, 2027, 1)); a.grid(axis="y", color="#e4e4e4", lw=.8); a.set_axisbelow(True)
a.set_ylabel("fainter than usual (magnitudes)"); a.set_title("Brightness of the star", loc="left", weight="bold")
a.annotate("12 March 2012\n(Hubble alone)", (2012.22, .47), (2012.6, 1.05), ha="left", arrowprops=dict(arrowstyle="-", color=SOFT))
a.annotate("14 and 15 September 2023", (2023.66, 1.9), (2021.6, 1.9), ha="right", va="center", arrowprops=dict(arrowstyle="-", color=SOFT))
a.annotate("28 July\n2024", (2024.62, 1.38), (2025.0, 1.5), ha="left", va="center", arrowprops=dict(arrowstyle="-", color=SOFT))
a.legend(loc="lower left", frameon=False, ncol=1, handletextpad=.3, bbox_to_anchor=(.0, .0), fontsize=13.5)

# September 2023
a = fig.add_subplot(low[0, 0]); D = lambda t: t - 60187.0  # days since 31 August 2023
a.plot(D(N[:, 0]), N[:, 1] - np.median(N[:, 1]), "x", color=SOFT, ms=8, mew=1.8, label="neighbour star (ZTF, red)")
a.plot(D(G[:, 0]), G[:, 1] - g0, "^", color=AQUA, ms=10, label="ZTF, green light")
a.plot([D(60201.495)] * 2, [2.0, 2.53], color=AQUA, lw=2.5)
a.plot(D(R[:, 0]), R[:, 1] - r0, "o", color=ORANGE, ms=9, label="ZTF, red light")
a.plot(D(A[:, 0]), A[:, 1] - a0, "D", color=INK, ms=9, mec="white", label="Gaia")
a.set_xlim(-6, 31); a.set_ylim(2.75, -.25); a.set_xticks([1, 8, 15, 22, 29]); a.set_xlabel("day of September 2023"); a.set_ylabel("fainter than usual (magnitudes)")
a.grid(axis="y", color="#e4e4e4", lw=.8); a.set_axisbelow(True); a.legend(loc="lower left", frameon=False, handletextpad=.3, fontsize=13)
a.set_title("The drop of September 2023", loc="left", weight="bold")

# gas on the way to the star
a = fig.add_subplot(low[0, 1]); P = rows("gas_path.csv"); t = np.array([float(r["year"]) for r in P])
for key, col, ls, lab in (("oi_from_1999", BLUE, "-", "oxygen, image of 1999"), ("sii_from_1999", ORANGE, "-", "sulphur, image of 1999"), ("sii_from_1994", AQUA, "--", "sulphur, image of 1994")):
    a.plot(t, [float(r[key]) for r in P], ls, color=col, lw=2.2, label=lab)
a.axvspan(2030, 2038, color="#cce3fd", alpha=.55, lw=0); a.text(2034, .13, "forecast", ha="center", fontsize=14)
for y0, y1 in ((2012.0, 2012.4), (2023.1, 2024.7)): a.axvspan(y0, y1, color="#d9d9d9", lw=0)
a.text(2012.9, .13, "dimmed", fontsize=14, color=INK, ha="center"); a.text(2023.9, .13, "dimmed", fontsize=14, color=INK, ha="center")
a.set_xlim(2010, 2041); a.set_ylim(0, 3.3); a.set_ylabel("gas crossing the star (relative)"); a.set_xticks(range(2010, 2041, 5)); a.legend(loc="upper left", frameon=False, fontsize=13)
a.grid(axis="y", color="#e4e4e4", lw=.8); a.set_axisbelow(True); a.set_title("Which gas passes the star, and when", loc="left", weight="bold")
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "figure.png")
fig.savefig(out, dpi=110)
