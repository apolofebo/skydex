from pathlib import Path
import numpy as np
import pandas as pd
import scipy.linalg as la
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from itertools import combinations
from scipy import stats
from collections import Counter
from functools import lru_cache

root = Path(__file__).resolve().parent
out = root / "results"
out.mkdir(exist_ok=True)
d = pd.read_csv(root / "input/Pantheon+SH0ES.dat", sep=r"\s+", dtype={"CID": str})
n = len(d)
assert n == 1701
r, t = np.radians(d.RA), np.radians(d.DEC)
pos = np.column_stack([np.cos(t) * np.cos(r), np.cos(t) * np.sin(r), np.sin(t)])


def near(rad):
    return cKDTree(pos).query_pairs(
        2 * np.sin(np.radians(rad / 3600) / 2), output_type="ndarray"
    )


def pairs(rad=5, days=5):
    i, j = near(rad).T
    time = d.PKMJD.to_numpy()
    return sorted(
        (int(a), int(b)) for a, b in zip(i, j) if abs(time[a] - time[b]) <= days
    )


def components(edges, N=n):
    A = np.zeros((N, N), bool)
    for i, j in edges:
        A[i, j] = 1
    k, lab = connected_components(A, directed=False)
    return [np.where(lab == x)[0] for x in range(k) if (lab == x).sum() > 1]


def cpairs(gs):
    return sorted(p for g in gs for p in combinations(g, 2))


def contrasts(gs):
    rows = [(i, g[0]) for g in gs for i in g[1:]]
    i, j = np.array(rows).T
    D = np.zeros((len(rows), n))
    D[np.arange(len(i)), i] = 1
    D[np.arange(len(i)), j] = -1
    return D, i, j


@lru_cache
def cov(which="STAT+SYS"):
    C = np.fromstring((root / f"input/Pantheon+SH0ES_{which}.cov").read_text(), sep=" ")
    assert C[0] == n and C.size == n * n + 1
    C = C[1:].reshape(n, n)
    assert np.isfinite(C).all() and np.abs(C - C.T).max() < 1e-7
    return (C + C.T) * 0.5


y = d.m_b_corr.to_numpy()
cal = d.IS_CALIBRATOR.to_numpy().astype(bool)


def mapping(key):
    o = np.arange(n)
    if key != "file":
        df = pd.read_csv(root / f"input/{key}.csv")
        o[df.data_row] = df.iloc[:, -1]
    assert sorted(o) == list(range(n))
    assert (d.zHD.values[o] == d.zHD.values).all()
    return o


def ordered(key, which="STAT+SYS"):
    o = mapping(key)
    return cov(which)[np.ix_(o, o)]
