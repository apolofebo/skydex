"""Retrieve and remeasure APOGEE DR17 archive cross-correlation peaks for the two largest single-epoch discrepancies."""

import hashlib, sys
import numpy as np, pandas as pd
from astropy.io import fits
from scipy.signal import find_peaks
from pathlib import Path
import requests


def retrieve(base):
    base.mkdir(exist_ok=True)
    rows = []
    for o in pd.read_csv("additional.csv").itertuples():
        p = base / o.name
        if not p.is_file():
            z = requests.get(o.url, timeout=60)
            z.raise_for_status()
            p.write_bytes(z.content)
        assert hashlib.sha256(p.read_bytes()).hexdigest() == o.sha256
        for z in fits.getdata(p, 9):
            x, y = z["x_ccf"], z["ccf"]
            use = abs(x) < 130
            rows.extend(
                (o.name.split("_")[0], z["filename"], z["jd"] - 2400000.5, a, b)
                for a, b in zip(x[use], y[use])
            )
    pd.DataFrame(rows, columns=["ID", "visit", "mjd", "v", "ccf"]).to_csv(
        "extra_ccf.csv", index=False, float_format="%.10g"
    )


def main():
    rows = []
    for name, d in pd.read_csv("extra_ccf.csv").groupby("visit"):
        ix = find_peaks(d.ccf.values, prominence=0.025, height=0.1)[0]
        ix = ix[np.argsort(-d.ccf.values[ix])]
        rows.append(
            dict(
                ID=d.ID.iloc[0],
                visit=name,
                mjd=d.mjd.iloc[0],
                primary=d.v.values[ix[0]],
                secondary=d.v.values[ix[1]] if len(ix) > 1 else np.nan,
            )
        )
    print(pd.DataFrame(rows).round(2).to_string(index=False))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        retrieve(Path(sys.argv[1]))
    main()
