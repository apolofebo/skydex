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

T = load_csv("gaia_dr4_dark_subhalo_wake_limits.csv", "367834a4c178900cbfb4db13c4ccda83763650850055b1891915bb111d402cb5")
check("4 mass bins from 1e+07 to 1e+08 Msun", [r["subhalo_mass_msun"] for r in T] == ["1e+07", "3e+07", "5e+07", "1e+08"])
tmap = {r["subhalo_mass_msun"]: r for r in T}
check("MW >=3e7 blind limits 0.0577-0.0655 kpc^-3",
      float(tmap["3e+07"]["mw_n95_blind_kpc_m3"]) == 0.0655 and float(tmap["1e+08"]["mw_n95_blind_kpc_m3"]) == 0.0577)
check("LMC >=3e7 blind limits 0.0354-0.0519 kpc^-2",
      float(tmap["5e+07"]["lmc_sigma95_blind_kpc_m2"]) == 0.0519 and float(tmap["1e+08"]["lmc_sigma95_blind_kpc_m2"]) == 0.0354)
check("MW >=3e7 mean blind completeness 93.3% and diff 100%",
      abs(sum(float(tmap[m]["mw_completeness_blind"]) for m in ("3e+07","5e+07","1e+08")) / 3 - 0.9333) < 0.002 and all(float(tmap[m]["mw_completeness_diff"]) == 1.0 for m in ("3e+07","5e+07","1e+08")))
finish("41.92M MW / 11.87M LMC sample sizes, 0/240 LOO nulls, IPD correlation (-0.326), and 15 Myr crossing rates.")
