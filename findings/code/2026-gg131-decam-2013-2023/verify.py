"""Recompute residuals and nightly means from astrometry.csv. Python 3.9+, standard library only."""
import csv
import math
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).with_name("astrometry.csv"), encoding="utf-8")))
nights = {}
for r in rows:
    ra, dec, pra, pdec = (float(r[k]) for k in ("ra_deg", "dec_deg", "pred_ra_deg", "pred_dec_deg"))
    east = (ra - pra) * 3600 * math.cos(math.radians(pdec))
    north = (dec - pdec) * 3600
    assert abs(east - float(r["ext_east"])) < 0.003 and abs(north - float(r["ext_north"])) < 0.003, r["exposure"]
    nights.setdefault(r["utc_mid"][:10], []).append((east, north, float(r["sig_east"]), float(r["sig_north"])))
for day, v in nights.items():
    we, wn = sum(q[2] ** -2 for q in v), sum(q[3] ** -2 for q in v)
    e, n = sum(q[0] / q[2] ** 2 for q in v) / we, sum(q[1] / q[3] ** 2 for q in v) / wn
    print(f"{day}  {len(v)} exposures  measured minus predicted: E {e:+.3f} N {n:+.3f} arcsec  (measurement sigma {we ** -.5:.3f}, {wn ** -.5:.3f})")
    assert math.hypot(e, n) < 0.35
print("OK")
