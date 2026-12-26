"""Draws the figure from the tables in this folder: python3 make_figure.py out.webp (numpy, matplotlib, Pillow)."""
import csv, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
table = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
ORANGE, BLUE, GREY, INK = "#d9601a", "#2a6fb5", "#8a8a8a", "#1c1c1c"
plt.rcParams.update({"font.size": 15, "text.color": INK, "axes.labelcolor": INK, "axes.edgecolor": "#bbbbbb", "xtick.color": INK, "ytick.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 17, "axes.titlelocation": "left", "axes.titleweight": "bold"})
fig, ax = plt.subplots(3, 1, figsize=(9, 13), height_ratios=[1, 1.15, 1.15])

desi = {r["cid"]: r["class"] for r in table("desi_spectra.csv") if r["spectral_class"] == "qso"}
sdss = {r["cid"]: r["class"] for r in table("matches_all_classes.csv")}
cls = {r["class"]: (int(r["candidates"]), len({c for d in (sdss, desi) for c, k in d.items() if k == r["class"]})) for r in table("classes.csv")}
rows = [("pSNII", "Type II, by light\ncurve alone", ORANGE), ("zSNII", "Type II, by light curve\nand galaxy redshift", BLUE), ("SNII", "Type II, proven\nby a spectrum", BLUE), ("pSNIa", "Type Ia, by light\ncurve alone", BLUE)]
a = ax[0]
for y, (c, label, colour) in zip(range(3, -1, -1), rows):
    n, q = cls[c]
    a.barh(y, 100 * q / n, height=.55, color=colour)
    a.text(100 * q / n + .7, y, f"{q} of {n:,}", va="center")
a.set_yticks(range(3, -1, -1), [r[1] for r in rows])
a.set_xlim(0, 50); a.tick_params(axis="y", length=0)
a.set_xlabel("Quasar spectrum within 1 arcsecond (per cent)")
a.set_title("Candidates with a quasar at their place")

cand, comp = table("candidates_1628.csv"), table("comparison_421.csv")
off = lambda R: np.sort([max(float(r["host_offset_arcsec"]), .02) for r in R if r["host_offset_arcsec"]])
sets = [(off(r for r in cand if r["cid"] in sdss or r["cid"] in desi), ORANGE, "On quasars"),
        (off(r for r in comp if r["class"] == "zSNII" and r["quasar_within_1_arcsec"] == "no" and r["cid"] not in desi), GREY, "Type II, redshift known"),
        (off(r for r in comp if r["class"] == "SNII"), BLUE, "Type II, proven")]
a = ax[1]
for x, colour, label in sets:
    a.step(np.r_[.02, x, 40], np.r_[0, 100 * np.arange(1, len(x) + 1) / len(x), 100], where="post", color=colour, lw=3, label=label)
a.legend(loc="lower right", bbox_to_anchor=(1.02, .995), ncol=3, frameon=False, fontsize=13, handlelength=1, columnspacing=1.1, handletextpad=.4)
a.set_xscale("log"); a.set_xlim(.02, 40); a.set_ylim(0, 103)
a.set_xticks([.03, .1, .3, 1, 3, 10, 30], ["0.03", "0.1", "0.3", "1", "3", "10", "30"]); a.minorticks_off()
a.set_xlabel("Distance from the centre of the host (arcseconds)"); a.set_ylabel("Share closer than this (%)")
a.set_title("In the centre of the listed host", pad=34)

z = [float(r["redshift"]) for r in table("quasars_653.csv")]
a = ax[2]
a.hist(z, bins=np.arange(0, 3.65, .1), color=ORANGE, edgecolor="white", lw=1.2)
a.set_xlim(0, 3.6); a.set_xlabel("Redshift of the quasar"); a.set_ylabel("Number")
a.set_title("Most are too far for a normal Type II")
fig.tight_layout(h_pad=2.2)
out = sys.argv[1] if len(sys.argv) > 1 else "figure.webp"
fig.savefig(out, dpi=110, pil_kwargs={"quality": 88})
