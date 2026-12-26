"""Fit flat LCDM and wCDM with intercept, full covariance and projected repeat test."""

import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.linalg import solve_triangular, cholesky


def fits(z, h, t, C, cut=0):
    sel = z > cut
    z, h, t = z[sel], h[sel], t[sel]
    L = cholesky(C[np.ix_(sel, sel)], lower=True)

    def white(v):
        return solve_triangular(L, v, lower=True, check_finite=False)

    u = white(np.ones(len(z)))
    x, w = np.polynomial.legendre.leggauss(48)
    r = 1 + z[:, None] * (1 + x) / 2

    def f(par, inter=False):
        m = par[0]
        dw = par[1] + 1 if len(par) > 1 else 0
        mu = 5 * np.log10(
            (1 + h) * z * 0.5 * ((m * r**3 + (1 - m) * r ** (3 * dw)) ** (-0.5) @ w)
        )
        a = white(t - mu)
        b = u @ a / (u @ u)
        a -= u * b
        return b if inter else a @ a

    out = []
    for model, x0 in [("flat LCDM", [0.31]), ("flat wCDM", [0.31, -1.0])]:
        result = minimize(
            f, x0, method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-8}
        )
        assert result.success
        k = result.x
        e = np.eye(len(k)) * 0.0001
        H = np.array(
            [
                [
                    (f(k + a + b) + f(k - a - b) - f(k - a + b) - f(k + a - b)) / (4e-8)
                    for a in e
                ]
                for b in e
            ]
        )
        cov = 2 * np.linalg.inv(H)
        out.append(
            [
                model,
                len(z),
                cut,
                len(z) - len(k) - 1,
                result.fun,
                k[0],
                cov[0, 0] ** 0.5,
                k[1] if len(k) > 1 else -1,
                cov[-1, -1] ** 0.5 if len(k) > 1 else 0,
                cov[0, 1] if len(k) > 1 else 0,
                f(k, True),
            ]
        )
    return out


def scenario(U, T, shared, z, h, t, gs):
    rec = []
    for label, scale, velocity in [
        ("release", 1, 0),
        ("documented", 0.49, 0),
        ("no_external", 0, 0),
        ("host_only", 1, 1),
        ("both", 0.49, 1),
    ]:
        C = U + (scale - 1) * T + velocity * shared
        qidx = [(i, g[0]) for g in gs for i in g[1:]]
        a, b = np.array(qidx).T
        A = C[np.ix_(a, a)] - C[np.ix_(a, b)] - C[np.ix_(b, a)] + C[np.ix_(b, b)]
        delta = t[a] - t[b]
        v = delta @ np.linalg.solve(A, delta)
        for cut in (
            [0, 0.01, 0.0233] if label in ["release", "documented", "both"] else [0]
        ):
            for row in fits(z, h, t, C, cut):
                rec.append([label, scale, velocity, v] + row)
                print(label, np.round([v, *row[1:]], 6), flush=True)
    return pd.DataFrame(
        rec,
        columns="choice vweight host_fraction full_repeat_chi2 model n cut df chi2 Om Om_se w w_se Om_w_cov intercept".split(),
    )


def hostvector(hd, gs):
    # Replace independent per-observation MUERR_VPEC noise by a common response, leaving all diagonals fixed.
    B = np.zeros((len(hd), len(hd)))
    r = hd.MUERR_VPEC.values
    for g in gs:
        v = np.outer(r[g], r[g])
        np.fill_diagonal(v, 0)
        B[np.ix_(g, g)] = v
    return B
