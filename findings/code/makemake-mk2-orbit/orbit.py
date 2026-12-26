"""Joint orbit fit for MK2."""

import numpy as np, pandas as pd
from scipy.optimize import least_squares

AU = 149597870.7
MAS = 206264806.24709636


def read():
    obs = pd.read_csv("peaks.csv")
    hits = obs.query("score>=5 and split<0.7")
    return pd.read_csv("vectors48.csv").merge(
        hits, how="left", on="visit", suffixes=("", "_px")
    )


def proj(v):
    r = np.linalg.norm(v, axis=1)
    z = v / r[:, None]
    x = np.cross([0.0, 0.0, 1.0], z)
    x = x / np.linalg.norm(x, axis=1)[:, None]
    y = np.cross(z, x)
    return np.stack([x, y, z], axis=1), r


obs = read()
M, d = proj(obs[["x", "y", "z"]].values)
base = M[3].copy()
G = M[:, :2] @ base.T
t = obs.mjd.values - d * (499.0047838 / 86400.0)
epoch = 58184.5


def orbit(w, dates=t, rot=G, dist=d):
    per, a, theta, cosi, lam = w[:5]
    k, h = w[5:] if len(w) > 5 else [0.0, 0.0]
    l = lam + 2 * np.pi * (dates - epoch) / per
    b = 1 / (1 + np.sqrt(1 - h * h - k * k))
    F = l.copy()
    for _ in range(6):
        F -= (F + h * np.cos(F) - k * np.sin(F) - l) / (
            1 - h * np.sin(F) - k * np.cos(F)
        )
    x = (1 - b * h * h) * np.cos(F) + b * k * h * np.sin(F) - k
    y = (1 - b * k * k) * np.sin(F) + b * k * h * np.cos(F) - h
    P = np.array([np.cos(theta), np.sin(theta), 0])
    Q = np.array(
        [-np.sin(theta) * cosi, np.cos(theta) * cosi, np.sqrt(1 - cosi * cosi)]
    )
    pos = a * (x[:, None] * P + y[:, None] * Q)
    return np.einsum("ijk,ik->ij", rot, pos) * MAS / (dist[:, None] * AU)


def fit(w, off, unc):
    msk = np.isfinite(unc)

    def fun(v):
        return ((orbit(v)[msk] - off[msk]) / unc[msk, None]).ravel()

    low = np.array([15, 1e4, -20, -0.6, -20, -0.35, -0.35])[: len(w)]
    high = np.array([21, 4e4, 20, 0.6, 20, 0.35, 0.35])[: len(w)]
    return least_squares(
        fun, w, bounds=(low, high), xtol=1e-12, ftol=1e-11, x_scale="jac"
    )


def describe(f):
    x = f.x.copy()
    x[2] = x[2] % (2 * np.pi)
    x[4] = x[4] % (2 * np.pi)
    sig = np.sqrt(np.diag(np.linalg.inv(f.jac.T @ f.jac)))
    return (
        "chi2 %.2f " % (2 * f.cost)
        + np.array2string(x, precision=6)
        + " +/- "
        + np.array2string(sig, precision=4)
    )


def seeds(per=18.023, e=False):
    return [
        [per, 22250, 1.32 + r, -0.115, -0.15 + r] + ([0.0, 0.0] if e else [])
        for r in [0.0, np.pi]
    ]


offset = obs[["east", "north"]].values
u = np.where(np.isfinite(offset[:, 0]), np.where(obs.mjd < 60000, 9.0, 5.0), np.nan)
if __name__ == "__main__":
    for e in [False, True]:
        for w in seeds(e=e):
            f = fit(w, offset, u)
            print(describe(f))
            print(np.round(orbit(f.x) - offset, 1).T)
