#!/usr/bin/env python3
"""Check catalog.csv against photometry.csv and the numbers quoted in the finding. Standard library only."""
import csv
import math
from datetime import datetime
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).parent


def table(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sep(a, b):
    """Great-circle separation in arcsec."""
    r1, d1, r2, d2 = (math.radians(float(v)) for v in (a["ra_deg"], a["dec_deg"], b["ra_deg"], b["dec_deg"]))
    h = math.sin((d2 - d1) / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin((r2 - r1) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


def mjd(utc):
    return (datetime.fromisoformat(utc) - datetime(1858, 11, 17)).total_seconds() / 86400


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}{': ' + detail if detail else ''}")
    return ok


cat, phot = table("catalog.csv"), table("photometry.csv")
by = {r["name"]: [p for p in phot if p["name"] == r["name"]] for r in cat}
near = min(sep(a, b) for a, b in combinations(cat, 2))
other = min(float(r["nearest_other_tns_arcsec"]) for r in cat)
ok = [
    check("nine unique AT names", len(cat) == len(by) == 9),
    check("TNS links match names", all(r["tns_url"].endswith("/" + r["name"][3:]) for r in cat)),
    check("580 detections, all at 5 sigma or more", len(phot) == 580 and all(float(p["flux_njy"]) >= 5 * float(p["flux_err_njy"]) for p in phot)),
    check("detections per object", all(len(by[r["name"]]) == int(r["n_detections"]) for r in cat)),
    check("nights per object", all(len({math.floor(float(p["mjd_utc"]) - 0.5) for p in by[r["name"]]}) == int(r["n_nights"]) for r in cat)),
    check("first detection matches the reported discovery", all(
        abs(float(by[r["name"]][0]["mjd_utc"]) - mjd(r["discovery_utc"])) < 2e-5
        and abs(float(by[r["name"]][0]["mag_ab"]) - float(r["discovery_mag_ab"])) < 0.002
        and by[r["name"]][0]["band"] == r["discovery_band"] for r in cat)),
    check("brightest magnitude per object", all(min(p["mag_ab"] for p in by[r["name"]]) == r["brightest_mag_ab"] for r in cat)),
    check("earlier limits predate the first detection", all(mjd(r["earlier_limit_utc"]) < mjd(r["discovery_utc"]) for r in cat)),
    check("three dated limits and six stack limits", sum(r["earlier_limit_type"].startswith("dated") for r in cat) == 3),
    check("no two objects within 5 arcsec", near > 5, f"closest pair {near:.0f} arcsec"),
    check("no other TNS entry within 10 arcsec", other > 10, f"nearest {other:.1f} arcsec"),
]
print(f"{sum(ok)}/{len(ok)} checks passed")
raise SystemExit(0 if all(ok) else 1)
