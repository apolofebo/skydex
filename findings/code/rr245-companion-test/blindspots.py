"""Additional geometric windows and examples of companions hidden at both visits."""

import numpy as np, pandas as pd
from scipy.optimize import brentq
from geometry import ROOT, AS, D, T, T0, U, U0, axis, kepler, GAP, envelope


def ranges():
    rows = []
    for a, b, e, ml, mh in [
        (55, 85, 0.15, 0.6, 3.0),
        (55, 100, 0.15, 0.6, 2.0),
        (55, 85, 0.10, 0.50, 3.0),
        (59, 61, 0.18, 0.55, 5.0),
        (60, 60.5, 0.2, 0.60, 4.0),
    ]:
        z = envelope(a, b, 0.5, e, ml, mh)
        rows.append([a, b, e, ml, mh, z.lower.min(), z.upper.max()])
    return pd.DataFrame(
        rows, columns="start stop max_e mmin20 mmax20 lower upper".split()
    )


def examples():
    # Symmetric true anomalies of ±90° have E = ± arccos(e). Set the interval between
    # these passages equal to the observed emission time gap. Then align the minor axis
    # with the mean sightline. Both conjunctions can be nearly central.
    e0 = brentq(
        lambda e: np.arccos(e) - e * np.sqrt(1.0 - e * e) - np.pi * GAP / 60.0,
        0.0,
        0.95,
    )
    ex = np.cross(U0, [0.0, 0.0, 1.0])
    ex /= np.linalg.norm(ex)
    m = 1.0e20
    rows = []
    for p, e in [(GAP * 2, 0.0), (60.0, e0)]:
        a = axis(p, m)
        x, y = kepler(2 * np.pi * (T - T0.mean()) / p, e)
        xyz = a * (x[:, None] * ex + y[:, None] * U0)
        sep = np.linalg.norm(np.cross(xyz, U), axis=1) / D * AS
        rows.append([p, e, m, a, a * (1.0 - e), sep[:6].max(), sep[6:].max()])
    return pd.DataFrame(rows, columns="days e mass_kg a_km peri_km max1 max2".split())


if __name__ == "__main__":
    for name, t in [("ranges", ranges()), ("hidden", examples())]:
        print(t.to_string(index=False))
        t.to_csv(ROOT / (name + ".csv"), index=False, float_format="%.11g")
