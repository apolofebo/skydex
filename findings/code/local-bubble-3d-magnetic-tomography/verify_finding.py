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

R = load_csv("local_bubble_3d_radial_profile.csv", "7c72fb2dca689d98c935400b1d3ba2c3ce33bbfa66bd8c26efb5fb5349ddb4e1")
B = load_csv("local_bubble_validation_benchmarks.csv", "edd244e2e8d114b9642534d27b42df6e10f24545fd3c5fd879340b37851d5a4d")
S = load_csv("local_bubble_known_structures.csv", "3febffe441df860da80f71c317779e50f0ae3b9df729948ea0339ec5ab9b6950")

check("17 radial bins from 37.5 to 437.5 pc", len(R) == 17 and float(R[0]["r_mid_pc"]) == 37.5 and float(R[-1]["r_mid_pc"]) == 437.5)
check("wall peak median |B| 1.144 uG and p90 2.449 uG", max(float(r["B_med_uG"]) for r in R) == 1.144 and max(float(r["B_p90_uG"]) for r in R) == 2.449)
bmap = {r["benchmark"]: r for r in B}
check("all 13 validation benchmarks PASS", len(B) == 13 and all(r["status"] == "PASS" for r in B))
check("zero-shot Heiles +0.4642 full / +0.4689 holdout (N=1,424)",
      float(bmap["ZeroShot_Heiles_cos2dpsi_full"]["metric_3d"]) == 0.4642 and float(bmap["ZeroShot_Heiles_cos2dpsi_holdout"]["metric_3d"]) == 0.4689 and int(bmap["ZeroShot_Heiles_cos2dpsi_full"]["n_samples"]) == 1424)
check("8 known local structures tabulated", len(S) == 8)
finish("max |div B|/rms = 6.49e-7, 30.02x real/null energy ratio, and SPHEREx r_S = +0.049 (p = 0.47).")
