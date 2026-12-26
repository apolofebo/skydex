import requests, sys, re, io
from pathlib import Path

import pyarrow.parquet as pq
import pandas as pd


def key(sid, n):
    p = "0123456789AB"[sid >> 59] + "".join(
        str((sid >> i) & 3) for i in range(57, 33, -2)
    )
    for l in open(n + ".keys"):
        if any("region=" + p[:k] + "/" in l for k in range(1, len(p))):
            path = "./" + l.split("./")[1].split()[0]
            yield (
                "https://cdn.gea.esac.esa.int/Gaia/gdr4/"
                + ("Golden_sample/" if n.endswith("GoldenSample") else "Spectroscopy/")
                + n
                + "/"
                + path[2:]
            )


def req(url, start=None, end=None):
    kw = {}
    if start is not None:
        kw["headers"] = {
            "Range": "bytes=" + str(start) + "-" + (str(end) if end else "")
        }
    r = requests.get(url, timeout=35, stream=True, **kw)
    if start is not None and r.status_code != 206:
        print(r.url, r.status_code, r.headers.get("Content-Length"), flush=True)
        r.close()
        raise ValueError("bad range")
    r.raise_for_status()
    return r
