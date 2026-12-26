"""Redownload the public calibrated HST exposures and verify the supplied cutouts."""

import requests, hashlib, io, warnings
from pathlib import Path
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from astropy.wcs import FITSFixedWarning


def check(r, flags, prism):
    key = r.id
    ext = {"j": "flt", "u": "c0m", "n": "cal"}[key[0]]
    filename = f"{key}_{ext}.fits"
    public = (
        "https://s3.amazonaws.com/stpubdata/hst/public/"
        + key[:4]
        + "/"
        + key
        + "/"
        + filename
    )
    mast = (
        "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/" + filename
    )
    raw = requests.get(mast if key[0] == "n" else public, timeout=100)
    raw.raise_for_status()
    assert hashlib.sha256(raw.content).hexdigest() == r.sha256, key + " input changed"
    with fits.open(io.BytesIO(raw.content)) as h:
        x, y = r.x, r.y
        assert h[0].header["PROPOSID"] in [10545, 11169]
        a = h[1].data[y - 32 : y + 33, x - 32 : x + 33].astype(float)
        test = Path("pixels", key + ".csv")
        if test.exists():
            b = io.StringIO()
            np.savetxt(b, a, fmt="%.7g", delimiter=",")
            assert b.getvalue() == test.read_text(), key + " pixel mismatch"
            if key.startswith("j"):
                v = h[3].data[y - 32 : y + 33, x - 32 : x + 33]
                b = np.zeros_like(v)
                f = flags[flags.id == key]
                b[f.row, f.col] = f["flags"]
                assert np.array_equal(v, b)
        if not prism:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", FITSFixedWarning)
                w = WCS(h[1].header, h, naxis=2)
            xy = w.all_pix2world([[x, y], [x + 1, y], [x, y + 1]], 0)
            m = (xy[1:] - xy[0]).T * 3600
            m[0] *= np.cos(np.radians(xy[0, 1]))
            np.testing.assert_allclose(m.ravel(), [r.xx, r.xy, r.yx, r.yy], atol=1e-7)
        else:
            assert abs(float(f"{a[32,32]:.7g}") - r.center) < 0.01


def verify():
    flags = pd.read_csv("flags.csv")
    for n in ["exposures", "controls", "prisms"]:
        for row in pd.read_csv(n + ".csv").itertuples():
            check(row, flags, n == "prisms")
            print("Verified", row.id, flush=True)
    h = pd.read_csv("h-48.csv")
    p = dict(
        COMMAND="208996;",
        CENTER="500@-48",
        EPHEM_TYPE="VECTORS",
        VEC_CORR="LT",
        REF_PLANE="FRAME",
        OUT_UNITS="AU-D",
        VEC_TABLE="1",
        CSV_FORMAT="YES",
        OBJ_DATA="NO",
        TIME_TYPE="UT",
        TLIST="\n".join(f"{2400000.5+t:.9f}" for t in h.mjd),
    )
    r = requests.get(
        "https://ssd.jpl.nasa.gov/api/horizons.api",
        params={"format": "text", **{k: "'" + v + "'" for k, v in p.items()}},
        timeout=60,
    )
    r.raise_for_status()
    z = np.loadtxt(
        io.StringIO(r.text.split("$$SOE")[1].split("$$EOE")[0]),
        delimiter=",",
        usecols=(2, 3, 4),
    )
    print("Horizons vector change (AU)", np.max(abs(z - h[["x", "y", "z"]].values)))
