#!/usr/bin/env python3
"""Checks the wave list on its own (no downloads, plain Python, about a second).

1. counts the waves by ring and type
2. works out the speeds of free waves in the gamma ring from the gravity of Uranus and compares them with the measured speeds
3. repeats the comparison with wrong wave numbers as a control
4. compares crest positions in the two Webb cameras
"""
import csv, math, os, statistics as st
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "waves.csv"))))
print(len(rows), "waves seen in both visits (at least 8 sigma in visit 1 and 5 sigma in visit 2)")
print("by ring:", dict(Counter(r["ring"] for r in rows)))
print("gamma ring by type:", dict(Counter(r["identification"].split(" (")[0].split(",")[0] if "published" in r["identification"] else r["identification"].split(" (")[0] for r in rows if r["ring"] == "gamma")))

# gravity field and gamma ring orbit (French et al. 2024, Icarus 411, 115957)
GM, RE, J2, J4 = 5.793951322e6, 25559.0, 3.509291e-3, -3.5522e-5
A_GAMMA, APSE = 47626.170, 1.7514650          # km; precession in degrees a day
x = (RE / A_GAMMA) ** 2
N = math.degrees(math.sqrt(GM / A_GAMMA ** 3 * (1 + 1.5 * J2 * x - 15 / 8 * J4 * x * x))) * 86400
print("\ngamma ring particles move at %.3f degrees a day" % N)
def free(m, k):                               # k = -1 inward family, +1 outward family
    return (m * N + k * (N - APSE)) / m
def test(shift):
    """chi-square per wave if the wave number used for the prediction is wrong by `shift`"""
    c = []
    for r in rows:
        if r["ring"] != "gamma" or not r["visit1_speed"] or abs(int(r["family_k"])) != 1 or int(r["m"]) < 1: continue
        if "Ophelia" in r["identification"]: continue
        m, k = int(r["m"]), int(r["family_k"])
        if m + shift < 1: continue
        c.append(((float(r["visit1_speed"]) - free(m + shift, k)) / float(r["visit1_speed_err"])) ** 2)
    return len(c), sum(c) / len(c)
for s in (0, 1, -1, 2):
    n, c = test(s); print("prediction with m%+d: %d waves, chi-square per wave %.2f" % (s, n, c))
two = [abs(float(r["two_visit_speed"]) - free(int(r["m"]), int(r["family_k"]))) for r in rows if r["ring"] == "gamma" and r["two_visit_speed"] and abs(int(r["family_k"])) == 1 and int(r["m"]) > 0 and "Ophelia" not in r["identification"]]
print("speeds from linking the visits, 247.2 days apart (whole turns taken from the prediction): %d waves, median difference %.3f degrees a day" % (len(two), st.median(two)))

lw = list(csv.DictReader(open(os.path.join(HERE, "second_camera.csv"))))
for v in ("1", "2"):
    d = [float(r["phase_difference_deg"]) for r in lw if r["visit"] == v]
    h = [float(r["long_camera_percent"]) / float(r["short_camera_percent"]) for r in lw if r["visit"] == v]
    print("visit %s, second camera: %d of %d waves within 15 degrees of phase, median difference %.1f degrees, median height ratio %.2f" % (v, sum(abs(q) < 15 for q in d), len(d), st.median(abs(q) for q in d), st.median(h)))
# The two-camera list has its own rough speeds, from one visit alone. A visit of T days cannot separate speeds closer than about 360 / (m T);
# a wave is taken as the same one if ring and crest number agree and the speeds agree within a quarter of that.
T = {"1": 0.267, "2": 0.158}
def listed(r):
    m = max(int(r["m"]), 1); tol = 0.25 * 360 / (m * T[r["visit"]])
    return any(q["ring"] == r["ring"] and int(q["m"]) == int(r["m"]) and abs(float(q["expected_speed"]) - float(r["speed_deg_per_day"])) < tol for q in rows)
both = [[r for r in lw if r["visit"] == v and listed(r)] for v in ("1", "2")]
print("of these waves, %d (visit 1) and %d (visit 2) are in the list of %d; the others: %s" % (len(both[0]), len(both[1]), len(rows), dict(Counter(r["ring"] for r in lw if not listed(r)))))
print("waves with a published occultation measurement:", sum(", published" in r["identification"] for r in rows), "| waves with a speed measured inside visit 1:", sum(bool(r["visit1_speed"]) for r in rows), "| riding with their ring:", sum(r["identification"].startswith("co-moving") for r in rows))
