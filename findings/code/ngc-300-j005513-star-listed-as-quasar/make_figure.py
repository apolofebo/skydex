"""Draws the figure of the entry from the tables in this folder:   python3 make_figure.py OUTPUT.webp   (numpy, matplotlib, Pillow)"""
import csv, os, sys, io, math
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); T = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding="utf-8"))); plt.rcParams.update({"font.size": 17, "axes.linewidth": 1.1, "font.family": "DejaVu Sans"})
fig = plt.figure(figsize=(10.4, 14.6)); gs = fig.add_gridspec(3, 1, height_ratios=[1.25, .82, .95], hspace=.2, left=.1, right=.98, top=.965, bottom=.052)
a = fig.add_subplot(gs[0]); g = [r for r in T("gaia_g.csv") if r["used"] == "yes"]; pick = lambda s: ([float(r["year"]) for r in g if r["gaia_dr4_source_id"] == s], [float(r["G_mag"]) for r in g if r["gaia_dr4_source_id"] == s])
x, y = pick("5001347171172808448"); a.plot(x, [v + 1.55 for v in y], ".", color="0.68", ms=6); a.text(2020.25, 20.68, "a steady neighbour\n(Gaia, shifted)", color="0.45", va="center", fontsize=15)
a.plot(*pick("5001348098883373568"), "o", color="k", ms=5.5, label="Gaia")
c = T("vst_atlas_catalogue.csv")[0]; r12 = float(c["r_2012-12-15"]); a.plot([2012.95], [r12], "s", color="#c8501e", ms=13, label="VST, red light"); a.errorbar([2023.75], [r12 + .86], xerr=[[.22], [.23]], yerr=.06, fmt="s", color="#c8501e", ms=13, capsize=0)
s = T("hubble_stars.csv")[0]; a.plot([2014.5, 2025.58], [float(s["f606w_2014_r05"]), float(s["f606w_2025_r05"])], "D", color="#1f6fb4", ms=12, label="Hubble, F606W")
a.axvline(2024.49, color="0.5", ls="--", lw=1.4); a.text(2024.38, 17.93, "reported as\nAT 2024oth", ha="right", va="top", color="0.35", fontsize=15); a.set_xlim(2012.2, 2026.4); a.set_ylim(20.95, 17.8); a.set_ylabel("magnitude"); a.grid(alpha=.25); a.legend(loc="upper center", bbox_to_anchor=(.42, 1.0), fontsize=15, framealpha=.95, handletextpad=.3); a.set_title("Brightness of the star, 2012 to 2025", fontsize=18)
I = {}
for r in csv.reader(open(os.path.join(H, "image_cutouts.csv"))):
    if r[0].startswith("VST"): I.setdefault(r[0], []).append([float(v) for v in r[2:]])
sub = gs[1].subgridspec(1, 4, wspace=.04); lab = {"VST r_2012": "Dec 2012", "VST r_2023": "2023", "VST g_2014": "Dec 2014", "VST g_2023": "2023"}
nb = lambda q: q[33:51, 57:75].max()                                  # the group of stars 2.5 arcsec to the west sets the scale in each pair
for k, (n, t) in enumerate(lab.items()):
    q = np.array(I[n]); b = fig.add_subplot(sub[k]); b.imshow(q / nb(q), origin="lower", cmap="gray_r", vmin=0, vmax=1.9 if "r_" in n else 1.15); b.set_xticks([]); b.set_yticks([]); b.add_patch(plt.Circle((40, 40), 9.5, fill=False, ec="#c8501e", lw=2.4)); b.set_title(t, fontsize=17, pad=5)
    b.text(3, 3, "red light" if "r_" in n else "green light", fontsize=15, bbox=dict(fc="w", ec="none", alpha=.85, pad=2))
d = [(float(r["wavelength_air_A"]), float(r["star_1e-20_erg_s_cm2_A"])) for r in T("muse_spectrum_2023.csv")]; w = np.array([p[0] for p in d]); f = np.array([p[1] for p in d]); sub = gs[2].subgridspec(1, 2, width_ratios=[1.55, 1], wspace=.17); b = fig.add_subplot(sub[0]); i = (w > 4830) & (w < 5350); from numpy import median
m = np.array([median(f[max(0, j - 70):j + 71]) for j in range(len(f))]); b.plot(w[i] / 10, (f / m)[i], "k", lw=1.4); b.set_ylim(.75, 2.45); b.set_xlim(483, 535); b.set_xlabel("wavelength (nm)"); b.set_ylabel("light (starlight = 1)"); z = 1 + 103 / 299792.458
for l in (492.392, 501.844, 516.903, 519.758, 527.6, 531.66): b.plot([l * z] * 2, [1.48, 1.56], color="#c8501e", lw=2)
b.text(510.5, 1.62, "ionised iron", color="#c8501e", ha="center", fontsize=16); b.text(486.9, 2.3, "H$\\beta$", fontsize=17); b.text(502.0, 2.05, "gas nearby", ha="left", fontsize=14, color="0.4"); b.set_title("Spectrum, MUSE, July 2023", fontsize=17)
e = fig.add_subplot(sub[1]); i = (w > 6490) & (w < 6640); e.semilogy(w[i] / 10, (f / np.median(f[(w > 6620) & (w < 6700)]))[i], "k", lw=1.6); e.set_xlim(649, 664); e.set_ylim(.85, 45); e.set_yticks([1, 3, 10, 30]); e.set_yticklabels(["1", "3", "10", "30"]); e.minorticks_off(); e.set_xlabel("wavelength (nm)"); e.set_title("H$\\alpha$, 28 times the starlight", fontsize=17); e.text(659.0, 2.7, "nitrogen", fontsize=14, color="0.4")
B = io.BytesIO(); fig.savefig(B, dpi=112, format="png"); Image.open(B).convert("RGB").save(sys.argv[1], quality=82, method=6); print(os.path.getsize(sys.argv[1]) // 1000, "kB")
