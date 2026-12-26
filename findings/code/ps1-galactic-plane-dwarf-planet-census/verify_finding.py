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

L = load_csv("ps1_galactic_plane_limits.csv", "881bfe4087d95cce14a251eea173d4470436cb609fc8e1844ba1e7111acd2337")
C = load_csv("ps1_blind_control_recoveries.csv", "d57f0ebada9c1911ba2f76cf0c04f81cb1f9d2e9fea20ab42bbd97c4e5db9e3d")

ov = [r for r in L if r["H_bin"] == "2.0-5.5_all"][0]
check("overall 281/340 = 82.65%, limit < 3.62 worlds (< 0.473/1000 deg2)",
      int(ov["n_injected"]) == 340 and int(ov["n_recovered"]) == 281 and float(ov["completeness_pct"]) == 82.65 and float(ov["poisson_95_ul_worlds"]) == 3.62 and float(ov["poisson_95_ul_per_1000deg2"]) == 0.473)
bins = [r for r in L if r["H_bin"] != "2.0-5.5_all"]
check("sum of H-r grid injections equals 340 and recovered equals 281",
      sum(int(r["n_injected"]) for r in bins) == 340 and sum(int(r["n_recovered"]) for r in bins) == 281)
check("65-95 AU limits include 3.15 and 3.28", any(float(r["poisson_95_ul_worlds"]) == 3.15 for r in bins) and any(float(r["poisson_95_ul_worlds"]) == 3.28 for r in bins))
check("3 blind control worlds (Mani, Quaoar in GP; Sedna anchor)",
      len(C) == 3 and sum(1 for r in C if r["role"] == "galactic_plane_blind_recovery") == 2)
finish("307/307 tiles (7,653.61 deg^2), 97.923% Gaia DR4 purge, and 0/66 inline physical-null survivors.")
