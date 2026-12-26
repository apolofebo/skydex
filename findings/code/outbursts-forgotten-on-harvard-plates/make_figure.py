"""Draws the figure from the tables and stamps.json in this folder. Usage: python3 make_figure.py out.png"""
import csv, json, os, sys
from datetime import datetime
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

D = os.path.dirname(os.path.abspath(__file__))
tab = lambda n: list(csv.DictReader(open(os.path.join(D, n))))
ST = json.load(open(os.path.join(D, "stamps.json")))
BLUE, ORANGE, AQUA, INK, GREY, GRID = "#257de0", "#f47230", "#00b894", "#191919", "#767676", "#e4e4e4"
plt.rcParams.update({"font.size": 12.5, "axes.edgecolor": GREY, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False, "font.family": "DejaVu Sans"})


def year(s):
    t = datetime.fromisoformat(s)
    return t.year + (t - datetime(t.year, 1, 1)).total_seconds() / 86400 / 365.25


fig = plt.figure(figsize=(13, 12.6), dpi=110)
X0, X1, W = (.062, .557), None, .425


def block(ix, top, title, keys, ncol):
    x = X0[ix]
    fig.text(x - .03, top - .006, title, fontsize=14.5, fontweight="bold", color=INK, va="bottom")
    w = W / ncol
    for i, k in enumerate(keys):
        s = ST[k]
        a = fig.add_axes([x - .03 + i * (w + .0045), top - .012 - w * 13 / 12.6 - .022, w - .002, w * 13 / 12.6])
        im = np.array(s["pixels"], float)
        a.imshow(im, origin="lower", cmap="gray_r", vmin=0, vmax=99, interpolation="nearest")
        n = im.shape[0]; c = (n - 1) / 2
        for d in (-1, 1):
            a.plot([c + d * n * .12, c + d * n * .24], [c, c], color="#dc3c3d", lw=1.6)
        a.set_xticks([]); a.set_yticks([])
        for sp in a.spines.values():
            sp.set_visible(True); sp.set_color("#bbbbbb")
        a.set_title(s["label"], fontsize=10.2 if ncol > 4 else 11, color=INK, pad=3)
    return x, top - .012 - w * 13 / 12.6 - .022


def chart(x, y1, y0):
    a = fig.add_axes([x, y0, W - .01, y1 - y0])
    a.grid(color=GRID, lw=.8); a.set_axisbelow(True)
    return a


# 1. the nova
x, y = block(0, .962, "1  A nova of September 1901 (ZTF24aaadpke)", ["nova_b28464", "nova_i27498", "nova_ac01762", "nova_i27672", "nova_b28804", "nova_b30196"], 6)
a = chart(x, y - .022, .568)
t0 = datetime(1901, 9, 1)
for tel, c, m in (("8-inch Draper (Cambridge)", BLUE, "o"), ("1.5-inch Cooke (Cambridge)", ORANGE, "s"), ("8-inch Bache (Arequipa)", AQUA, "D")):
    r = [q for q in tab("nova_1901_plates.csv") if q["telescope"] == tel and q["seen"] == "yes"]
    a.errorbar([(datetime.fromisoformat(q["date_ut"]) - t0).total_seconds() / 86400 + 1 for q in r], [float(q["mag_b"]) for q in r],
               [float(q["error"]) for q in r], fmt=m, color=c, ms=9, mec="white", mew=1, label=tel, zorder=3)
r = [q for q in tab("nova_1901_plates.csv") if q["seen"] == "no" and q["date_ut"] < "1902"]
a.plot([(datetime.fromisoformat(q["date_ut"]) - t0).total_seconds() / 86400 + 1 for q in r], [float(q["limit_b"]) for q in r], "v", mfc="none", mec=GREY, ms=9, mew=1.6, label="not seen: fainter than this")
a.axhline(17.2, color=GREY, lw=1.4, ls=(0, (5, 3))); a.text(78, 17.0, "today", color=GREY, ha="right", fontsize=11.5)
a.set_ylim(18, 8); a.set_xlim(-72, 80); a.set_ylabel("blue magnitude")
a.set_xticks([-61, -30, 1, 31, 62], ["1 Jul", "1 Aug", "1 Sep 1901", "1 Oct", "1 Nov"])
a.legend(fontsize=10.8, loc="upper left", frameon=False, handletextpad=.3, borderaxespad=0)

