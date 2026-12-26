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


IMP = table("jwst_l2_micrometeoroid_impacts.csv", "44cf5330701f5a44028219aa079ec0494212af5405e1b2d0a64097e38396b1ef")
WT = table("jwst_fgs_wheel_torque_catalog.csv", "f119e77997746457be2f8c9d6eb7bb49fd497bfe5b7bdf346a7cef02eafca173")
FL = table("jwst_l2_flux_comparison.csv", "9f4c3848530af6eed687c647ce155ad00688e4d546c2eb8a8eb4ac07e214c7a5")

conf = [r for r in IMP if r["classification"] == "confirmed"]
prov = [r for r in IMP if r["classification"] == "provisional"]
check("6 impacts: 4 confirmed, 2 provisional", (len(IMP), len(conf), len(prov)) == (6, 4, 2))
check("2 confirmed and 0 provisional multi-instrument confirmed", (
    sum(1 for r in conf if r["multi_instrument_confirmed"] == "yes"),
    sum(1 for r in prov if r["multi_instrument_confirmed"] == "yes"),
) == (2, 0))
check("all 6 rows exceed 3.96 mN s under consistent 0.65 Hz scaling", all(float(r["delta_p_mNs"]) >= 3.96 for r in IMP))
check("2 of 4 confirmed in forward ram hemisphere", sum(1 for r in conf if r["hemisphere"] == "ram") == 2)
check("peak deflections 10.29 to 21.25 mas", (min(col(IMP, "peak_deflection_mas")), max(col(IMP, "peak_deflection_mas"))) == (10.29, 21.25))
check("1,472 wheel torques", len(WT) == 1472)
inst_c = Counter(r["instrument"] for r in WT)
check("instrument counts match (NIRCam 1176, NIRSpec 143, MIRI 121, NIRISS 29, FGS 3)", (
    inst_c["NIRCAM"], inst_c["NIRSPEC"], inst_c["MIRI"], inst_c["NIRISS"], inst_c["FGS"]
) == (1176, 143, 121, 29, 3))
check("4 flux thresholds and 0.0360 at 3.96 mN s", len(FL) == 4 and FL[0]["rate_per_100hr"] == "0.0360" and FL[0]["n_confirmed"] == "4" and FL[0]["n_incl_provisional"] == "6")
check("plotted points: Confirmed L2 impacts (4)", plotted("Confirmed L2 impacts (4)") == [[float(r["ram_apex_deg"]), float(r["delta_p_mNs"])] for r in conf])
check("plotted points: Provisional candidates (2)", plotted("Provisional candidates (2)") == [[float(r["ram_apex_deg"]), float(r["delta_p_mNs"])] for r in prov])
want = [[r["event_id"], r["classification"], r["utc_time"], r["jwst_program"], r["peak_deflection_mas"], r["delta_p_mNs"], r["equiv_mass_ug"], r["ram_apex_deg"], r["multi_instrument_confirmed"]] for r in IMP]
check("table of 6 L2 impact events", page_rows(r"JWST-L2-IMP-\d\d") == want)
finish("80,123 files, 15,012 valid hr, 12,842 mid-exp hr, calibration gates, and 0 surviving time-reversed nulls (p = 3.96e-9).")
