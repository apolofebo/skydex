#!/usr/bin/env python3
"""Redraw the light-curve figures and per-star variability statistics for this finding.

Usage:  python -I -X utf8 analyze.py OUTDIR

Reads catalog.csv and lightcurves.csv from the directory this script lives in (derived tables
shipped with the finding), and writes to OUTDIR:
  figures/<id>.png      one light-curve figure per star
  overview.png          multi-panel overview of all stars
  lc_stats.csv          per star and epoch-set/band: N, mean, rms, chi2 and dof against a constant

The photometry itself (PSF photometry of DECam / VST frames, selection, injection tests) was run
on local copies of the archive images and is described in README.md; it is not repeated here.
Needs numpy and matplotlib only.
"""
import csv
import math
import os
import sys
from collections import OrderedDict

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))


def read_csv(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def safe(star_id):
    return star_id.replace(":", "_")


def main(outdir):
    cat = read_csv("catalog.csv")
    lcs = read_csv("lightcurves.csv")
    os.makedirs(os.path.join(outdir, "figures"), exist_ok=True)

    by_star = OrderedDict((r["id"], OrderedDict()) for r in cat)
    for r in lcs:
        by_star[r["id"]].setdefault((r["band"], r["epoch_set"]), []).append(
            (float(r["mjd"]), float(r["mag"]), float(r["err"])))
    bands = {k[0] for s in by_star.values() for k in s}
    layout = "bands" if "i" in bands else "nights"
    print(f"{len(cat)} stars, {len(lcs)} photometric points, layout={layout}")

    # ---- statistics against a constant model (uses the quoted per-point errors) ----
    rows = []
    for sid, groups in by_star.items():
        for (band, es), pts in groups.items():
            a = np.array(pts)
            w = 1.0 / a[:, 2] ** 2
            mean = np.sum(w * a[:, 1]) / np.sum(w)
            chi2 = float(np.sum(w * (a[:, 1] - mean) ** 2))
            rows.append(dict(id=sid, band=band, epoch_set=es, n=len(a), mean_mag=round(float(mean), 4),
                             rms_mag=round(float(np.std(a[:, 1], ddof=1)), 4), chi2=round(chi2, 1), dof=len(a) - 1))
    with open(os.path.join(outdir, "lc_stats.csv"), "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader(); wr.writerows(rows)

    # ---- one figure per star ----
    meta = {r["id"]: r for r in cat}
    for sid, groups in by_star.items():
        m = meta[sid]
        if layout == "nights":
            sets = sorted({k[1] for k in groups}, key=lambda s: (s.startswith("2021"), s))
            fig, axs = plt.subplots(1, len(sets), figsize=(2.6 * len(sets), 3.0), sharey=True)
            axs = np.atleast_1d(axs)
            for ax, es in zip(axs, sets):
                a = np.array(groups[("r", es)])
                ax.errorbar((a[:, 0] - a[:, 0].min()) * 24, a[:, 1], a[:, 2], fmt="o", ms=3, lw=0.8,
                            color="firebrick" if es.startswith("2021") else "navy")
                ax.set_title(es, fontsize=8); ax.set_xlabel("hours since first exposure", fontsize=7)
                ax.tick_params(labelsize=7)
            axs[0].set_ylabel("r (mag)", fontsize=8); axs[0].invert_yaxis()
            fig.suptitle(f"{sid}  r={m['mag_r']}  {m['class']}", fontsize=9)
        else:
            fig, axs = plt.subplots(1, 2, figsize=(7.5, 3.0), sharex=True)
            for ax, band, col in zip(axs, ("r", "i"), ("firebrick", "navy")):
                a = np.array(groups[(band, "nightly mean")])
                ax.errorbar(a[:, 0] - 59000, a[:, 1], a[:, 2], fmt="o", ms=3, lw=0.8, color=col)
                ax.set_xlabel("MJD - 59000", fontsize=8); ax.set_ylabel(f"{band} (mag)", fontsize=8)
                ax.invert_yaxis(); ax.tick_params(labelsize=7)
            fig.suptitle(f"{sid}  r={m['mag_r']}  {m['class']}  P={m['period_d'] or 'n/a'}", fontsize=9)
        fig.tight_layout()
        fig.savefig(os.path.join(outdir, "figures", safe(sid) + ".png"), dpi=90)
        plt.close(fig)

    # ---- overview ----
    n = len(cat); ncol = 4 if layout == "nights" else 2; nrow = math.ceil(n / ncol)
    fig, axs = plt.subplots(nrow, ncol, figsize=(3.6 * ncol, 2.7 * nrow))
    axs = np.atleast_1d(axs).ravel()
    colors = {"2022-11-02": "navy", "2022-11-04": "royalblue", "2022-11-05": "deepskyblue", "2021-07-03": "firebrick"}
    for ax, (sid, groups) in zip(axs, by_star.items()):
        if layout == "nights":
            for (band, es), pts in groups.items():
                a = np.array(pts)
                ax.plot((a[:, 0] - a[:, 0].min()) * 24, a[:, 1], "o", ms=2, color=colors.get(es, "k"), label=es)
            ax.set_xlabel("h since first exposure", fontsize=6)
        else:
            for (band, es), pts in groups.items():
                a = np.array(pts)
                ax.plot(a[:, 0] - 59000, a[:, 1], "o", ms=2, color="firebrick" if band == "r" else "navy", label=band)
            ax.set_xlabel("MJD - 59000", fontsize=6)
        ax.invert_yaxis(); ax.tick_params(labelsize=7)
        ax.set_ylabel("magnitude (r red, i blue)" if layout != "nights" else "r (mag)", fontsize=7)
        ax.xaxis.label.set_size(8)
        ax.set_title(f"{sid} ({meta[sid]['class'][:18]})", fontsize=8)
    for ax in axs[n:]:
        ax.axis("off")
    axs[0].legend(fontsize=7, loc="best")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "overview.png"), dpi=100)
    plt.close(fig)
    print("wrote figures/, overview.png, lc_stats.csv in", outdir)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
