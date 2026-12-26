"""Rebuild optional downloads from dataset identifiers. Run in a scratch copy with arguments vst raw decam."""

import gzip, io, hashlib, sys, subprocess
from pathlib import Path
import requests, numpy as np, pandas as pd
from astropy.io import fits


def eso(n):
    b = requests.get("https://dataportal.eso.org/dataPortal/file/" + n, timeout=220)
    b.raise_for_status()
    return (
        b.content
        if b.content.startswith(b"SIMPLE")
        else subprocess.run(
            ["gzip", "-dc"], input=b.content, capture_output=True, check=True
        ).stdout
    )


def get(dest, url, args):
    if dest.exists():
        return
    q = requests.get(url, params=args, timeout=180)
    q.raise_for_status()
    assert q.content.startswith(b"SIMPLE")
    dest.write_bytes(q.content)


if __name__ == "__main__":
    import json

    Path("refs").mkdir(exist_ok=True)
    for key, url in json.loads(Path("gaia.json").read_text()).items():
        dest = Path("refs") / (key + ".tsv")
        if dest.exists():
            continue
        data = requests.get(url, timeout=60)
        data.raise_for_status()
        assert b"RA_ICRS" in data.content
        dest.write_bytes(data.content)
    if "decam" in sys.argv:
        for r in pd.read_csv("decam.csv").itertuples():
            get(
                Path(r.file),
                "https://astroarchive.noirlab.edu/api/retrieve/" + r.md5 + "/",
                dict(hdus="0," + str(int(r.idx))),
            )
    if "vst" in sys.argv:
        for t in pd.read_csv("vst.csv").itertuples():
            get(
                Path("vst-" + t.dp_id + ".fits"),
                "https://dataportal.eso.org/dataPortal/soda/sync",
                {
                    "ID": "ivo://eso.org/ID?" + t.dp_id,
                    "CIRCLE": f"{t.a:.8f} {t.d:.8f} 0.045",
                },
            )
    if "raw" in sys.argv:
        for r in pd.read_csv("raw-results.csv").itertuples():
            dest = Path("split-" + r.id + ".fits")
            if dest.exists():
                continue
            b = eso(r.id)
            with fits.open(io.BytesIO(b)) as h:
                h[0].header["RAWEXT"] = r.chip
                fits.HDUList([h[0], h[r.chip]]).writeto(dest, output_verify="silentfix")
