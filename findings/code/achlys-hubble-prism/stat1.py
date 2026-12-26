from pathlib import Path
import pandas as pd, numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter, maximum_filter, shift
from scipy.optimize import least_squares

Y, X = np.mgrid[-32:33, -32:33]
R = np.hypot(X, Y)
d = pd.read_csv("exposures.csv")


def matrix(row):
    return np.array([[row.xx, row.xy], [row.yx, row.yy]])


def center(w):
    def err(z):
        x, y, s, f, b = z
        return (b + f * np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (2 * s * s)) - w)[
            R <= 3.2
        ]

    f = w[R < 2.0].max()
    x, y, s, f, b = least_squares(
        err,
        [0, 0, 0.85, f, 0],
        bounds=([-2, -2, 0.48, 0, -np.inf], [2, 2, 1.85, np.inf, np.inf]),
        loss="soft_l1",
        f_scale=f * 0.04,
    ).x
    return x, y, s, f


A = np.arange(180) * np.pi / 90
H = np.arange(0.12, 0.601, 0.01)
E, N = H[:, None] * np.sin(A), H[:, None] * np.cos(A)


def load(row):
    w = np.loadtxt("pixels/" + row.id + ".csv", delimiter=",")
    w -= np.median(w[R > 20])
    x, y, s, f = center(w)
    return w, x, y, s, f


def score(row, w, x, y):
    m = matrix(row)
    xx, yy = (np.linalg.inv(m) @ np.array([E.ravel(), N.ravel()])).reshape(2, *E.shape)
    t = gaussian_filter(w, 0.72)
    v = map_coordinates(t, [yy + y + 32, xx + x + 32], order=3)
    r = v - np.roll(v, len(A) // 2, 1)
    std = np.maximum(
        1.4826 * np.median(abs(r), axis=1), 1.4826 * np.median(abs(r[-8:])) * 0.75
    )
    return r / std[:, None], r / t[32, 32]


def merge(z):
    if len(z) == 2:
        return np.minimum(np.mean(z, axis=0), np.min(z, axis=0) + 1.5) * np.sqrt(2)
    return np.median(z, axis=0) * np.sqrt(len(z) * 2 / np.pi)


def peaks(z):
    return sorted(
        [
            (float(z[i, j]), int(i), int(j))
            for i, j in np.argwhere(
                z == maximum_filter(z, (8, 9), mode=["nearest", "wrap"])
            )
        ],
        reverse=True,
    )
