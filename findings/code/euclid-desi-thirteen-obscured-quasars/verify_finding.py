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


QS = table("euclid_desi_obscured_quasars.csv", "c571072da30d9af7a265438920a570f463f2b36ea83667b7a6c23efba5a8240c")
ha = [r for r in QS if r["broad_line"] == "H-alpha"]
he = [r for r in QS if r["broad_line"] != "H-alpha"]
check("13 verified quasars: 12 broad H-alpha, 1 broad He I", (len(QS), len(ha), len(he)) == (13, 12, 1))
check("redshifts 0.6399 to 1.4193", (min(col(QS, "redshift")), max(col(QS, "redshift"))) == (0.6399, 1.4193))
check("FWHM 3200 to 7200 km/s", (min(col(QS, "fwhm_km_s")), max(col(QS, "fwhm_km_s"))) == (3200.0, 7200.0))
check("all 13 have dBIC_vs_outflow >= 18.9", min(col(QS, "dbic_vs_outflow")) == 18.9 and max(col(QS, "dbic_vs_outflow")) == 526.1)
check("C007 flagged as known X-ray AGN", any(r["candidate_id"] == "C007" and r["novelty_flag"] == "known_xray_agn_check_zou2019" for r in QS))
check("plotted points: Broad H-alpha quasars (12)", plotted("Broad H-alpha quasars (12)") == [[float(r["redshift"]), float(r["fwhm_km_s"])] for r in ha])
check("plotted points: Broad He I 1.083 um AGN (1)", plotted("Broad He I 1.083 um AGN (1)") == [[float(r["redshift"]), float(r["fwhm_km_s"])] for r in he])
want = [[r["candidate_id"], r["name"], r["redshift"], r["broad_line"], r["fwhm_km_s"], r["ew_rest_a"], r["broad_snr"], r["dbic_vs_outflow"], r["rolls_detected"]] for r in QS]
check("table of 13 obscured broad-line quasars", page_rows(r"C\d{3}") == want)
finish("20,172 parent targets, 16,466 testable, 84 vs 11 inverted nulls, calibration gates, and 264 Type-1 controls.")
