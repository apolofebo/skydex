"""Compare full-sample latitude trends and single-block omissions."""

import numpy as np
from check import records, rows


def rate(z):
    t, y, x, e, q = z.T
    return [np.polyfit(t, y, 1, w=w)[0] for w in [None, np.sqrt(e)]]


def compare():
    failed = {d for d, s, m, *rest in rows("coverage") if int(m)}
    a = {}
    stats = {}
    for d, s, mode, *values in rows("moments"):
        W, T, Y, TT, TY = map(float, values)
        stats[d, s, mode] = (W * TY - T * Y) / (W * TT - T * T)
    for d, s, r, w in rows("rates"):
        x, y = stats[d, s, "equal"], stats[d, s, "energy"]
        assert max(abs(x - float(r)), abs(y - float(w))) < 1e-7
        if d not in failed:
            a.setdefault(d, []).append((x, y))
    for threshold in (0, 0.025, 0.05):
        print(
            "Both cameras reverse with absolute rates >=",
            threshold,
            "of",
            len(a),
            "events",
        )
        print(
            [
                d
                for d, views in a.items()
                if len(views) == 2
                and all(
                    r * w < 0 and min(abs(r), abs(w)) >= threshold for r, w in views
                )
            ]
        )
    for (d, s), v in records("target").items():
        for mode, h in [("all", v), ("q=0", [row for row in v if row[-1] == 0])]:
            z = np.array(h)
            r, w = rate(z)
            print(s, mode, "unweighted, weighted", round(r, 4), round(w, 4))
            for size in [0.05, 0.1, 0.2]:
                bins = np.floor(z[:, 0] / size)
                a = np.array([rate(z[bins != b]) for b in np.unique(bins)])
                print(
                    size,
                    "s blocks, n",
                    len(a),
                    "range",
                    a.min(0).round(4),
                    a.max(0).round(4),
                )


if __name__ == "__main__":
    compare()
