"""Fit the lead stars' orbits from scratch to Gaia's raw along-scan positions.

No starting value is taken from Gaia's own orbit: the period comes from a
search between 20 and 8,000 days. Positions are one per transit, averaged from
the EPOCH_ASTROMETRY product. Velocities are not used here; lead_fits.csv
holds the full fit to positions and velocities together.

python3 position_fit.py
"""
import os

import numpy as np
import pandas as pd
from scipy.optimize import brentq, minimize

HERE = os.path.dirname(os.path.abspath(__file__))
MJUP = 9.5458e-4  # solar masses


def design(t, psi, pf, period, ecc, phase):
    m = 2 * np.pi * (t * 365.25 / period - phase)
    m = (m + np.pi) % (2 * np.pi) - np.pi
    ea = m + ecc * np.sin(m)
    for _ in range(12):
        ea -= np.clip((ea - ecc * np.sin(ea) - m) / (1 - ecc * np.cos(ea)), -1, 1)
    x, y = np.cos(ea) - ecc, np.sqrt(1 - ecc**2) * np.sin(ea)
    s, c = np.sin(psi), np.cos(psi)
    return np.c_[s, c, s * t, c * t, pf, x * c, x * s, y * c, y * s]


def fit(data, par, w):
    m = design(*data[:3], *par) * w[:, None]
    coef = np.linalg.lstsq(m, data[3] * w, rcond=None)[0]
    return ((data[3] * w - m @ coef) ** 2).sum(), coef


def solve(data, w):
    freq = np.arange(1 / 8000, 1 / 20, 0.25 / (np.ptp(data[0]) * 365.25))
    trials = [(fit(data, (1 / f, e, p), w)[0], 1 / f, e, p)
              for f in freq for e, n in ((0, 1), (0.35, 6), (0.65, 10)) for p in np.arange(n) / n]
    best = None
    for _, p0, e0, ph in sorted(trials)[:6]:
        def cost(q):
            return fit(data, (np.exp(q[0]), min(abs(q[1]), 0.93), q[2]), w)[0]
        a = np.array([np.log(p0), max(e0, 0.1), ph])
        r = minimize(cost, a, method="Nelder-Mead", options=dict(
            initial_simplex=a + np.array([[0, 0, 0], [0.02, 0, 0], [0, 0.15, 0], [0, 0, 0.08]]), maxiter=500))
        if best is None or r.fun < best[0]:
            best = (r.fun, (np.exp(r.x[0]), min(abs(r.x[1]), 0.93), r.x[2]))
    return best


def main():
    pos = pd.read_csv(os.path.join(HERE, "lead_positions.csv"))
    star = pd.read_csv(os.path.join(HERE, "lead_orbits.csv")).set_index("gaia_dr4_source_id").star_mass_msun
    for sid, q in pos.groupby("gaia_dr4_source_id", sort=False):
        data = q.iloc[:, 2:6].to_numpy().T
        err = q.error_mas.to_numpy()
        chi, par = solve(data, 1 / err)
        extra = np.median(err) * np.sqrt(max(chi / (len(err) - 12) - 1, 0))
        w = 1 / np.hypot(err, extra)
        chi, par = solve(data, w)
        _, c = fit(data, par, w)
        base = design(*data[:3], 100, 0, 0)[:, :5] * w[:, None]
        flat = ((data[3] * w - base @ np.linalg.lstsq(base, data[3] * w, rcond=None)[0]) ** 2).sum()
        a, b, f, g = c[5:]
        u, v = (a * a + b * b + f * f + g * g) / 2, a * g - b * f
        size = np.sqrt(u + np.sqrt(max(u * u - v * v, 0)))
        fm = (size / c[4]) ** 3 / (par[0] / 365.25) ** 2
        mass = brentq(lambda m: m**3 / (m + star[sid]) ** 2 - fm, 1e-6, 5) / MJUP
        print(f"{q.name.iloc[0]:30s} transits {len(err):3d}  misfit {flat:7.0f} -> {chi:4.0f}  P = {par[0]:7.1f} d  "
              f"e = {par[1]:.2f}  orbit {size:.3f} mas  companion {mass:.1f} Jupiter masses", flush=True)


if __name__ == "__main__":
    main()
