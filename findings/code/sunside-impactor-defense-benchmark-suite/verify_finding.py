#!/usr/bin/env python3
"""Check the numbers on this page against the released tables. Standard library only, no network."""
import csv
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = HERE.parents[1] / f"{HERE.name}.md"
TEXT = PAGE.read_text(encoding="utf-8")
OK = []


def check(label, ok, detail=""):
    OK.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {label}{': ' + str(detail) if detail != '' else ''}")


def load_csv(name, expected_sha256):
    data = (HERE / name).read_bytes()
    check(f"{name} matches released file", hashlib.sha256(data).hexdigest() == expected_sha256)
    return list(csv.DictReader(data.decode("utf-8").splitlines()))


def finish(note_only):
    check("page has no issue links or local paths", not re.search(r"(?<![\w&/])#\d+\b|(?<![\w.:/])/(?:[a-zA-Z_]+/){2,}", TEXT))
    pending = sorted(set(re.findall(r"\[[A-Z_]+_PENDING\]", TEXT)))
    if pending:
        print("NOTE  placeholders to fill before release:", ", ".join(pending))
    print("Quoted from release note (not recomputed from summary CSV):", note_only)
    print(f"{sum(OK)}/{len(OK)} checks passed")
    raise SystemExit(0 if all(OK) else 1)

P = load_csv("sunside_architecture_pareto_10k.csv", "8b2fe6dff5a71c8895a154d8fa537c182104cebad3882f382b18c9da429dba5b")
G = load_csv("glm_shockwarn_v2_9yr_summary.csv", "d803464d28eefcf7e148ac9b3e3fd7a73b430787c613b5296b5fa47096183433")
R = load_csv("twilight_quad_radon_mag_gain.csv", "772799e002b2161fd63a92ff5fe07d2878cafc8e5d063a243d6a01aed00f49ee")

pmap = {r["arch_id"]: r for r in P}
check("15 Pareto architectures loaded", len(P) == 15)
check("Pareto miss rates 69.01%, 24.56%, 2.13%",
      float(pmap["rubin_neosurveyor"]["mean_miss24h_20_100m_pct"]) == 69.01 and float(pmap["plus_l1_opt_baffle60"]["mean_miss24h_20_100m_pct"]) == 24.56 and float(pmap["plus_neomir"]["mean_miss24h_20_100m_pct"]) == 2.13)
gmap = {r["metric"]: float(r["value"]) for r in G}
check("GLM recall 0.9516, 0.00 FA/hr, AUC 0.9877, stereo 3.71 km RMS",
      gmap["zero_fp_bolide_recall"] == 0.9516 and gmap["heldout_false_alarm_rate"] == 0.0 and abs(gmap["roc_auc_combined_heldout"] - 0.987721) < 1e-5 and gmap["stereo_peak_alt_rms_km"] == 3.71)
check("Quad-Radon 7 velocity bins, +0.292 to +1.279 mag gain",
      len(R) == 7 and abs(float(R[0]["gain_vs_psf_3of4_mag"]) - 0.292) < 1e-3 and abs(float(R[-1]["gain_vs_psf_3of4_mag"]) - 1.279) < 1e-3)
finish("363 CNEOS impactor calibration, 14.0x Vera Rubin projection, and ZTF stop-rule gate scores.")
