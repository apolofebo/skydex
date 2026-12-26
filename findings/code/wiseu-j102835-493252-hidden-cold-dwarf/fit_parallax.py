"""Straight-line motion plus parallax from the 29 measured places in parallax_positions.csv. Needs numpy only.
Usage: python3 fit_parallax.py [scale]   scale = factor on the WISE errors (default 1.45, from 60 known T7 to Y dwarfs measured the same way)
Places are in arcsec from Gaia DR3 5364167763323051520 (157.148082 -49.547755), WISE and DECam tied to Gaia stars in the same images.
SPHEREx may be shifted by a constant (a catalogued source 8 arcsec north blends with the object), so it gets its own offset with a loose limit (0.1 east, 0.4 north)."""
import csv, os, sys
import numpy as np
scale = float(sys.argv[1]) if len(sys.argv) > 1 else 1.45
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parallax_positions.csv"))))
def fit(use):
    A, y, w = [], [], []          # unknowns: east0, north0, mu_east, mu_north, parallax, SPHEREx offsets east and north
    for r in rows:
        if r["telescope"] not in use: continue
        t = float(r["year"]) - 2018.0; s = scale if r["telescope"] == "WISE" else 1.0; sx = float(r["telescope"] == "SPHEREx")
        A.append([1, 0, t, 0, float(r["parallax_factor_east"]), sx, 0]); y.append(float(r["east_arcsec"])); w.append(1 / (s * float(r["east_err"])))
        A.append([0, 1, 0, t, float(r["parallax_factor_north"]), 0, sx]); y.append(float(r["north_arcsec"])); w.append(1 / (s * float(r["north_err"])))
    A.append([0, 0, 0, 0, 0, 1, 0]); y.append(0); w.append(1 / 0.10)
    A.append([0, 0, 0, 0, 0, 0, 1]); y.append(0); w.append(1 / 0.40)
    A, y, w = np.array(A, float), np.array(y), np.array(w)
    C = np.linalg.inv((A * w[:, None] ** 2).T @ A); x = C @ (A * w[:, None] ** 2).T @ y
    return x, np.sqrt(np.diag(C)), float((((y - A @ x) * w) ** 2).sum()), len(y) - 7
for use in (["WISE"], ["WISE", "SPHEREx"], ["WISE", "DECam"], ["WISE", "DECam", "SPHEREx"]):
    x, e, c, d = fit(use)
    print("%-22s parallax %.3f +- %.3f arcsec   motion east %.3f +- %.3f, north %.3f +- %.3f arcsec a year   chi2 %.0f for %d" % (" + ".join(use), x[4], e[4], x[2], e[2], x[3], e[3], c, d))
