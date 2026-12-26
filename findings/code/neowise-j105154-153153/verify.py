"""Recompute the flux changes from the supplied tables with Python 3.9+.

This checks the 11 published matches against the individual measurements.
It does not extract photometry from images or choose new pairings.
"""
import csv
import math
from pathlib import Path
from statistics import median, quantiles


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(name, count):
    with Path(__file__).with_name(name).open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    require(len(rows) == count, name)
    require(all(r["AllWISE"] == "J105154.74+153153.8" for r in rows), name)
    return rows


visits = read("neowise.csv", 21)
dates = [r["Visit_UTC"] for r in visits]
require(dates == sorted(set(dates)), "Expected chronological visits")
print("NEOWISE exposures", sum(int(v["Selected_exposures"]) for v in visits))
for band in ("W1", "W2"):
    mag = [float(r[f"Median_{band}_mag"]) for r in visits]
    base = median(mag[:19])
    ratios = [10 ** (0.4 * (base - x)) for x in mag]
    for r, value in zip(visits, ratios):
        ref = float(r[f"{band}_flux_ratio_to_first_19_visits"])
        require(math.isclose(ref, value, abs_tol=0.000051), r["Visit_UTC"])
    print(band, "baseline mag", base, "last two ratios", *[round(v, 4) for v in ratios[-2:]])

frames = read("spherex.csv", 164)
by_id = {r["obsid"]: r for r in frames}
require(len(by_id) == len(frames), "Duplicate exposure ID")
used = set()
ratios = {"PSF": [], "aperture": []}
for row in read("spherex-pairs.csv", 11):
    group = []
    for year in ("2025", "2026"):
        obsid = row["observation_" + year]
        require(obsid not in used, "Exposure reused")
        used.add(obsid)
        frame = by_id[obsid]
        date = frame["date_utc"][:10]
        require(date == row["UTC_" + year] and year+"-01" <= date < year+"-09", obsid)
        require(frame["detector"] == row["detector"] and float(frame["reduced_chi2"]) < 4, obsid)
        require(frame["wavelength_um"] == row[f"wavelength_{year}_um"], obsid)
        for method in ratios:
            value = float(frame[method.lower()+"_mjy"])
            require(0 < value < math.inf and value == float(row[f"{method}_{year}_mJy"]), obsid)
        group.append(frame)
    early, late = group
    require(abs(float(late["wavelength_um"]) - float(early["wavelength_um"])) <= 0.018, "Wavelength")
    for method, values in ratios.items():
        key = method.lower() + "_mjy"
        values.append(float(late[key]) / float(early[key]))
for method, values in ratios.items():
    q1, q2, q3 = quantiles(values, n=4, method="inclusive")
    print(method, f"{sum(v < 1 for v in values)}/{len(values)} fainter",
          f"median ratio {q2:.4f}, middle half {q1:.4f} to {q3:.4f}")
