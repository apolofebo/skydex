#!/usr/bin/env python3
"""Recompute the numbers quoted for V2896 Cyg from the tables in this folder.

Standard library only. Run from the repository root:
    python3 findings/code/v2896-cyg-eclipses-switched-on/check.py

plates.csv   one row per Harvard plate: image-level depth of V2896 Cyg relative to
             same-plate comparison stars, zero point from the same series' out-of-eclipse
             ("reference") plates, divided by the series' plate slope. Positive = fainter.
             Two apertures: A (radius 1.0 x FWHM, main) and B (1.5 x FWHM).
             Phases: linear TESS ephemeris BJD 2458683.68896 + 1.7065734 E, and a quadratic
             ephemeris with c = -1.43e-9 d/cycle^2 fitted to 1954-1990 DASCH catalogue data.
             tess_depth_at_phase_* = depth the TESS eclipse template predicts at that phase.
controls.csv same method on known eclipsing binaries on the same plate series, 1890-1953.
tess_depths.csv depth of both eclipses in each TESS sector (TESScut pixels, 2.5 px aperture).
"""
import csv
import math
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(HERE, name), newline="") as fh:
        return list(csv.DictReader(fh))


def num(x):
    return float(x) if x not in ("", None) else float("nan")


plates = read("plates.csv")
for r in plates:
    for k in ("year", "phase_linear", "phase_quadratic", "tess_depth_at_phase_linear",
              "tess_depth_at_phase_quadratic", "depth_aperture_A", "depth_aperture_B",
              "dasch_catalogue_residual"):
        r[k] = num(r[k])
    r["ref"] = r["reference_plate"] == "1"


def era(ap, sel, eph, label):
    """Mean depth of plates within eclipse (template depth > 0.15 mag at their phase).

    The standard error is the larger of the scatter of these plates and the robust scatter
    of all reference plates, each divided by sqrt(n) (same rule as the original analysis).
    """
    key = "depth_aperture_" + ap
    ekey = "tess_depth_at_phase_" + eph
    ins = [r for r in plates if sel(r["year"]) and r[ekey] > 0.15 and not math.isnan(r[key])]
    refs = [r[key] for r in plates if r["ref"] and not math.isnan(r[key])]
    sd_ref = 1.4826 * st.median([abs(v) for v in refs])
    d = [r[key] for r in ins]
    if len(d) < 2:
        print("%-38s n %d" % (label, len(d)))
        return None
    n = len(d)
    err = max(st.stdev(d), sd_ref) / math.sqrt(n)
    exp = st.mean(r[ekey] for r in ins)
    print("%-38s ap %s  n %2d  mean %+.3f +- %.3f  median %+.3f  (TESS-size eclipse: %.2f)"
          % (label, ap, n, st.mean(d), err, st.median(d), exp))
    return st.mean(d), err


print("== Harvard plates, image-level depth of V2896 Cyg at mid-eclipse (mag)")
res = {}
for ap in ("A", "B"):
    res[ap, "early"] = era(ap, lambda y: y < 1954, "linear", "1890-1953, linear ephemeris")
    era(ap, lambda y: y < 1954, "quadratic", "1890-1953, quadratic ephemeris")
    era(ap, lambda y: 1954 < y < 1970, "linear", "1954-1969, linear ephemeris")
    era(ap, lambda y: 1970 < y < 1978.5, "linear", "1970-1978, linear ephemeris")
    era(ap, lambda y: 1970 < y < 1978.5, "quadratic", "1970-1978, quadratic ephemeris")
    res[ap, "late"] = era(ap, lambda y: y > 1978.5, "quadratic", "1979-1989, quadratic ephemeris")
    era(ap, lambda y: y > 1978.5, "linear", "1979-1989, linear ephemeris")
    print()

print("== Same-plate positive controls, 1890-1953 (aperture A)")
worst = 1.0
for c in read("controls.csv"):
    line = "%-10s n %2s  measured %+.3f +- %.3f" % (c["star"], c["early_plates_in_eclipse"],
                                                    float(c["measured_depth_aperture_A"]),
                                                    float(c["err_A"]))
    if c["recovery_scale"]:
        worst = min(worst, float(c["recovery_scale"]))
        line += "  known %.3f  recovered fraction %s +- %s" % (
            float(c["known_depth_dasch_catalogue_fold"]), c["recovery_scale"], c["err_scale"])
    print(line)
m, e = res["A", "early"]
expect = worst * 0.30
print("If V2896 Cyg had TESS-size eclipses (0.30 mag) and only the worst recovery (%.2f) applied,"
      " the plates would show %+.2f mag; measured %+.3f +- %.3f, i.e. %.1f sigma below."
      % (worst, expect, m, e, (expect - m) / e))
print()

print("== TESS, depth by sector (2.5 px aperture, mag)")
t = read("tess_depths.csv")
for r in t:
    print("sector %3s  %.2f  primary %s  secondary %s" % (r["sector"], float(r["year"]),
                                                          r["primary_depth_r2.5px"],
                                                          r["secondary_depth_r2.5px"]))
yrs = [float(r["year"]) for r in t]
for col in ("primary_depth_r2.5px", "secondary_depth_r2.5px"):
    d = [float(r[col]) for r in t]
    slope = st.linear_regression(yrs, d).slope
    print("%-24s %.3f (2019) -> %.3f (2024): slope %+.4f mag per year"
          % (col, st.mean(d[:2]), st.mean(d[-3:]), slope))
