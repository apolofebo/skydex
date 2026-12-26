import os

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np
from scipy import linalg as la, optimize as opt
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent
C = 299792.458
R = 147.05
N = 26
x = np.cos((np.arange(N) + 0.5) * np.pi / N)
s = (x + 1) * 0.31
z = s / (1 - s)
V = np.polynomial.chebyshev.chebvander(x, N - 1)
nodes, w = np.polynomial.legendre.leggauss(36)
g = (nodes + 1) * 0.5
w = w * 0.5


def data(folder):
    d = pd.read_csv(
        folder / "desi_gaussian_bao_ALL_GCcomb_mean.txt",
        comment="#",
        sep=r"\s+",
        names=["z", "value", "type"],
    )
    q = np.loadtxt(folder / "desi_gaussian_bao_ALL_GCcomb_cov.txt")
    return d, la.inv(la.cholesky(q, lower=True))


def shape(t, p):
    return np.polynomial.chebyshev.chebval(
        2 * t / 0.7 - 1, np.r_[1 - (-1.0) ** np.arange(1, len(p) + 1) @ p, p]
    )


def dist(z, p):
    zz = z[:, None] * g
    e = shape(zz / (1 + zz), p)
    return (1 / np.maximum(e, 0.01)) @ w


def solve(B, A, k=4, hfix=None, pini=None):
    d, D = A
    bz = d.z.to_numpy()
    zall = np.r_[z, bz]
    btype = d.type.to_numpy()
    obs = d.value.to_numpy()
    fine = np.linspace(0, 0.7, 140)
    cheb = np.polynomial.chebyshev.chebvander(fine / 0.35 - 1, k)[:, 1:] - (
        -1.0
    ) ** np.arange(1, k + 1)
    p0 = (
        la.lstsq(cheb, np.sqrt(0.3 / (1 - fine) ** 3 + 0.7) - 1)[0]
        if pini is None
        else pini
    )

    def model(a):
        p = a[1:]
        zz = dist(zall, p)
        sn = B @ np.r_[1, -5 * np.log10(zz[:N])]
        dm = zz[N:] * bz
        dh = 1 / np.maximum(shape(bz / (1 + bz), p), 0.01)
        pred = np.where(
            btype == "DM_over_rs",
            dm,
            np.where(btype == "DH_over_rs", dh, (dm**2 * dh * bz) ** (1 / 3)),
        )
        bao = D @ (pred * C / (a[0] * R) - obs)
        e = 1 + cheb @ p
        wall = np.maximum(0.01 - e, 0) + np.maximum(e - 2 - 7 * fine, 0)
        prior = np.array([(a[0] * R / hfix - R) / 0.3]) if hfix else np.empty(0)
        return np.r_[sn, bao, prior, wall * 1e4]

    r = opt.least_squares(model, np.r_[69.0, p0], ftol=1e-13, gtol=1e-10)
    assert r.success and max(abs(r.fun[-len(fine) :])) == 0
    H = r.x[0]
    u = la.inv(r.jac.T @ r.jac)
    return (
        H,
        np.sqrt(u[0, 0] + (H * 0.3 / R) ** 2),
        r.fun @ r.fun,
        r.x[1:],
        r.fun,
        r.jac,
    )


def compress(d, S, ids):
    t = d.zHD.to_numpy()
    f = d.MU.to_numpy() - 5 * np.log10((1 + d.zHEL.to_numpy()) * t)
    X = np.polynomial.chebyshev.chebvander(t / (1 + t) / 0.31 - 1, N - 1) @ la.inv(V)
    G = pd.get_dummies(ids).to_numpy(float) if np.ndim(ids) == 1 else ids
    L = la.cholesky(S, lower=True)
    Z = la.solve_triangular(L, np.column_stack([G, f, X]), lower=True)
    return la.qr(Z, mode="r")[0][G.shape[1] : Z.shape[1], G.shape[1] :]
