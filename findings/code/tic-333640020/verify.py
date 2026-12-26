#!/usr/bin/env python3
"""Recompute the plotted points, transit times and simple depths from folded_10min.csv. Standard library only."""
import csv
import math
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
P, T0 = 15.201664, 2460048.0213


def table(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mean(points):
    """Inverse-variance weighted mean and error in ppm."""
    w = [1 / e**2 for _, _, e in points]
    m = sum(wi * (f - 1) for wi, (_, f, _) in zip(w, points)) / sum(w)
    return 1e6 * m, 1e6 / math.sqrt(sum(w))


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}{': ' + detail if detail else ''}")
    return ok


rows = table("folded_10min.csv")
points, by_transit, mids = [], defaultdict(list), {}
for r in rows:
    p = (float(r["hours_from_mid"]), float(r["relative_flux"]), float(r["flux_err"]))
    points.append(p)
    by_transit[r["transit"]].append(p)
    mids[r["transit"]] = (r["sector"], float(r["mid_time_BTJD"]) + 2457000)

print("45-minute averages (hours, ppm, error)")
for k in range(24):
    lo = -9 + 0.75 * k
    m, e = mean([p for p in points if lo <= p[0] < lo + 0.75])
    print(f"  [{lo + 0.375:.3f}, {m:.0f}, {e:.0f}]")

ok = []
print("Mean flux within 1.5 h of mid-transit, minus the mean 3 to 9 h away")
for k, p in sorted(by_transit.items(), key=lambda kv: mids[kv[0]][1]):
    a, ea = mean([q for q in p if abs(q[0]) < 1.5])
    b, eb = mean([q for q in p if 3 < abs(q[0]) < 9])
    d, e = b - a, math.hypot(ea, eb)
    print(f"  Sector {mids[k][0]}, BJD {mids[k][1]:.3f}: depth {d:.0f} +/- {e:.0f} ppm")
    ok.append(check("  flux drops", d > 0))
ok.append(check("seven transits in Sectors 30, 42, 70 and 97", [s for s, _ in sorted(mids.values(), key=lambda x: x[1])] == ["30", "30", "42", "70", "70", "97", "97"]))
off = max(abs((t - T0) / P - round((t - T0) / P)) * P * 1440 for _, t in mids.values())
ok.append(check("transit times follow the quoted ephemeris", off < 1, f"largest difference {off:.2f} min"))
par = {r["parameter"]: r["value"] for r in table("parameters.csv")}
ok.append(check("period and epoch match parameters.csv", float(par["period_days"]) == P and float(par["t0_bjd_tdb"]) == T0))
depth = 1e6 * (1 - min(float(r["relative_flux"]) for r in table("transit_model.csv")))
ok.append(check("model depth is 1380 ppm to within 10", abs(depth - 1380) < 10, f"{depth:.0f} ppm"))
eph = table("ephemeris.csv")
ok.append(check("future transits follow the ephemeris", all(abs(T0 + int(r["epoch"]) * P - float(r["mid_transit_bjd_tdb"])) < 1e-4 for r in eph), f"{len(eph)} listed"))
print(f"{sum(ok)}/{len(ok)} checks passed")
raise SystemExit(0 if all(ok) else 1)
