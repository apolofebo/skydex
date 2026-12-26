"""Match the orbit input table against the two archived MPC responses."""

import json
from pathlib import Path
import numpy as np
from datetime import date


def check(q):
    for name, number in [("2014HV209", "54691807"), ("2019GP207", "54679555")]:
        rows = []
        for line in Path(name + ".mpc.txt").read_text().splitlines():
            y, m, d = line[15:32].split()
            t = (date(int(y), int(m), 1) - date(1858, 11, 17)).days + float(d) - 1
            ra = (
                float(line[32:34]) + float(line[35:37]) / 60 + float(line[38:44]) / 3600
            )
            dec = (
                float(line[45:47]) + float(line[48:50]) / 60 + float(line[51:56]) / 3600
            )
            rows.append([t, ra * 15, dec * (-1 if line[44] == "-" else 1)])
        assert np.allclose(
            q.loc[q.group == name, ["mjd", "ra", "dec"]].values,
            rows,
            rtol=0,
            atol=1.0e-8,
        )
        obj = json.loads(Path(name + ".jpl.txt").read_text())["object"]
        assert obj["spkid"] == number and len(obj["des_alt"]) == 0
        print(
            name,
            "MPC",
            len(rows),
            "JPL",
            number,
            "span",
            round(np.ptp(np.array(rows)[:, 0]), 3),
            "days",
        )


def track(q, dist):
    rows = []
    for line in Path("INiR1Mt.txt").read_text().splitlines():
        assert line[5:12] == "INiR1Mt" and line[77:] == "W84"
        y, m, d = line[15:32].split()
        t = (date(int(y), int(m), 1) - date(1858, 11, 17)).days + float(d) - 1
        ra = float(line[32:34]) + float(line[35:37]) / 60 + float(line[38:44]) / 3600
        dec = float(line[45:47]) + float(line[48:50]) / 60 + float(line[51:56]) / 3600
        rows.append([t, ra * 15, dec * (-1 if line[44] == "-" else 1)])
    p = q[q.group == "ITF"]
    assert np.allclose(p[["mjd", "ra", "dec"]], rows, rtol=0, atol=1e-8)
    times = q.loc[q.group == "pixels", "mjd"].values
    delta = np.min(np.abs(p.mjd.values[:, None] - times), axis=1) * 86400
    print(
        "ITF distances in arcsec",
        dist[q.group == "ITF"],
        "nearest image times in seconds",
        delta,
    )
    assert sum(delta < 1) == 1 and max(dist[q.group == "ITF"]) < 0.148