# 2. UY Vol
x, y = block(1, .962, "2  UY Vol, a neutron star's early outbursts", ["uy_quiet", "uy_b1937", "uy_mf1938", "uy_gap", "uy_mf1941", "uy_mf1944"], 6)
a = chart(x, y - .022, .568)
P = [dict(q, y=year(q["date_ut"])) for q in tab("uy_vol_plates.csv")]
a.axhline(0, color=GREY, lw=1.2)
BINS = [(1933.5, 1937.88), (1937.93, 1938.4), (1938.7, 1939.2), (1939.2, 1940.5), (1940.8, 1941.1), (1941.1, 1941.5), (1941.9, 1942.5), (1942.95, 1943.3), (1944, 1944.1), (1944.15, 1944.4), (1944.8, 1946), (1946, 1950), (1951.5, 1953)]
for tel, c, m, off in (("10-inch Metcalf", ORANGE, "s", .06), ("8-inch Bache", BLUE, "o", -.06)):
    q = [p for p in P if p["telescope"].startswith(tel) and float(p["error"]) < .45]
    a.plot([p["y"] for p in q], [float(p["flux_b17"]) for p in q], ".", color=c, alpha=.28, ms=5, mew=0)
    first = True
    for lo, hi in BINS:
        for k in ([(lo, hi)] if hi - lo < 2 else [(z, z + 1) for z in np.arange(lo, hi, 1.)]):
            g = [p for p in P if p["telescope"].startswith(tel) and k[0] <= p["y"] < min(k[1], hi) and float(p["error"]) < 1]
            if not g:
                continue
            w = np.array([1 / max(float(p["error"]), .1) ** 2 for p in g]); f = np.array([float(p["flux_b17"]) for p in g]); s = w.sum() ** -.5
            if s > .3:
                continue
            a.errorbar((w * [p["y"] for p in g]).sum() / w.sum() + off, (w * f).sum() / w.sum(), s, fmt=m, color=c, ms=8.5, mec="white", mew=1, label=tel + " telescope" if first else None, zorder=3); first = False
a.set_ylim(-.65, 1.75); a.set_xlim(1933.4, 1953.4); a.set_ylabel("light (1 = a star of blue mag. 17.0)")
for yy, xx, s, h in ((1.52, 1937.9, "1937/38", "center"), (1.52, 1941.0, "1941", "center"), (1.52, 1942.9, "1942", "center"), (.98, 1944.6, "1944", "center"), (1.02, 1953.3, "1952: probable", "right")):
    a.text(xx, yy, s, ha=h, fontsize=11.5, color=INK)
a.legend(fontsize=11, loc="lower right", frameon=False, handletextpad=.2, ncol=2, columnspacing=1, borderaxespad=0)
a.set_xticks([1935, 1940, 1945, 1950])

# 3. PDS 35, over the full width
x, y = block(0, .478, "3  PDS 35, a young star flares up", ["pds_dsb00596", "pds_dsb00678", "pds_dsb00991"], 4)
w = W / 4
fig.text(x - .03 + 3 * (w + .0045) + .012, y + w * 13 / 12.6 * .5, "Blue magnitude\nbefore 1955: 14.7\n1971 to May 1979: 13.7\n8 February 1981: 12.1\nfrom 1983: 10.1\nTycho, around 1991: 10.4", fontsize=12.5, va="center", color=INK)
a = fig.add_axes([x, .045, X0[1] + W - .01 - x, y - .022 - .045]); a.grid(color=GRID, lw=.8); a.set_axisbelow(True)
Q = [dict(q, y=year(q["date_ut"])) for q in tab("pds35_plates.csv") if q["colour"] == "blue"]
a.plot([q["y"] for q in Q], [float(q["mag"]) for q in Q], "o", color=BLUE, ms=6, mec="white", mew=.4, label="Harvard blue plates")
a.plot([1991.5], [10.40], "D", color=ORANGE, ms=11, mec="white", mew=1, label="Tycho")
a.set_ylim(16.4, 9.4); a.set_xlim(1889, 1994); a.set_ylabel("blue magnitude"); a.legend(fontsize=12, loc="upper left", frameon=False, handletextpad=.2, borderaxespad=0)
a.annotate("28 May 1979: 13.8", (1979.2, 13.8), (1963, 13.1), fontsize=12, ha="center", arrowprops=dict(arrowstyle="-", color=GREY, lw=1)); a.annotate("8 Feb 1981: 12.1", (1980.8, 12.1), (1966, 11.6), fontsize=12, ha="center", arrowprops=dict(arrowstyle="-", color=GREY, lw=1))
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "figure.png")
