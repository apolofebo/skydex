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

L = load_csv("jwst_fgs_subkm_kbo_limits.csv", "562eeacc75f48946ce363c4529eebc917162ee686cc21d9d50ba16a12a342efb")
E = load_csv("jwst_fgs_exposure_and_nulls.csv", "4aa543e1000fbbaf12f750015af703ed9741f64301be7187237b3454debda50b")

emap = {r["partition"]: r for r in E}
check("full deduplicated ecliptic 18,427 files / 3,106.029 hr / 0 KBOs",
      int(emap["full_archive_dedup_ecliptic_lt12"]["valid_files"]) == 18427 and abs(float(emap["full_archive_dedup_ecliptic_lt12"]["valid_hours"]) - 3106.029) < 1e-3 and int(emap["full_archive_dedup_ecliptic_lt12"]["certified_kbo_or_fp"]) == 0)
check("production null file counts aligned with production hours (772 / 361.22 hr; 19,199 / 3,467.25 hr)",
      int(emap["null_highlat_gt45_production"]["valid_files"]) == 772 and abs(float(emap["null_highlat_gt45_production"]["valid_hours"]) - 361.22) < 1e-3 and int(emap["null_sign_inverted_production"]["valid_files"]) == 19199 and abs(float(emap["null_sign_inverted_production"]["valid_hours"]) - 3467.249) < 1e-3)
null_parts = ("null_highlat_gt45_production", "null_highlat_gt45_calibration_holdout", "null_sign_inverted_production", "null_sign_inverted_calibration_holdout")
null_hr = sum(float(emap[k]["valid_hours"]) for k in null_parts)
check("cumulative null 4,080.13 hr with 0 FPs", abs(null_hr - 4080.129) < 1e-2 and all(int(emap[k]["certified_kbo_or_fp"]) == 0 for k in null_parts))
lmap = {(r["velocity_convention"], r["footprint"], r["radius_bin"]): float(r["sigma_95_deg2"]) for r in L}
check("v=25 km/s limits 3.17e7 (r>=300m) and 3.07e7 (r>=450m)",
      abs(lmap[("benchmark_25kms", "all_beta_lt12", "r_ge_300m")] - 31729000.0) < 1e3 and abs(lmap[("benchmark_25kms", "all_beta_lt12", "r_ge_450m")] - 30700000.0) < 1e3)
check("v=15 km/s L2 limits 5.29e7 (r>=300m) and 5.12e7 (r>=450m)",
      abs(lmap[("jwst_l2_quadrature_15kms", "all_beta_lt12", "r_ge_300m")] - 52882000.0) < 1e3 and abs(lmap[("jwst_l2_quadrature_15kms", "all_beta_lt12", "r_ge_450m")] - 51166000.0) < 1e3)
finish("8x8 pixel-cube RTS forensic rejection of 2 raw triggers and Schlichting et al. (2012) comparison.")
