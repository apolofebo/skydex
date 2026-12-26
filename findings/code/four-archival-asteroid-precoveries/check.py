"""Verify each reported span and residual summary from the supplied tables.

Python 3.9+. No third-party packages or network access. B. Tossell, MIT.
"""
import csv
import datetime as dt
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_table(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def span(rows):
    t = [dt.datetime.fromisoformat(r["utc"].replace("Z", "+00:00")) for r in rows]
    return (max(t) - min(t)).total_seconds() / 86400


def rms(rows):
    return math.sqrt(sum(float(r[k])**2 for r in rows
                         for k in ("east_as", "north_as")) / (2 * len(rows)))


def check(ok, text):
    if not ok:
        raise ValueError(text)


def main():
    rows = read_table("positions.csv")
    results = read_table("summary.csv")
    solutions = json.loads((ROOT / "orbits.json").read_text(encoding="utf-8"))
    check(len(results) == len(solutions), "object count")
    check({r["object"] for r in rows} == set(solutions) ==
          {q["object"] for q in results}, "object mismatch")
    check(len({(r["utc"], r["station"], r["ra_deg"], r["dec_deg"]) for r in rows})
          == len(rows), "duplicate observations")
    for q in results:
        name = q["object"]
        data = solutions[name]
        sample = [r for r in rows if r["object"] == name]
        old = [r for r in sample if r["source"] in ("MPC", "Mathur")]
        new = [r for r in sample if r["source"] in ("ITF", "Parallax")]
        check(len(sample) == len(old) + len(new), name + " unexpected source")
        check(len(old) == int(q["reference_rows"]) and len(new) == int(q["added_rows"]),
              name + " sample sizes")
        check(set(data["stations"]) == {r["station"] for r in sample}, "station list")
        check(all(0 <= float(r["ra_deg"]) < 360 and -90 <= float(r["dec_deg"]) <= 90
                  and float(r["fit_scale_as"]) > 0 for r in sample), name + " angles or scale")
        check(set(data["date_out"]) == {r["utc"][:10] for r in new}, name + " date test")
        metrics = dict(reference_days=span(old), combined_days=span(sample),
                       combined_julian_years=span(sample)/365.25,
                       axis_rms_as=rms(sample), added_axis_rms_as=rms(new),
                       max_radial_as=max(math.hypot(float(r["east_as"]), float(r["north_as"]))
                                         for r in sample),
                       max_left_out_as=max(data["date_out"].values()))
        for key, v in metrics.items():
            check(abs(float(q[key])-v) < 0.000006, name + " " + key)
        print("%s | %d + %d rows | %.3f to %.3f days | %.5f arcsec/axis" %
              (name, len(old), len(new), span(old), span(sample), rms(sample)))
    print("Table arithmetic passed. Use orbit_check.py and DE440s to compute directions.")


if __name__ == "__main__":
    main()
