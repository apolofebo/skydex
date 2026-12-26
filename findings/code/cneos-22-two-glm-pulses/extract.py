"""Retrieve calibrated NOAA GLM data. python extract.py CACHE RELEASE
Requires requests, numpy and libnetcdf. The frozen manifest fixes the archive selection.
To redo the JPL and NASA crossmatch on current releases, add --new.
"""

import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import requests
from reader import readfile

HERE = Path(__file__).resolve().parent


def query(root):
    j = requests.get(
        "https://ssd-api.jpl.nasa.gov/fireball.api?vel-comp=true", timeout=45
    ).json()
    g = requests.get(
        "https://neo-bolide.ndc.nasa.gov/service/event/public", timeout=80
    ).json()
    assert j["fields"] == [
        "date",
        "energy",
        "impact-e",
        "lat",
        "lat-dir",
        "lon",
        "lon-dir",
        "alt",
        "vel",
        "vx",
        "vy",
        "vz",
    ]
    print(len(j["data"]), len(g["data"]))
    x, results = identify(j, g)
    save(root, x, results)


def identify(j, g):
    x = []
    for r in j["data"]:
        if any(v is None for v in r[3:]):
            continue
        u = datetime.fromisoformat(r[0]).replace(tzinfo=timezone.utc).timestamp()
        x.append(
            [
                u,
                float(r[3]) * (-1 if r[4] == "S" else 1),
                float(r[5]) * (-1 if r[6] == "W" else 1),
                *map(float, r[7:12]),
                r[0],
            ]
        )
    out = []
    for f in g["data"]:
        t = f["datetime"] / 1000
        z = min(x, key=lambda r: abs(r[0] - t))
        if (
            abs(z[0] - t) > 10
            or abs(z[1] - f["latitude"]) > 4
            or abs(z[2] - f["longitude"]) > 6
        ):
            continue
        files = [
            [a["platformId"], a["duration"], a["netCdfFilename"]]
            for a in f["attachments"]
            if a["platformId"] in ("G16", "G17", "G18", "G19")
        ]
        if len(files) >= 2 and min(r[1] for r in files) >= 0.30:
            out.append([z, f["_id"], files])
    return x, out


def save(root, x, results):
    (root / "pairs.json").write_text(json.dumps(results))
    with (root / "states.csv").open("w") as f:
        w = csv.writer(f)
        w.writerow(
            "unix,lat_deg,lon_deg,height_km,reported_speed_kms,vx_kms,vy_kms,vz_kms,utc".split(
                ","
            )
        )
        w.writerows(x)


def fetch(cache, dst, new=False):
    cache.mkdir(parents=True, exist_ok=True)
    dst.mkdir(parents=True, exist_ok=True)
    if new:
        query(dst)
    src = dst if new else HERE
    pairs = json.loads((src / "pairs.json").read_text())
    hashes = []
    target = []
    controls = []
    coverage = []
    for state, ident, views in pairs:
        t, lat, lon = state[:3]
        d = state[-1][:10]
        for sat, duration, filenames in views:
            rec = []
            missing = 0
            for ref in filenames:
                m = re.search(
                    r"OR_GLM.*?_G(\d+)_s((\d{4})(\d{3})(\d{2})\d{4}).*?\.nc", ref
                )
                name = m.group()
                g, stamp, y, day, h = m.groups()
                start = (
                    datetime.strptime(stamp, "%Y%j%H%M%S")
                    .replace(tzinfo=timezone.utc)
                    .timestamp()
                )
                p = cache / name
                url = f"https://noaa-goes{g}.s3.amazonaws.com/GLM-L2-LCFA/{y}/{day}/{h}/{name}"
                if not p.exists():
                    r = requests.get(url, timeout=45)
                    if r.status_code == 404:
                        hashes.append([d, sat, url, "HTTP 404"])
                        missing += 1
                        continue
                    r.raise_for_status()
                    p.write_bytes(r.content)
                hashes.append([d, sat, url, hashlib.sha256(p.read_bytes()).hexdigest()])
                sec, y, x, e, q = readfile(p)
                mask = (
                    (np.abs(x - lon) < 3)
                    & (np.abs(y - lat) < 3)
                    & (np.abs(sec + (start - t)) <= 4)
                )
                for a, b, c, v, k in zip(
                    sec[mask] + (start - t), y[mask], x[mask], e[mask] * 1e15, q[mask]
                ):
                    rec.append(
                        [
                            d,
                            sat,
                            round(a, 7),
                            round(b, 7),
                            round(c, 7),
                            round(v, 6),
                            int(k),
                        ]
                    )
            rec.sort(key=lambda z: z[2])
            coverage.append(
                [d, sat, missing, len(rec), sum(1 for z in rec if z[-1] == 0)]
            )
            if d == "2022-07-28":
                target += rec
            else:
                # For controls only simultaneous split groups can enter the statistic.
                from collections import Counter

                cnt = Counter(z[2] for z in rec if z[-1] == 0)
                controls.extend(z for z in rec if z[-1] == 0 and cnt[z[2]] > 1)
    head = "day,satellite,time_since_jpl_s,lat_deg,lon_deg,energy_fJ,quality"
    for file, fields, rows in [
        ("manifest", "day,satellite,url,sha256_or_status", hashes),
        ("target", head, target),
        ("controls", head, controls),
        ("coverage", "day,satellite,missing_files,n_all,n_q0", coverage),
    ]:
        with (dst / (file + ".csv")).open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(fields.split(","))
            w.writerows(rows)
        print(file, len(rows))


if __name__ == "__main__":
    fetch(Path(sys.argv[1]), Path(sys.argv[2]), "--new" in sys.argv)
