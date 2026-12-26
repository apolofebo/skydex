#!/usr/bin/env python3
"""Check the numbers, plotted points, and table rows on this page against the released CSV table(s).
Standard library only, no network."""
import csv
import hashlib
import re
from collections import Counter
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
PAGE = HERE.parents[1] / f"{HERE.name}.md"
TEXT = PAGE.read_text(encoding="utf-8")
OK = []


def check(label, ok, detail=""):
    OK.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {label}{': ' + str(detail) if detail != '' else ''}")


def table(name, sha256):
    data = (HERE / name).read_bytes()
    check(f"{name} matches the released file", hashlib.sha256(data).hexdigest() == sha256)
    return list(csv.DictReader(data.decode("utf-8").splitlines()))


def col(rows, name):
    return [float(x[name]) for x in rows if x[name] != ""]


def plotted(label):
    block = re.search(r'- label: "' + re.escape(label) + r'"\n(.*?)(?=\n    - label:|\nreproduce:)', TEXT, re.S)
    lines = block[1].splitlines() if block else []
    return [[float(x) for x in line.strip()[3:-1].split(",")] for line in lines if line.strip().startswith("- [")]


def page_rows(first_cell):
    rows = [[c.strip() for c in line.split("|")[1:-1]] for line in TEXT.splitlines() if line.startswith("|")]
    return [c for c in rows if c and re.fullmatch(first_cell, c[0])]


def finish(not_tested):
    batch = re.search(r"^batch_count: (\d+)", TEXT, re.M)
    print(f"      page lists batch_count {batch[1]}")
    check("page has no issue links or file-system paths", not re.search(r"(?<![\w&/])#\d+\b|(?<![\w.:/])/(?:[a-z_]+/){2,}", TEXT))
    pending = sorted(set(re.findall(r"\[[A-Z_]+_PENDING\]", TEXT)))
    if pending:
        print("NOTE  still to be filled in before publication:", ", ".join(pending))
    print("Quoted from the note, not recomputable from the table:", not_tested)
    print(f"{sum(OK)}/{len(OK)} checks passed")
    raise SystemExit(0 if all(OK) else 1)


SN = table("ztf_dr24_presn_outbursts.csv", "439826a6caadc88ba932c81dffe8f94ac605c2b9eaf125e9019abc81be1a570e")
RT = table("ztf_dr24_presn_intrinsic_rates.csv", "77b1c9e6dfb44482d9980e6e29d0d9d6330a7f80cf6824dd1a3004edd053dbe0")
hc = [r for r in SN if r["classification"] == "high_confidence"]
ca = [r for r in SN if r["classification"] == "candidate"]
check("3 unannounced outbursts: 2 high-confidence, 1 candidate", (len(SN), len(hc), len(ca)) == (3, 2, 1))
check("all 3 are SN IIn with dual-band g+r", all(r["sn_type"] == "SN IIn" and r["bands"] == "g+r" for r in SN))
check("SN 2025agii labeled early_sustained_precursor (not detached)", any(r["sn_name"] == "SN 2025agii" and r["morphology"] == "early_sustained_precursor" for r in SN))
check("SN 2024advj has earlier eruption at -147.8 d and window-mean -13.92", any(r["sn_name"] == "SN 2024advj" and r["earlier_eruption_days"] == "-147.8" and r["window_mean_abs_mag"] == "-13.92" for r in SN))
check("intrinsic rate 10.68% (k=5) in [-15, -14] and 7.63% (k=2) in [-14, -13]", (RT[0]["all_certified_k"], RT[0]["all_rate_pct"], RT[1]["all_rate_pct"]) == ("5", "10.68", "7.63"))
check("plotted points: High-confidence pre-30 d outbursts (2)", plotted("High-confidence pre-30 d outbursts (2)") == [[float(r["window_center_days"]), float(r["peak_abs_mag_r"])] for r in hc])
check("plotted points: Continuous precursor candidate (1)", plotted("Continuous precursor candidate (1)") == [[float(r["window_center_days"]), float(r["peak_abs_mag_r"])] for r in ca])
want = [[r["sn_name"], r["ztf_name"], r["classification"], r["morphology"], r["redshift"], r["window_days_pre_disc"], r["window_mean_abs_mag"], r["peak_abs_mag_r"], r["detection_snr"], r["detected_pre_30d"]] for r in SN]
check("table of 3 unannounced outbursts", page_rows(r"SN \d{4}[a-z]+") == want)
finish("168 total CCSNe, 149 scored, 0/291 Type Ia controls, 4 blind recoveries, SN 2025xhp excluded, and 1,490 injections.")
