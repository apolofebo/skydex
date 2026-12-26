import numpy as np
import pandas as pd


from scipy.stats import spearmanr, rankdata


def permutation(x, y, seed=57213):
    def z(a):
        r = rankdata(a)
        r -= r.mean()
        return r / np.linalg.norm(r)

    x, y = z(x), z(y)
    r = x @ y
    rng = np.random.default_rng(seed)
    k = sum(
        (
            rng.permuted(np.repeat(y[None, :], 1000, axis=0), axis=1) @ x >= r - 1e-12
        ).sum()
        for i in range(100)
    )
    return r, (1 + k) / 100001
