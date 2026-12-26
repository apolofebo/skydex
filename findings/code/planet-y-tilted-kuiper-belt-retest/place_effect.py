#!/usr/bin/env python3
"""Second check of the false tilt, without mirror twins: simulated flat belts, found where and when the real 46 were found.

python3 place_effect.py [number of belts, default 1000]
Each simulated object is found at the real place and date.  Its orbit pole is drawn from the belt, its size (80 to 400 au) and
perihelion (30 to 50 au) evenly, and it is moving in- or outwards at random.  It is then moved on to 14 May 2025 and fitted as in the
2025 paper.  First with the real distances (33 to 44 au for most), then with distances anywhere inside 100 au, as in the
simulation of Vaatainen (Zenodo 23296658), which found almost no more false alarms.  Last, with all places of discovery shifted
onto the plane: the false tilt comes from the lopsided places, north of the plane on one side of the sky and south on the other.
"""
import os, sys
import numpy as np
from tilt_test import D, FLAT, FIGURE, MAY2025, MU, X, Y, arrays, best, grid, logf, read, unit

A = [r for r in read(os.path.join(os.path.dirname(os.path.abspath(__file__)), "catalog.csv")) if r["group"] == "A"]
J0, _, P0, _ = arrays(A, None, False)
YEARS = (MAY2025 - np.array([r["found_jd"] for r in A])) / 365.25
M = np.vstack([FLAT[None], grid(2.0, 50.0)])


def kepler(m, e):
    m = (m + np.pi) % (2 * np.pi) - np.pi
    E = m + 0.85 * e * np.sign(np.sin(m))
    for _ in range(80):
        E = E - (E - e * np.sin(E) - m) / (1 - e * np.cos(E))
    return E


def found_at(r):
    a, e = r["a_au"], r["e"]
    return a * (1 - e * np.cos(kepler(r["M_deg"] * D + np.sqrt(MU / a**3) * (r["found_jd"] - r["epoch_jd"]) / 365.25, e)))


def belt(rng, dist, plane, spread, P0):
    """poles, places of May 2025 and angles moved for one simulated belt; dist None: anywhere inside 100 au"""
    n = len(A)
    a, e, E = np.empty(n), np.empty(n), np.empty(n)
    for k in range(n):
        while True:
            a[k], q = rng.uniform(80, 400), rng.uniform(30, 50)
            e[k] = 1 - q / a[k]
            if dist is None:
                E[k] = kepler(rng.uniform(0, 2 * np.pi), e[k])
                if a[k] * (1 - e[k] * np.cos(E[k])) < 100:
                    break
            elif q < dist[k]:
                c = (1 - dist[k] / a[k]) / e[k]
                time_there = dist[k] / (a[k] ** 2 * e[k] * np.sqrt(1 - c * c))    # share of the period spent per au of distance
                if rng.random() < 20 * time_there:
                    E[k] = np.arccos(c) * rng.choice([-1, 1])
                    break
    north = plane - (P0 @ plane)[:, None] * P0
    s = np.sqrt((north**2).sum(1))
    f = rng.vonmises(0, spread * s)
    J = np.cos(f)[:, None] * north / s[:, None] + np.sin(f)[:, None] * np.cross(P0, north / s[:, None])
    late = kepler(E - e * np.sin(E) + np.sqrt(MU / a**3) * YEARS, e)
    turn = [2 * np.arctan2(np.sqrt(1 + e) * np.sin(x / 2), np.sqrt(1 - e) * np.cos(x / 2)) for x in (E, late)]
    d = turn[1] - turn[0]
    return J, np.cos(d)[:, None] * P0 + np.sin(d)[:, None] * np.cross(J, P0), np.median(np.abs(np.degrees(d)))


def fit(J, P):
    L = np.max([logf(J, P, M, g).sum(0) for g in np.geomspace(3, 40, 12)], 0)
    m = M[L.argmax()]
    return np.degrees(np.arctan2(m @ X, m @ FLAT)), np.degrees(np.arctan2(m @ Y, m @ FLAT)), 2 * (L.max() - L[0])


def main():
    n, spread = int(sys.argv[1]) if len(sys.argv) > 1 else 1000, best(J0, P0, None)[1]
    real = np.array([found_at(r) for r in A])
    print("the 46 were found at %.0f au (median), 80 percent of them at %.0f to %.0f au" % tuple(np.percentile(real, [50, 10, 90])))
    on_plane = unit(P0 - (P0 @ FLAT)[:, None] * FLAT)
    for name, dist, plane, places in (("flat belt, real distances", real, FLAT, P0), ("flat belt, distances anywhere inside 100 au", None, FLAT, P0),
                                      ("belt tilted as in the paper's figure 2, real distances", real, FIGURE, P0),
                                      ("flat belt, real distances, all found on the plane", real, FLAT, on_plane)):
        rng, out = np.random.default_rng(11), []
        for _ in range(n):
            J, P, d = belt(rng, dist, plane, spread, places)
            out.append(fit(J, places) + fit(J, P) + (d,))
        o = np.array(out)
        print("%s: tilt towards the published plane %+.1f +- %.1f deg where found, %+.1f +- %.1f deg with places of May 2025 (across: %+.1f); beyond 2.74 sigma in %.3f and %.3f; moved %.0f deg (median)"
              % (name, o[:, 0].mean(), o[:, 0].std(), o[:, 3].mean(), o[:, 3].std(), o[:, 4].mean(), (o[:, 2] > 2.74**2).mean(), (o[:, 5] > 2.74**2).mean(), o[:, 6].mean()), flush=True)


if __name__ == "__main__":
    main()
