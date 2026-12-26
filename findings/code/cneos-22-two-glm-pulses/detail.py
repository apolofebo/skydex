"""After running extract.py, use the same cache to calculate detector and tail controls."""

import csv
import datetime
import json
import re
import sys
from pathlib import Path

import numpy as np
from check import HERE, D
from reader import readfile


def measure(cache, out):
    from rates import rate

    points = []
    all_events = []
    rates = []
    moments = []
    for state, ident, views in json.loads((HERE / "pairs.json").read_text()):
        t0, lat, lon = state[:3]
        day = state[-1][:10]
        for sat, duration, files in views:
            a = []
            ok = True
            for ref in files:
                m = re.search(r"OR_GLM.*?_G\d+_s(\d{13}).*?\.nc", ref)
                p = cache / m.group()
                if not p.exists():
                    ok = False
                    continue
                start = (
                    datetime.datetime.strptime(m[1], "%Y%j%H%M%S")
                    .replace(tzinfo=datetime.timezone.utc)
                    .timestamp()
                )

                def selection(t, y, x, e, *extra):
                    sec = t + (start - t0)
                    g = (
                        (np.abs(x - lon) < 3)
                        & (np.abs(y - lat) < 3)
                        & (np.abs(sec) <= 4)
                    )
                    return np.column_stack(
                        [z[g] for z in (sec, y, x, e * 1e15, *extra)]
                    )

                a.extend(selection(*readfile(p)))
                if day == D:
                    b = selection(
                        *readfile(
                            p,
                            (
                                "event_time_offset",
                                "event_lat",
                                "event_lon",
                                "event_energy",
                                "event_parent_group_id",
                            ),
                        )
                    )
                    for t, y, x, e, g in b:
                        points.append(
                            [
                                day,
                                sat,
                                round(t, 7),
                                round(y, 7),
                                round(x, 7),
                                round(e, 6),
                                int(g),
                            ]
                        )
            if not ok or len(a) < 2:
                continue
            z = np.array(sorted(a, key=lambda r: r[0]))
            raw = z[-1, 1] - z[0, 1]
            rates.append([day, sat, *np.round(rate(z), 8)])
            t, y, _, E, _ = z.T
            for mode, w in [("equal", np.ones_like(t)), ("energy", E)]:
                moments.append(
                    [day, sat, mode, w.sum(), w @ t, w @ y, w @ (t * t), w @ (t * y)]
                )
            for tail in ("north", "south"):
                idx = np.argsort(
                    z[:, 1] * (1 if tail == "south" else -1), kind="stable"
                )
                cum = np.cumsum(z[idx, 3]) / z[:, 3].sum()
                for threshold in (0.01, 0.015, 0.02):
                    n = np.sum(cum <= threshold)
                    use = z[np.sort(idx[n:])]
                    dy = use[-1, 1] - use[0, 1]
                    all_events.append(
                        [day, sat, tail, threshold, n, round(raw, 7), round(dy, 7)]
                    )
    for name, head, data in [
        (
            "moments",
            "day,satellite,weight,sum_w,sum_wt,sum_wy,sum_wtt,sum_wty",
            moments,
        ),
        ("rates", "day,satellite,ols_deg_s,energy_weighted_deg_s", rates),
        (
            "pixels",
            "day,satellite,time_since_jpl_s,lat_deg,lon_deg,energy_fJ,parent_group",
            points,
        ),
        (
            "trim",
            "day,satellite,tail,budget,n_dropped,raw_delta_deg,trimmed_delta_deg",
            all_events,
        ),
    ]:
        with (out / (name + ".csv")).open("w") as f:
            w = csv.writer(f)
            w.writerow(head.split(","))
            w.writerows(data)
        print(name, len(data))


if __name__ == "__main__":
    measure(*map(Path, sys.argv[1:3]))
