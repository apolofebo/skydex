"""Rebuild the compact source arrays from the archived QLP and TESSCut data."""

import io, hashlib, zipfile
import requests, numpy as np, pandas as pd
from astropy.io import fits
from pathlib import Path


def compact():
    arrays = {}
    for row in pd.read_csv("sources.csv").itertuples():
        filename = Path(row.path)
        if not filename.exists():
            r = requests.get(row.URL, timeout=90)
            r.raise_for_status()
            filename.parent.mkdir(parents=True, exist_ok=True)
            if row.path == "s111.fits":
                with zipfile.ZipFile(io.BytesIO(r.content)) as z:
                    filename.write_bytes(
                        z.read(next(n for n in z.namelist() if n.endswith(".fits")))
                    )
            else:
                filename.write_bytes(r.content)
        if hashlib.sha256(filename.read_bytes()).hexdigest() != row.sha256:
            print(
                "Hash changed. Check new archive version or regenerated FITS metadata",
                row.path,
            )
        with fits.open(filename) as hd:
            if row.path != "s111.fits" and "401855239_" not in row.path:
                continue
            d = hd[1].data
            if row.path == "s111.fits":
                mask = (
                    (d.QUALITY == 0)
                    & np.isfinite(d.TIME)
                    & np.all(np.isfinite(d.FLUX), axis=(1, 2))
                )
                arrays["cube"] = d.FLUX[mask]
                arrays["corr"] = d.TIMECORR[mask]
                arrays["time"] = d.TIME[mask]
            else:
                assert int(hd[0].header["TICID"]) == 401855239
                key = "KSPSAP_FLUX" if "KSPSAP_FLUX" in d.names else "DET_FLUX"
                mask = (d.QUALITY == 0) & np.isfinite(d.TIME + d[key])
                sector = str(hd[0].header["SECTOR"])
                arrays["t" + sector] = d.TIME[mask]
                arrays["x" + sector] = d[key][mask]
    np.savez_compressed("measurements.npz", **arrays)


if __name__ == "__main__":
    compact()
