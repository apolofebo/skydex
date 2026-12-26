#!/usr/bin/env python3
"""Check the counts, separations and flags quoted in the finding. Standard library only."""
import csv
import math
import re
from collections import Counter
from datetime import datetime
from itertools import combinations
from pathlib import Path

GROUPS = {
    "Rubin/LSST 2026": 6,
    "Roman commissioning 2026": 2,
    "Euclid DR1 Deep": 16,
    "Euclid DR1 per-exposure-stationary": 52,
    "JWST NIRCam archival": 8,
    "HST ACS archival": 5,
}
LABELS = {
    "supernova candidate": 87,
    "extragalactic nova candidate": 1,
    "transient (nuclear origin not excluded)": 1,
}
PHOTO_Z_ONLY = (
    "LSST-AP-DO-170028485795905620",
    "LSST-AP-DO-171141191039975483",
    "LSST-AP-DO-171198373455986783",
)


def sep_arcsec(a, b):
    """Great-circle separation (haversine)."""
    r1, d1, r2, d2 = (math.radians(float(v)) for v in (a["ra_deg"], a["dec_deg"], b["ra_deg"], b["dec_deg"]))
    h = math.sin((d2 - d1) / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin((r2 - r1) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


def name_position(name):
    """Position encoded in a JHHMMSS.s-DDMMSS name, or None."""
    m = re.search(r"J(\d\d)(\d\d)(\d\d\.\d)([+-])(\d\d)(\d\d)(\d\d)$", name)
    if not m:
        return None
    h, mi, s, sign, d, am, sec = m.groups()
    dec = int(d) + int(am) / 60 + int(sec) / 3600
    return {"ra_deg": 15 * (int(h) + int(mi) / 60 + float(s) / 3600), "dec_deg": -dec if sign == "-" else dec}


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}{': ' + detail if detail else ''}")
    return ok


def main():
    with open(Path(__file__).with_name("catalog.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    by_name = {r["name"]: r for r in rows}
    closest = min((sep_arcsec(a, b), a["name"], b["name"]) for a, b in combinations(rows, 2))
    tns = min((float(r["tns_nearest_arcsec"]), r["name"]) for r in rows)
    named = [(sep_arcsec(r, p), r["name"]) for r in rows if (p := name_position(r["name"]))]
    flags = Counter(r["program_overlap"].startswith("overlap") for r in rows if r["group"].startswith("JWST"))
    times = [
        abs((datetime.fromisoformat(r["discovery_utc"]) - datetime(1858, 11, 17)).total_seconds() / 86400 - float(r["discovery_mjd"]))
        for r in rows
    ]
    wide = [r for r in rows if r["group"] == "Euclid DR1 per-exposure-stationary"]
    three = sum(int(r["n_det"]) >= 3 for r in wide)
    results = [
        check("89 rows with unique names", len(rows) == len(by_name) == 89),
        check("rows per group", Counter(r["group"] for r in rows) == GROUPS),
        check("labels", Counter(r["label"] for r in rows) == LABELS),
        check("no two rows within 5 arcsec", closest[0] > 5, f"closest pair {closest[0]:.0f} arcsec"),
        check("no earlier TNS entry within 10 arcsec", tns[0] > 10, f"nearest {tns[0]:.1f} arcsec ({tns[1]})"),
        check("names agree with positions", len(named) == 60 and max(named)[0] < 2, f"{len(named)} names, worst {max(named)[0]:.2f} arcsec"),
        check("UTC agrees with MJD", max(times) < 2e-5),
        check("JWST: 5 without and 3 with programme overlap", flags == {False: 5, True: 3}),
        check("photometric redshifts not listed as spectroscopic", all(not by_name[n]["host_z_spec"] for n in PHOTO_Z_ONLY)),
        check("Euclid single-visit set: at least 2 detections each", all(int(r["n_det"]) >= 2 for r in wide), f"{three} have 3 or more"),
        check("comparison limit given for every row except JWST", all(bool(r["comparison_limit_ab"]) != r["group"].startswith("JWST") for r in rows)),
    ]
    named_tns = [r for r in rows if r["tns_name"]]
    results += [
        check("15 rows have unique AT names", len(named_tns) == len({r["tns_name"] for r in named_tns}) == 15),
        check("AT names: 2 Roman and 13 Euclid deep-field", Counter(r["group"] for r in named_tns) == {"Roman commissioning 2026": 2, "Euclid DR1 Deep": 13}),
        check("AT names carry the discovery year", all(r["tns_name"][3:7] == r["discovery_utc"][:4] for r in named_tns)),
    ]
    print(f"{sum(results)}/{len(results)} checks passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
