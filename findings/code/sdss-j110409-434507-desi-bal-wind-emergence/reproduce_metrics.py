#!/usr/bin/env python3
"""Offline reproduction script for SDSS J110409.96+434507.0 (DESI DR1 TARGETID 39633144374102108).

Reads bundled spectra_j1104_w01.csv (2004-02-18 SDSS + 2022-01-08 & 2022-02-20 DESI DR1 normalized rest-frame
spectra at z = 1.8069) and reproduces:
  1. C IV balnicity index (BI, 3,000-25,000 km/s, contiguous >= 2,000 km/s below 0.90) across all 3 epochs.
  2. Rest-frame equivalent-width absorption increase (Delta EW, 18,800-25,000 km/s core) and median core flux ratio.
  3. Zero spectrograph dichroic-seam overlap in the core trough on all 3 nights.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
C_KMS = 299792.458
CIV_A = 1549.48


def vel_kms(wave_a: float) -> float:
    r = CIV_A / wave_a
    return C_KMS * (r * r - 1.0) / (r * r + 1.0)


def compute_bi(waves: list[float], smooth: list[float], valid: list[bool], seam: list[bool]) -> float:
    pts = []
    for w, f, ok, sm in zip(waves, smooth, valid, seam):
        if not ok or sm:
            continue
        v = vel_kms(w)
        if 3000.0 <= v <= 25000.0:
            pts.append((v, f))
    pts.sort(key=lambda x: x[0])
    bi = 0.0
    run_start = None
    run_pts = []
    for i, (v, f) in enumerate(pts):
        if f < 0.9:
            if run_start is None:
                run_start = v
                run_pts = [(v, f)]
            else:
                run_pts.append((v, f))
        else:
            if run_start is not None and (run_pts[-1][0] - run_start) >= 2000.0:
                for j in range(1, len(run_pts)):
                    v_mid = 0.5 * (run_pts[j][0] + run_pts[j - 1][0])
                    if v_mid >= run_start + 2000.0:
                        dv = run_pts[j][0] - run_pts[j - 1][0]
                        bi += max(0.0, 1.0 - run_pts[j][1] / 0.9) * dv
            run_start = None
            run_pts = []
    if run_start is not None and (run_pts[-1][0] - run_start) >= 2000.0:
        for j in range(1, len(run_pts)):
            v_mid = 0.5 * (run_pts[j][0] + run_pts[j - 1][0])
            if v_mid >= run_start + 2000.0:
                dv = run_pts[j][0] - run_pts[j - 1][0]
                bi += max(0.0, 1.0 - run_pts[j][1] / 0.9) * dv
    return bi


def core_ew_and_ratio(waves: list[float], flux: list[float], valid: list[bool], seam: list[bool]):
    pts = []
    seam_hits = 0
    for w, f, ok, sm in zip(waves, flux, valid, seam):
        v = vel_kms(w)
        if 18800.0 <= v <= 25000.0:
            if sm:
                seam_hits += 1
            elif ok:
                pts.append((w, f))
    pts.sort(key=lambda x: x[0])
    ew = 0.0
    for i in range(1, len(pts)):
        dw = pts[i][0] - pts[i - 1][0]
        ew += (1.0 - 0.5 * (pts[i][1] + pts[i - 1][1])) * dw
    med = sorted(p[1] for p in pts)[len(pts) // 2]
    return ew, med, seam_hits


def main() -> None:
    epochs: dict[int, dict] = {}
    with open(HERE / "spectra_j1104_w01.csv", newline="") as f:
        for row in csv.DictReader(f):
            idx = int(row["epoch_idx"])
            e = epochs.setdefault(idx, {"survey": row["survey"], "date": row["obs_date"], "w": [], "f": [], "s": [], "ok": [], "sm": []})
            e["w"].append(float(row["rest_wave_A"]))
            e["f"].append(float(row["norm_flux"]))
            e["s"].append(float(row["smooth_flux"]))
            e["ok"].append(bool(int(row["valid"])))
            e["sm"].append(bool(int(row["seam"])))

    res = {}
    for idx in sorted(epochs):
        e = epochs[idx]
        bi = compute_bi(e["w"], e["s"], e["ok"], e["sm"])
        ew, med, seam_hits = core_ew_and_ratio(e["w"], e["f"], e["ok"], e["sm"])
        res[idx] = (bi, ew, med, seam_hits)
        print(f"Epoch {idx} ({e['survey']:8s} {e['date']}): BI = {bi:7.1f} km/s | core EW = {ew:+6.2f} A | core median = {med:.3f} | seam hits = {seam_hits}")

    bi0, ew0, med0, sm0 = res[0]
    bi1, ew1, med1, sm1 = res[1]
    bi2, ew2, med2, sm2 = res[2]
    print(f"Delta EW (2022-01-08 minus 2004): {ew1 - ew0:+.2f} A | flux ratio: {med1/med0:.3f}")
    print(f"Delta EW (2022-02-20 minus 2004): {ew2 - ew0:+.2f} A | flux ratio: {med2/med0:.3f}")

    assert bi0 == 0.0 and sm0 == 0
    assert bi1 > 1200.0 and bi2 > 1200.0 and sm1 == 0 and sm2 == 0
    assert (ew1 - ew0) > 12.0 and (ew2 - ew0) > 12.0
    assert 0.40 < (med1 / med0) < 0.56 and 0.40 < (med2 / med0) < 0.56
    print("ALL METRIC ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
