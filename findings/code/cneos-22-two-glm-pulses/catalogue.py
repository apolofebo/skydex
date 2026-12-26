"""Cross-check NASA public event CSV rows. Usage: python catalogue.py CACHE OUT"""

import collections
import csv
import hashlib
import sys
from pathlib import Path

import requests
from check import D, records

host = "https://neo-bolide.ndc.nasa.gov"
files = [
    "62f036eef0bb2870769b0b4a_OR_GLM-L2-LCFA_G16_s20222090136000_e20222090136200_c20222090136225.nc.csv",
    "62f0370af0bb2870769b2440_OR_GLM-L2-LCFA_G17_s20222090136000_e20222090136200_c20222090136222.nc.csv",
]


def compare(cache, out):
    a = records("target")
    out.mkdir(parents=True, exist_ok=True)
    with (out / "attachments.csv").open("w") as dest:
        w = csv.writer(dest)
        w.writerow(
            "satellite,url,sha256,n_rows,identical_time_and_position_ms,start_ms,end_ms".split(
                ","
            )
        )
        for s, f in zip(("G16", "G17"), files):
            url = host + "/csv/" + f
            p = cache / f
            if not p.exists():
                r = requests.get(url, timeout=45)
                r.raise_for_status()
                p.write_bytes(r.content)
            data = [
                (int(t) - 1658972167000, round(float(y), 7), round(float(x), 7))
                for t, x, y, e in csv.reader(p.read_text().splitlines()[11:])
            ]
            g = [(int(t * 1000), y, x) for t, y, x, e, q in a[D, s]]
            n = sum((collections.Counter(data) & collections.Counter(g)).values())
            print(s, len(data), n)
            w.writerow(
                [
                    s,
                    url,
                    hashlib.sha256(p.read_bytes()).hexdigest(),
                    len(data),
                    n,
                    data[0][0],
                    data[-1][0],
                ]
            )


if __name__ == "__main__":
    compare(*map(Path, sys.argv[1:3]))
