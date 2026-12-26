"""Fetch only the primary + SCI headers and SCI bytes of MAST Level 3 IFU products."""

import hashlib
import warnings
from io import BytesIO
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from scipy.signal import find_peaks

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "work"
TABLE = ROOT / "visits.csv"
URL = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/"
HITRAN = "https://hitran.org/lbl/api?iso_ids_list=32&numin=2940&numax=3076"


def digest(im):
    return hashlib.sha256(im.astype("<f4").tobytes()).hexdigest()


def get_range(url, a, b):
    r = requests.get(url, headers={"Range": f"bytes={a}-{b}"}, timeout=100)
    r.raise_for_status()
    if r.status_code == 200:
        return r.content[a : b + 1]
    if not r.headers.get("Content-Range", "").startswith(f"bytes {a}-{b}/"):
        raise ValueError("Unexpected range from MAST")
    return r.content


def product(row):
    file = WORK / (row.key + ".npz")
    if not file.is_file():
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            h = fits.open(BytesIO(get_range(URL + row.name, 0, 70000)))
            hdr = h[1].header
            assert hdr["EXTNAME"] == "SCI" and hdr["BUNIT"] == "MJy/sr"
            assert np.isclose(hdr["CDELT1"] * 3600, 0.1) and np.isclose(
                hdr["CDELT2"] * 3600, 0.1
            )
            assert hdr["PC1_1"] == -1 and hdr["PC2_2"] == 1
            x, y, z = [hdr[f"NAXIS{i}"] for i in [1, 2, 3]]
            start = h[1].fileinfo()["datLoc"]
        dat = get_range(URL + row.name, start, start + 4 * x * y * z - 1)
        im = np.frombuffer(dat, dtype=">f4").reshape(z, y, x).astype("f4")
        w = hdr["CRVAL3"] + hdr["CDELT3"] * (np.arange(z) + 1 - hdr["CRPIX3"])
        np.savez(file, im=im, w=w)
    with np.load(file) as z:
        assert digest(z["im"]) == row.sci_sha256, (
            f"{row.name} changed. Check archive reprocessing."
        )
        print("verified", row.name)


def methane(raw):
    """Use positions only. Weights here group nearby transitions, not an emission model."""
    a, b, c = np.array(
        [
            (float(line[3:15]), float(line[15:25]), float(line[45:55]))
            for line in raw.splitlines()
            if line.strip()
        ]
    ).T
    w = 1e4 / a
    weight = b * np.exp(-1.4388 * (1.0 / 40 - 1 / 296) * c)
    weight /= weight.max()
    sel = weight > 0.005
    grid = np.arange(3.254, 3.390, 0.00001)
    p = np.exp(-0.5 * ((grid[:, None] - w[sel]) / 0.00056) ** 2) @ weight[sel]
    idx = find_peaks(p, height=0.05, distance=440)[0]
    return np.round(grid[idx], 5)


if __name__ == "__main__":
    WORK.mkdir(exist_ok=True)
    for row in pd.read_csv(TABLE).itertuples():
        product(row)
    r = requests.get(HITRAN, timeout=60)
    r.raise_for_status()
    np.testing.assert_allclose(
        methane(r.text), pd.read_csv(ROOT / "groups.csv").micron, atol=1e-6
    )
    print("HITRAN group centres match")
