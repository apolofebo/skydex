"""Conservative two-epoch bound for projected separation, allowing changing sight lines."""

import numpy as np, pandas as pd
from scene import ROOT, M, H, V

G = 6.67430e-20  # km^3 kg^-1 s^-2
AU = 149597870.7
C = 299792.458
DAY = 86400.0
AS = 180 * 3600 / np.pi
D = np.linalg.norm(V, axis=1) * AU
# Emission times and first/second epoch centers.
T = H.mjd.to_numpy() - D / C / DAY
T0 = T.reshape(2, 6).mean(axis=1)
GAP = T0[1] - T0[0]
U = V / np.linalg.norm(V, axis=1)[:, None]
U0 = U.mean(0)
U0 /= np.linalg.norm(U0)
# Padded maxima to allow exposure duration, HST motion and small ephemeris offsets.
TOL = np.max(abs(T.reshape(2, 6) - T0[:, None])) + 0.003
LOS = np.max(np.linalg.norm(U - U0, axis=1)) + 0.00002
DMIN, DMAX = D.min() - 1e5, D.max() + 1e5


def axis(period, mass):
    return (G * mass * (period * DAY / (2 * np.pi)) ** 2) ** (1 / 3)


def kepler(m, e):
    E = m.copy()
    for j in range(7):
        E -= (E - e * np.sin(E) - m) / (1 - e * np.cos(E))
    assert np.max(abs(E - e * np.sin(E) - m)) < 1.0e-10
    return np.cos(E) - e, np.sqrt(1.0 - e**2) * np.sin(E)


def projection(a, b, c, d):
    # Minimize max(|r1 x n|, |r2 x n|) over all viewing directions n.
    return abs(a * d - b * c) / np.maximum(
        np.hypot(a + c, b + d), np.hypot(a - c, b - d)
    )


def minimum(P, e, count=512):
    # Reflection about the apsidal line with time reversal makes [0,pi] sufficient.
    center = np.linspace(0, np.pi, count + 1)[None, :]
    delta = np.pi * GAP / np.atleast_1d(P)[:, None]
    a, b = kepler(center - delta, e)
    c, d = kepler(center + delta, e)
    return np.min(projection(a, b, c, d), axis=1)


def bounds(p0, p1, elo, ehi, mlo, mhi, n=512):
    # Work in unit semimajor axes. The minimax is Lipschitz in the two positions.
    middle = (p0 + p1) / 2
    e = (elo + ehi) / 2
    sampled = minimum(middle, e, n)
    speed = np.sqrt((1 + ehi) / (1 - ehi))
    dE = 1 / (1 - ehi) + 1 / np.sqrt(1 - ehi**2)
    err_e = dE * (ehi - elo) / 2
    err_phase = speed * np.pi / (2 * n)
    err_P = speed * np.pi * GAP * (1 / p0 - 1 / middle)
    err_time = speed * 2 * np.pi * TOL / p0
    err_los = (1 + ehi) * LOS
    safe = np.maximum(
        0, sampled - err_e - err_phase - err_P - err_time - err_los - 1.0e-9
    )
    max_r = (1 + ehi) * axis(p1, mhi)
    min_r = safe * axis(p0, mlo)
    # Conservative differential angular bounds, allowing either body anywhere along the radius.
    lower = AS * min_r * DMIN / (DMAX + max_r) ** 2
    upper = AS * np.arcsin(max_r * DMAX / (DMIN - max_r) ** 2)
    return lower, upper, sampled


def envelope(start=55, stop=85, step=0.5, ec=0.15, emin=0.60, emax=3.0):
    p = np.arange(start, stop, step)
    z = np.linspace(0, ec, 16)
    blocks = []
    for x, y in zip(z, z[1:]):
        lo, hi, mid = bounds(p, p + step, x, y, emin * 1e20, emax * 1e20)
        blocks.append(
            pd.DataFrame(
                dict(
                    day0=p, day1=p + step, e0=x, e1=y, grid_unit=mid, lower=lo, upper=hi
                )
            )
        )
    return pd.concat(blocks, ignore_index=True)


def display():
    P = np.arange(15.0, 120.01, 0.25)
    t = pd.DataFrame(dict(period=P))
    for eccentricity in (0.0, 0.15, 0.30, 0.45):
        projected = minimum(P, eccentricity, 1024)
        t[f"e{eccentricity:.2f}"] = projected * axis(P, 1e20) / np.mean(D) * AS
    return t


def report(z):
    print(
        "days between visits, padded visit half-width (d), sight-line change (rad)",
        GAP,
        TOL,
        LOS,
    )
    print("min lower, max upper (arcsec)", z.lower.min(), z.upper.max())
    print("min cell", z.iloc[z.lower.argmin()].round(6).to_dict())
    print(
        "60d circular axis km and projected reference limits at 1e20 kg",
        axis(60, 1e20),
        minimum(60, 0.0) * axis(60, 1e20) * AS / np.mean(D),
        axis(60, 1e20) * AS / np.mean(D),
    )


if __name__ == "__main__":
    z = envelope()
    report(z)
    z.to_csv(ROOT / "limits.csv", index=False, float_format="%.10g")
    display().to_csv(ROOT / "examples.csv", index=False, float_format="%.10g")
