"""An illustrative, unobserved geocentric cadence to test two blind spots."""

import numpy as np, pandas as pd
from itertools import combinations
from geometry import ROOT, AS, AU, C, DAY, axis, projection, kepler


def cadence():
    f = pd.read_csv(ROOT / "future.csv").iloc[[0, 7, 14, 21]].copy()
    v = f[["x", "y", "z"]].values
    s = f[["sx", "sy", "sz"]].values
    d = np.linalg.norm(v, axis=1)
    u = v / d[:, None]
    u0 = u.mean(axis=0)
    u0 /= np.linalg.norm(u0)
    separation = np.rad2deg(np.arccos((u * s).sum(axis=1) / np.linalg.norm(s, axis=1)))
    t = f.mjd.to_numpy() - d * AU / C / DAY
    return (
        t - t.mean(),
        d * AU,
        np.linalg.norm(u - u0, axis=1).max() + 0.0001,
        separation,
    )


def sweep(p_start, p_stop, elimit, mlo=1.0, mhi=2.0, step=0.1):
    t, d, los, elongation = cadence()
    lo = d.min() - 5e5
    hi = d.max() + 5e5
    n = 768
    phase = 2 * np.pi * np.arange(n)[None, :] / n
    p0 = np.arange(p_start, p_stop, step)
    p1 = p0 + step
    pc = p0 + step / 2
    M = phase[None, :, :] + 2 * np.pi * t[:, None, None] / pc[None, :, None]
    rows = []
    for e0 in np.arange(0, elimit - 0.00001, 0.01):
        e1 = e0 + 0.01
        x, y = kepler(M, e0 + 0.005)
        # The largest of the six two-visit bounds is itself a lower bound.
        pairs = [
            projection(x[i], y[i], x[j], y[j]) for i, j in combinations(range(4), 2)
        ]
        best = np.min(np.maximum.reduce(pairs), axis=1)
        speed = np.sqrt((1.0 + e1) / (1.0 - e1))
        err_M = speed * (
            np.pi / n
            + 2 * np.pi * np.max(abs(t)) * (1 / p0 - 1 / pc)
            + 2 * np.pi * 0.06 / p0
        )
        err_E = 0.005 * (1 / (1 - e1) + 1 / np.sqrt(1 - e1**2))
        safe = np.maximum(0, best - err_M - err_E - (1 + e1) * los - 1.0e-9)
        rmax = axis(p1, mhi * 1e20) * (1 + e1)
        rmin = axis(p0, mlo * 1e20) * safe
        lower = AS * rmin * lo / (hi + rmax) ** 2
        upper = AS * np.arcsin(rmax * hi / (lo - rmax) ** 2)
        rows.append(
            [
                p_start,
                p_stop,
                e0,
                e1,
                mlo,
                mhi,
                lower.min(),
                upper.max(),
                p0[lower.argmin()],
            ]
        )
    return pd.DataFrame(
        rows,
        columns="pmin pmax emin emax massmin20 massmax20 lower upper weakestP".split(),
    )


def future():
    return pd.concat([sweep(27, 30, 0.10), sweep(55, 65, 0.45)], ignore_index=True)


if __name__ == "__main__":
    print(cadence())
    table = future()
    print(table.groupby("pmin").agg({"lower": "min", "upper": "max"}))
    print(table.nsmallest(3, "lower"))
    table.to_csv(ROOT / "proposed.csv", index=False, float_format="%.10g")
