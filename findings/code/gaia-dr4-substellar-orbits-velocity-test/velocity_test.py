"""Does the star move the way Gaia's astrometric orbit says it must?

For a dark companion the astrometric orbit fixes the star's velocity curve
except for the systemic velocity and the overall sign. We fit
    v(t) = zero point (one per data set) + A * prediction(t)
and marginalise over the orbit's published covariance.
|A| = 1: the star moves as claimed. |A| = 0: it does not move.

python3 velocity_test.py            # lead stars
python3 velocity_test.py --shares   # share of real orbits by period
"""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = 2457936.875  # J2017.5 as a Julian date; Gaia's t_periastron counts from here
AU_KMS = 4.740470463533349 * 2 * np.pi
PARS = ["parallax", "sma", "w", "inc", "eccentricity", "period", "t_periastron"]
ERRS = ["parallax_error", "esma", "ew", "einc", "eccentricity_error", "period_error", "t_periastron_error"]


def draws(r, n=1000, seed=1):
    mu = r[PARS].to_numpy(float)
    s = np.nan_to_num(r[ERRS].to_numpy(float))
    corr = np.eye(7)
    for i in range(7):
        for j in range(i + 1, 7):
            corr[i, j] = corr[j, i] = r[f"c{i}{j}"]
    w, v = np.linalg.eigh(corr)
    z = np.random.default_rng(seed).standard_normal((n, 7)) @ (v * np.sqrt(np.clip(w, 0, None))).T
    x = mu + z * s
    x[0] = mu
    ok = (x[:, 4] >= 0) & (x[:, 4] < 0.97) & (x[:, 0] > 0) & (x[:, 1] > 0) & (x[:, 5] > 0)
    ok[0] = True
    return x[ok]


def predict(x, t):
    p, a, w, i, e, period, tp = [c[:, None] for c in np.atleast_2d(x).T]
    m = 2 * np.pi * ((t[None] - T0) - tp) / period
    m = (m + np.pi) % (2 * np.pi) - np.pi
    ea = m + e * np.sin(m)
    for _ in range(30):
        ea -= np.clip((ea - e * np.sin(ea) - m) / (1 - e * np.cos(ea)), -1, 1)
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(ea / 2), np.sqrt(1 - e) * np.cos(ea / 2))
    w = np.radians(w)
    k = AU_KMS * (a / p) * np.abs(np.sin(np.radians(i))) / (period / 365.25) / np.sqrt(1 - e * e)
    return k * (np.cos(nu + w) + e * np.cos(w))


def test(x, sets):
    mm = mv = vv = 0
    for t, v, s in sets:
        m = predict(x, t)
        w = 1 / s**2
        m = m - ((m * w).sum(1) / w.sum())[:, None]
        v = v - (v * w).sum() / w.sum()
        mm, mv, vv = mm + (m * m * w).sum(1), mv + (m * v * w).sum(1), vv + (v * v * w).sum()
    a, sa = mv / mm, mm**-0.5
    chi = vv - mv**2 / mm
    lw = -0.5 * (chi - chi.min()) + np.log(sa)
    p = np.exp(lw - lw.max())
    p /= p.sum()
    am = (p * np.abs(a)).sum()
    sd = np.sqrt((p * (sa**2 + (np.abs(a) - am) ** 2)).sum())
    lnb = np.logaddexp.reduce(np.r_[-0.5 * (mm - 2 * mv), -0.5 * (mm + 2 * mv)]) - np.log(2 * len(a))
    return am, sd, lnb


def shares():
    """Mixture of 'on the orbit' / 'some other motion' / 'no motion'."""
    d = pd.concat([pd.read_csv(os.path.join(HERE, f"all_orbits_{k}.csv")) for k in (1, 2)])
    d = d[d.giant == 0]
    g = np.linspace(0, 1, 101)
    f, o = np.meshgrid(g, g, indexing="ij")
    bad = f + o > 1.0001
    for name, s in (("planet candidate list", d[d.asoi == 1]), ("all below 80 Jupiter masses", d)):
        for lo, hi in ((0, 30), (30, 100), (100, 300), (300, 1000), (1000, 3000), (1600, 1900)):
            q = s[s.period_d.between(lo, hi)]
            other = np.logaddexp.reduce(q[[f"null{j}" for j in range(5)]].to_numpy(), axis=1) - np.log(5)
            with np.errstate(divide="ignore"):
                lf, lo_, ln = np.log(f), np.log(o), np.log(np.clip(1 - f - o, 0, 1))
            total = np.zeros(f.shape)
            for a, b in zip(q.lnB, other):
                total += np.logaddexp(np.logaddexp(lf + a, lo_ + b), ln)
            total[bad] = -np.inf
            p = np.exp(total - total[~bad].max())
            p /= p.sum()
            pf = p.sum(1)
            c = pf.cumsum()
            print(f"{name:30s} P {lo:5d}-{hi:<5d} n={len(q):5d}  real {g[pf.argmax()]:.2f} "
                  f"[{g[np.searchsorted(c, .16)]:.2f}, {g[np.searchsorted(c, .84)]:.2f}]")


def main():
    orb = pd.read_csv(os.path.join(HERE, "lead_orbits.csv"))
    vel = pd.read_csv(os.path.join(HERE, "lead_velocities.csv"))
    for _, r in orb.iterrows():
        q = vel[vel.gaia_dr4_source_id == r.gaia_dr4_source_id]
        sets = [(k.bjd.to_numpy(), k.rv_kms.to_numpy(), k.rv_err_kms.to_numpy()) for _, k in q.groupby("dataset")]
        a, s, b = test(draws(r), sets)
        print(f"{r['name']:32s} P={r.period:8.1f} d  visits={len(q):3d}  |A| = {a:.3f} +/- {s:.3f}  ln B = {b:.1f}")


if __name__ == "__main__":
    shares() if "--shares" in sys.argv else main()
