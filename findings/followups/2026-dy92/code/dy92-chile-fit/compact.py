"""Keep rounded response maps and registered detector patches as ordinary numeric tables."""

import numpy as np, pandas as pd
from pathlib import Path


def crop(a, k):
    m = len(a) // 2
    assert k <= m
    return a[m - k : m + k + 1, m - k : m + k + 1]


def block(z, path, k, names, scale=1000):
    pd.DataFrame({n: np.rint(crop(z[n], k).ravel() * scale).astype(int) for n in names}).to_csv(
        path + ".csv", index=False
    )


def save():
    z = np.load("cache/maps.npz")
    idx = [i for i in range(17) if i != 4]
    for i in range(4):
        block(z, f"g{i}", 48, [f"sub{j}" for j in idx[i * 4 : i * 4 + 4]])
    block(z, "kernels", 16, [f"subps{j}" for j in idx], 100000)
    block(z, "direct", 16, [f"direct{j}" for j in range(17)])
    block(z, "direct_psf", 16, [f"directps{j}" for j in range(17)], 100000)
    for i in (17, 22, 25):
        names = [n + str(i) for n in ["sub", "direct", "subps", "directps"]]
        block(z, f"joint{i}", 24 if i == 25 else 48, names, 10000)
    for i in range(3):
        block(z, "raw" + str(i), 24, [f"raw{j}" for j in range(i * 10, min(i * 10 + 10, 29))], 100)
    block(z, "frames22", 24, [f"{m}m{j}" for j in range(22, 29) for m in ["dir", "dif"]])


def read():
    z = {}
    for pattern, scale in [
        ("g{}", 1000),
        ("raw{}", 100),
        ("kernels", 100000),
        ("direct", 1000),
        ("direct_psf", 100000),
        ("joint17", 10000),
        ("joint22", 10000),
        ("joint25", 10000),
        ("frames22", 1000),
    ]:
        for p in range(4 if pattern == "g{}" else 3 if pattern == "raw{}" else 1):
            x = pd.read_csv(pattern.format(p) + ".csv")
            k = round(np.sqrt(len(x)))
            z.update({n: x[n].values.reshape(k, k) / scale for n in x.columns})
    return z


if __name__ == "__main__":
    save()
