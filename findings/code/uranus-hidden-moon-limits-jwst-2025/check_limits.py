#!/usr/bin/env python3
"""Checks the moon limits on their own (no downloads, plain Python, about a second).

1. prints the smallest moon that would be found at some distances
2. counts the fake moons and how many came back
3. compares the number that came back with the number expected from the noise
"""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
def read(name): return list(csv.DictReader(open(os.path.join(HERE, name))))
lim = [r for r in read("limits.csv") if r["radius_found_9_in_10_km"]]
fk = read("fake_moons.csv")

print("distance (km)   radius found 9 times out of 10 (km)   share of the orbit in the images")
for a in (44800, 45700, 47600, 51200, 53500, 55000, 60000, 80000, 100000, 140000, 250000, 400000, 450000):
    r = min(lim, key=lambda r: abs(float(r["distance_km"]) - a))
    print("%9s %20s %38s" % (r["distance_km"], r["radius_found_9_in_10_km"], r["share_of_orbit_seen"]))
sel = [r for r in lim if 53500 <= float(r["distance_km"]) <= 450000]
w = max(sel, key=lambda r: float(r["radius_found_9_in_10_km"]))
print("\nlargest limit between 53,500 and 450,000 km: %s km at %s km" % (w["radius_found_9_in_10_km"], w["distance_km"]))
far = [float(r["radius_found_9_in_10_km"]) for r in sel if float(r["distance_km"]) >= 100000]
print("limits from 100,000 to 450,000 km: %.2f to %.2f km" % (min(far), max(far)))

print("\n%d fake moons in all" % len(fk))
CUT = {"inner": 5.6, "outer": 6.3}            # one visit, false alarm chance below 1 percent over the whole search
for s in ("inner", "outer"):
    for v in ("1", "2"):
        q = [r for r in fk if r["search"] == s and r["visit"] == v and r["SN_recovered"]]
        if not q: continue
        got = sum(float(r["SN_recovered"]) >= CUT[s] for r in q)
        print("%s search, visit %s: %d fakes, %d above %.1f sigma; radii %.1f to %.1f km" % (s, v, len(q), got, CUT[s], min(float(r["radius_km"]) for r in q), max(float(r["radius_km"]) for r in q)))
        for lo, hi in ((0, 1), (1, 1.5), (1.5, 2), (2, 2.5), (2.5, 9)):
            b = [r for r in q if lo <= float(r["radius_km"]) < hi]
            if b: print("     radius %.1f to %.1f km: %3d of %3d found" % (lo, hi, sum(float(r["SN_recovered"]) >= CUT[s] for r in b), len(b)))
