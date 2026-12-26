"""Draws findings/assets/<id>/figure.webp from ztf.csv and panstarrs.csv (numpy, matplotlib, Pillow)."""
import csv
from pathlib import Path
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
H = Path(__file__).resolve().parent; OUT = H.parent.parent / "assets" / H.name; P, T0 = 78.72596 / 1440, 58500.0
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 17, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666"})
INK, SOFT = "#191919", "#666666"


def load(n):
    D = {}
    for r in csv.DictReader(open(H / n)): D.setdefault(r["band"], []).append([float(r[k]) for k in ("mjd_tdb_sun", "change_mag", "error_mag")])
    return {b: np.array(v).T for b, v in D.items()}


def fit(t, y, e, ph=None):
    x = 2 * np.pi * ((t - T0) / P - (ph or 0)); A = np.column_stack([np.ones_like(x), np.cos(x), np.sin(x)]); return np.linalg.lstsq(A / e[:, None], y / e, rcond=None)[0]


Z, S = load("ztf.csv"), load("panstarrs.csv"); c = fit(*np.hstack([Z["g"], Z["r"]])); ph0 = np.arctan2(c[2], c[1]) / 2 / np.pi + .5      # phase 0 = brightest in ZTF
fig, ax = plt.subplots(3, 2, figsize=(8.4, 9.6), sharex=True, sharey=True)
for j, (name, D, col, mk) in enumerate((("ZTF, 2018 to 2024", Z, "#257de0", "o"), ("Pan-STARRS, 2010 to 2014", S, "#f47230", "D"))):
    for i, (b, lab) in enumerate((("g", "green (g)"), ("r", "red (r)"), ("i", "near infrared (i)"))):
        a = ax[i, j]; t, y, e = D[b]; q = ((t - T0) / P - ph0) % 1; k = fit(t, y, e, ph0); y = y - k[0]
        if j == 0:
            n = 12 if b != "i" else 6; I = (q * n).astype(int); w = 1 / e ** 2
            x = (np.arange(n) + .5) / n; m = np.array([np.sum((y * w)[I == u]) / np.sum(w[I == u]) for u in range(n)]); s = np.array([max(np.sum(w[I == u]) ** -.5, np.std(y[I == u]) / np.sqrt(max((I == u).sum(), 1))) for u in range(n)])
        else: x, m, s = q, y, e
        g = np.linspace(0, 2, 200); a.axhline(0, color="#cccccc", lw=1, zorder=0)
        a.plot(g, k[1] * np.cos(2 * np.pi * g) + k[2] * np.sin(2 * np.pi * g), color=INK, lw=2, alpha=.55, zorder=1)
        for sh in (0, 1): a.errorbar(x + sh, m, s, fmt=mk, color=col, ms=9 if j == 0 else 8, mec="white", mew=1.2, elinewidth=1.8, zorder=3)
        a.text(.03, .96, lab, transform=a.transAxes, va="top", color=INK, fontsize=17); a.set_xlim(0, 2); a.set_ylim(.36, -.40); a.set_yticks([.2, 0, -.2]); a.set_yticklabels(["0.2", "0", "−0.2"]); a.set_xticks([0, .5, 1, 1.5, 2]); a.set_xticklabels(["0", "", "79", "", "157"]); a.tick_params(length=4)
    ax[0, j].set_title(name, fontsize=18, color=INK, pad=12)
fig.supxlabel("Minutes (the rhythm is shown twice)", fontsize=17, color=INK, y=.012); fig.supylabel("Change in brightness (magnitudes, up = brighter)", fontsize=17, color=INK, x=.012)
fig.tight_layout(rect=(.02, .015, 1, 1), h_pad=1.2, w_pad=1.4); OUT.mkdir(parents=True, exist_ok=True); fig.savefig(OUT / "figure.png", dpi=150, facecolor="white"); im = Image.open(OUT / "figure.png").convert("RGB"); im.save(OUT / "figure.webp", quality=86, method=6); print(im.size, (OUT / "figure.webp").stat().st_size)
