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


MB = table("galex_5ms_uv_microbursts.csv", "f3e62ebcfcdd7629e5604e41a7e785bb24e2b13fc8a0929259fb7be43904f966")
RT = table("galex_5ms_rare_class_rates_and_limits.csv", "10b2f2f94d97e63f1bd9f2c97245464030eee9dd29479ea6b56a38172f5afbfd")
hc = [r for r in MB if r["classification"] == "high_confidence"]
ca = [r for r in MB if r["classification"] == "candidate"]
bd = [r for r in MB if r["stellar_class"] == "ultracool_brown_dwarf"]
other = [r for r in MB if r["stellar_class"] != "ultracool_brown_dwarf"]
check("44 visually verified bursts on 44 unique stars (34 high-conf., 10 cand.)", (len(MB), len({r["gaia_dr4_source_id"] for r in MB}), len(hc), len(ca)) == (44, 44, 34, 10))
check("100% visually verified and all active NUV+FUV rows have populated fuv_photons_win",
      all(r["visual_qa_verified"] == "yes" for r in MB) and all(r["fuv_photons_win"] != "" for r in MB if r["detector_mode"] == "NUV+FUV"))
check("42/44 non-pilot bursts have populated distance_pc", sum(1 for r in MB if r["distance_pc"] != "") == 42)
check("18 ultracool/brown dwarfs (13 high-conf., 5 cand.)", (len(bd), sum(1 for r in bd if r["classification"] == "high_confidence")) == (18, 13))
check("32 of 44 below 2 sigma visit flux", sum(1 for r in MB if r["visit_invisible_lt_2sigma"] == "yes") == 32)
check("timescales: 2 at 2.0 s, 6 at 5.0 s, 36 at 10.0 s", Counter(r["timescale_s"] for r in MB) == {"2.00": 2, "5.00": 6, "10.00": 36})
check("11 stars with RUWE > 2.0", sum(1 for r in MB if r["ruwe"] and float(r["ruwe"]) > 2.0) == 11)
check("white-dwarf combined UL < 0.937 star^-1 yr^-1", any(r["ul95_per_star_yr"] == "0.937" for r in RT))
check("plotted points: M dwarfs and high-RUWE binaries (26)", plotted("M dwarfs and high-RUWE binaries (26)") == [[float(r["visit_flux_sigma"]), float(r["g2_peak_curve"])] for r in other])
check("plotted points: Ultracool and brown dwarfs (18)", plotted("Ultracool and brown dwarfs (18)") == [[float(r["visit_flux_sigma"]), float(r["g2_peak_curve"])] for r in bd])
hl = sorted(bd, key=lambda r: (0 if r["classification"] == "high_confidence" else 1, float(r["timescale_s"]), -float(r["g2_peak_curve"])))[:10]
want = [[r["burst_id"], r["gaia_dr4_source_id"], r["classification"], r["detector_mode"], r["distance_pc"] or "–", r["timescale_s"], r["g2_peak_curve"], r["visit_flux_sigma"], r["fuv_photons_win"] if r["fuv_photons_win"] != "" else "–"] for r in hl]
check("table of 10 leading ultracool/brown-dwarf micro-bursts", page_rows(r"GALEX-MB-\d{3}") == want)
finish("20,494 clean eclipses, 1,126,036 star-visits, 0/208,996 NUV-only nulls, 28 Part-2 overlaps & 5 streak/halo artifacts removed, 39 uninspected archived separately.")
