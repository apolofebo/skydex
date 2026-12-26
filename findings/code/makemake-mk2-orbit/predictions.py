from orbit import *
from horizon import horizons

import os


def vecs():
    path = "view.csv"
    if not os.path.exists(path):
        ts = np.arange(55927.0, 62001.0, 10.0)
        r = []
        for j in range(0, len(ts), 35):
            r.append(horizons(ts[j : j + 35], "500@399"))
        a = np.concatenate(r)
        pd.DataFrame(dict(mjd=ts, x=a[:, 0], y=a[:, 1], z=a[:, 2])).to_csv(
            path, index=False
        )


if __name__ == "__main__":
    vecs()
