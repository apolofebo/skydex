#!/usr/bin/env python3
"""Offline reproduction script for CWISE J155603.27+770647.4 / Euclid DR1 J155603.667+770648.67.

Reads bundled astrometry_epochs.csv and euclid_visit_7268_frames.csv and reproduces:
  1. Duration-weighted ESA Euclid DR1 VIS observation midpoint (2025-04-12 15:46:53 UTC, MJD 60777.6576).
  2. 4-epoch weighted linear proper-motion fit (AllWISE, Pan-STARRS1, CatWISE2020, Euclid DR1) vs stationary null.
  3. Leave-one-WISE-out robustness checks (omitting CatWISE2020 or AllWISE).
  4. Euclid DR1 J - H color from 2-FWHM aperture fluxes.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def weighted_linear_fit(times: list[float], vals: list[float], sigmas: list[float], t_ref: float = 2015.405):
    w = [1.0 / (s * s) for s in sigmas]
    x = [t - t_ref for t in times]
    s0 = sum(w)
    sx = sum(wi * xi for wi, xi in zip(w, x))
    sxx = sum(wi * xi * xi for wi, xi in zip(w, x))
    sy = sum(wi * yi for wi, yi in zip(w, vals))
    sxy = sum(wi * xi * yi for wi, xi, yi in zip(w, x, vals))
    det = s0 * sxx - sx * sx
    intercept = (sxx * sy - sx * sxy) / det
    slope = (s0 * sxy - sx * sy) / det
    se_slope = math.sqrt(s0 / det)
    chi2_lin = sum(wi * (yi - (intercept + slope * xi)) ** 2 for wi, xi, yi in zip(w, x, vals))
    mean_y = sy / s0
    chi2_stat = sum(wi * (yi - mean_y) ** 2 for wi, yi in zip(w, vals))
    return intercept, slope, se_slope, chi2_lin, chi2_stat


def main() -> None:
    # 1. Verify Euclid VIS duration-weighted midpoint from Visit 7268 frames
    vis_num = 0.0
    vis_den = 0.0
    n_frames = 0
    with open(HERE / "euclid_visit_7268_frames.csv", newline="") as f:
        for row in csv.DictReader(f):
            n_frames += 1
            if row["filter"] == "VIS":
                t0 = float(row["start_mjd"])
                exp = float(row["exptime_s"])
                mid = t0 + (exp / 2.0) / 86400.0
                vis_num += mid * exp
                vis_den += exp
    vis_mid_mjd = vis_num / vis_den
    vis_jyear = 2000.0 + (vis_mid_mjd - 51544.5) / 365.25
    print(f"Euclid Visit 7268 frames: {n_frames} | VIS midpoint MJD = {vis_mid_mjd:.6f} (Julian year {vis_jyear:.6f})")

    # 2. Load 4 timed astrometry epochs
    epochs = []
    with open(HERE / "astrometry_epochs.csv", newline="") as f:
        for row in csv.DictReader(f):
            epochs.append((
                row["survey"],
                float(row["epoch_jyear"]),
                float(row["east_mas"]),
                float(row["north_mas"]),
                float(row["sigma_mas"]),
            ))

    def report(label: str, subset):
        t = [r[1] for r in subset]
        e = [r[2] for r in subset]
        n = [r[3] for r in subset]
        s = [r[4] for r in subset]
        _, pmra, se_e, chi2_e, stat_e = weighted_linear_fit(t, e, s)
        _, pmdec, se_n, chi2_n, stat_n = weighted_linear_fit(t, n, s)
        tot = math.hypot(pmra, pmdec)
        dof = 2 * len(subset) - 4
        stat_dof = 2 * len(subset) - 2
        chi2 = chi2_e + chi2_n
        stat = stat_e + stat_n
        print(
            f"{label:14s}: pmRA*={pmra:+7.2f}, pmDec={pmdec:+7.2f}, total={tot:6.2f} +/- {se_e:.2f} mas/yr "
            f"| linear chi2={chi2:.2f}/{dof} (red={chi2/dof:.2f}) vs stationary chi2={stat:.2f}/{stat_dof}"
        )
        return pmra, pmdec, tot, chi2, stat

    pmra, pmdec, tot, chi2, stat = report("All 4 epochs", epochs)
    report("No CatWISE", [r for r in epochs if r[0] != "CatWISE"])
    report("No AllWISE", [r for r in epochs if r[0] != "AllWISE"])

    # 3. Euclid DR1 2-FWHM aperture J - H color (AB magnitudes)
    fj, sfj = 98.17023468, 0.66356116533
    fh, sfh = 76.132728577, 0.5711093545
    jmh = -2.5 * math.log10(fj / fh)
    s_jmh = (2.5 / math.log(10.0)) * math.hypot(sfj / fj, sfh / fh)
    print(f"Euclid DR1 2-FWHM J - H (AB) = {jmh:+.3f} +/- {s_jmh:.3f} mag (W1 - W2 = +1.331 +/- 0.059 mag)")

    assert abs(vis_mid_mjd - 60777.657561) < 1e-4
    assert abs(tot - 202.39) < 0.05
    assert abs(chi2 - 6.79) < 0.05
    assert abs(stat - 981.32) < 0.10
    assert abs(jmh - (-0.276)) < 0.002
    print("ALL METRIC ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
