"""Conditional residuals for the 206 unchanged rows under a local flat LCDM model."""

import numpy as np
import pandas as pd


def run(cache, out):
    h = pd.read_csv(
        cache / "Unite_COSMO_HD.txt", comment="#", sep=r"\s+", dtype={"CID": str}
    )
    u = pd.read_csv(out / "events.csv", dtype={"CID": str})
    assert np.all(u.CID == h.CID)
    t = np.where((u.zHD > 0.2) & (u.LENSDMU == 0))[0]
    z = u.zHD.values
    with np.load(cache / "Unite_COSMO_covtot_inv_000.npz") as data:
        n = int(data[data.files[0]].item())
        assert n == len(u) == 2884
        W = np.zeros((n, n))
        i, j = np.triu_indices(n)
        W[i, j] = W[j, i] = data[data.files[1]]
    x, w = np.polynomial.legendre.leggauss(32)
    g = (1 + z[:, None] * (1 + x) / 2) ** 3 - 1
    scale = (1 + h.zHEL.values) * z * 0.5
    mu = lambda p: 5 * np.log10(scale * ((1 + p * g) ** (-0.5) @ w))
    rows = []
    for p in [0.31, 0.29, 0.33]:
        residual = h.MU.values - mu(p)
        X = np.column_stack([np.ones(n), (mu(p + 1e-5) - mu(p - 1e-5)) / 2e-5])
        WX = W @ X
        # Precision after marginalizing over both columns with a flat prior.
        P = W[t] - WX[t] @ np.linalg.solve(X.T @ WX, WX.T)
        V = np.linalg.inv(P[:, t])
        error = V @ (P @ residual)
        # Verify independently by fitting only the complementary 2,678
        # entries and propagating the two parameter errors to the held group.
        if p == 0.31:
            o = np.setdiff1d(np.arange(n), t)
            B = np.linalg.inv(W[np.ix_(t, t)])
            K = -B @ W[np.ix_(t, o)]
            Y = X[t] - K @ X[o]
            weighted = W[np.ix_(o, o)] @ X[o] + W[np.ix_(o, t)] @ (K @ X[o])
            H = np.linalg.inv(X[o].T @ weighted)
            beta = H @ (weighted.T @ residual[o])
            np.testing.assert_allclose(
                error, residual[t] - K @ residual[o] - Y @ beta, atol=1e-9
            )
            np.testing.assert_allclose(V, B + Y @ H @ Y.T, atol=1e-10)
        # Each whitened component has variance 1 + f * eigenvalue for
        # a fractional restoration f of the nominal lensing variance.
        L = np.linalg.cholesky((V + V.T) / 2)
        M = np.linalg.solve(L, np.diag(0.055 * z[t]))
        eigen, Q = np.linalg.eigh(M @ M.T)
        amp = Q.T @ np.linalg.solve(L, error)
        rows.append(
            pd.DataFrame(
                {"linearization": p, "eigenvalue": eigen, "squared_residual": amp**2}
            )
        )
    pd.concat(rows, ignore_index=True).to_csv(
        out / "prediction.csv", index=False, float_format="%.12g"
    )
