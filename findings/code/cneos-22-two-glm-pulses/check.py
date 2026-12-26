"""Offline diagnostic. Only standard Python. All times are relative to each tabulated JPL second."""

import collections
import csv
import itertools
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = "2022-07-28"


def rows(s):
    with (HERE / (s + ".csv")).open(newline="") as f:
        return list(csv.reader(f))[1:]


def records(s):
    out = collections.defaultdict(list)
    for d, sat, *v in rows(s):
        out[d, sat].append(tuple(map(float, v)))
    return out


def split(a, lo=0.2, hi=0.4, maxlon=0.15):
    out = []
    for t, grp in itertools.groupby(a, key=lambda z: z[0]):
        for x, y in itertools.combinations([g for g in grp if g[4] == 0], 2):
            if lo <= abs(x[1] - y[1]) <= hi and abs(x[2] - y[2]) <= maxlon:
                out.append(t)
                break
    return out


def count(a, b, shift=0, tol=0.002):
    return sum(any(abs(t - u - shift) <= tol for u in b) for t in a)


def stats(out):
    sites = collections.defaultdict(dict)
    for d, s, n, m, q in rows("coverage"):
        sites[d][s] = [int(n), int(m), int(q)]
    for lo, hi in ((0.2, 0.4), (0.15, 0.45), (0.25, 0.35)):
        print("Latitude band", lo, hi)
        days = []
        for date, z in sites.items():
            if len(z) != 2 or any(x[0] for x in z.values()):
                continue
            e, w = sorted(z, key=lambda k: k not in ("G16", "G19"))
            a, b = (split(out[date, s], lo, hi) for s in (e, w))
            same = count(a, b)
            null = [count(a, b, i * 0.1) for i in range(-10, 11) if i]
            if same or date == D or (lo == 0.2 and (a or b)):
                print(
                    date, e, len(a), w, len(b), "coincident", same, "lag max", max(null)
                )
            days.append([date, len(a), len(b), same, max(null)])
        print(
            "Other events",
            len(days) - 1,
            "with any coincidence",
            sum(1 for d, _, _, n, _ in days if d != D and n),
        )


def side(a, cut=-5.75):
    return [v for v in a if v[1] <= cut], [v for v in a if v[1] > cut]


def target(out):
    for s in ["G16", "G17"]:
        arr = out[D, s]
        print(s, len(arr), "groups")
        for cut in [-5.75, -5.80, -5.70]:
            if cut == -5.75:
                # South band excludes an isolated G16 group in the gap.
                p = [z for z in arr if z[1] < -5.8]
                q = [z for z in arr if z[1] > cut]
            else:
                p, q = side(arr, cut)
            print(
                "cut",
                cut,
                "south/north",
                len(p),
                len(q),
                "north energy fraction",
                round(sum(z[3] for z in q) / sum(z[3] for z in arr), 5),
            )
            tail = [z for z in q if z[0] > p[-1][0]]
            times = {z[0] for z in p} & {z[0] for z in q}
            sep = [abs(x[1] - y[1]) for x in p for y in q if x[0] == y[0]]
            print("both", len(times), "median dlat", round(statistics.median(sep), 4))
            print("tail", len(tail), tail[0][0], tail[-1][0], "south end", p[-1][0])
            if cut == -5.75:
                for use in (p, arr):
                    first, last = use[0], use[-1]
                    print(
                        "projected northward endpoint change, km",
                        round((last[1] - first[1]) * 110.59, 2),
                    )
                vals = split(arr)
                print(
                    "quality-zero matches to other sensor",
                    [
                        round(t, 5)
                        for t in vals
                        if any(
                            abs(t - u) <= 0.002
                            for u in split(out[D, "G17" if s == "G16" else "G16"])
                        )
                    ],
                )


if __name__ == "__main__":
    a = records("controls")
    a.update(records("target"))
    target(a)
    stats(a)


def verify(out):
    for s, _, _, m, n, first, last in rows("attachments"):
        arr = out[D, s]
        assert int(m) == int(n) == len(arr)
        assert [int(1000 * z[0]) for z in (arr[0], arr[-1])] == [int(first), int(last)]
        p = records("pixels")[D, s]
        print(s, "events", len(p), "group IDs", len({x[-1] for x in p}))
        assert len({x[-1] for x in p}) == len(arr)
        for cut in (-5.75,):
            a = [x for x in arr if x[1] < -5.8 and x[4] == 0]
            b = [x for x in arr if x[1] > cut and x[4] == 0]
            print(
                "quality-zero south/north",
                len(a),
                len(b),
                "energy fraction",
                round(sum(z[3] for z in b) / sum(z[3] for z in arr if z[4] == 0), 5),
            )
            for v in [arr, a, [z for z in arr if z[4] == 0]]:
                print("endpoint delta deg", round(v[-1][1] - v[0][1], 5))
    for threshold in (0.01, 0.015, 0.02):
        cases = collections.defaultdict(list)
        for day, s, side, limit, n, a, b in rows("trim"):
            if threshold == float(limit):
                a, b = float(a), float(b)
                cases[day, side].append(a * b < 0 and min(abs(a), abs(b)) >= 0.05)
        print(
            "Both cameras reverse at",
            threshold,
            "among",
            len({d for (d, k), v in cases.items() if len(v) == 2}),
            "complete events",
            [(d, k) for (d, k), v in cases.items() if len(v) == 2 and all(v)],
        )


if __name__ == "__main__":
    verify(a)
