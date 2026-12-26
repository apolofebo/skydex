"""Download/calibrate provenance for the public HST program 16167 exposures."""

from pathlib import Path
import hashlib, io, argparse, warnings
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parent
ARCH = "https://s3.amazonaws.com/stpubdata/hst/public/iear/{0}/{0}_flc.fits"
LIB = "https://www.stsci.edu/~jayander/HST1PASS/LIB/PSFs/STDPSFs/WFC3UV/STDPSF_WFC3UV_{}.fits"
BANDS = ["F606W", "F814W"]
R = 37


def sha(buf):
    return hashlib.sha256(buf).hexdigest()


def fetch(root, rel, url):
    if root is None:
        import requests

        r = requests.get(url, timeout=90)
        r.raise_for_status()
        return r.content
    return (root / rel).read_bytes()


def images(root):
    from astropy.io import fits
    from astropy.wcs import WCS
    from scipy.ndimage import gaussian_filter, median_filter
    from astropy.wcs import FITSFixedWarning

    warnings.filterwarnings("ignore", category=FITSFixedWarning)
    rows = []
    science = []
    flags = []
    for r in pd.read_csv(ROOT / "horizons.csv").itertuples():
        key = r.id
        raw = fetch(root, "raw/" + key + "_flc.fits", ARCH.format(key))
        with fits.open(io.BytesIO(raw)) as h:
            a = h[0].header
            assert a["PROPOSID"] == 16167 and h[1].header["CCDCHIP"] == 2
            mid = (a["EXPSTART"] + a["EXPEND"]) / 2
            assert abs(mid - r.mjd) < 2.0e-6
            w = WCS(h[1].header, h)
            ra, dec = a["RA_TARG"], a["DEC_TARG"]
            x0, y0 = np.rint(w.all_world2pix([[ra, dec]], 0)[0]).astype(int)
            z = h[1].data.astype(float)
            t = gaussian_filter(
                median_filter(z[y0 - 10 : y0 + 11, x0 - 10 : x0 + 11], 3), 1.0
            )
            y, x = np.unravel_index(t.argmax(), t.shape) + np.array([y0, x0]) - 10
            q = w.all_pix2world([[x, y], [x + 1, y], [x, y + 1]], 0)
            mat = (q[1:] - q[0]).T * 3600
            mat[0] *= np.cos(np.radians(q[0, 1]))
            rows.append(
                [
                    key,
                    key[:6],
                    a["FILTER"],
                    a["EXPTIME"],
                    mid,
                    ra,
                    dec,
                    x,
                    y,
                    *mat.ravel(),
                    sha(raw),
                ]
            )
            science.append(z[y - R : y + R + 1, x - R : x + R + 1].ravel())
            flags.append(h[3].data[y - R : y + R + 1, x - R : x + R + 1].ravel())
    d = pd.DataFrame(
        rows, columns="id visit band sec mjd ra dec x y xx xy yx yy sha256".split()
    )
    if (ROOT / "exposures.csv").exists():
        assert list(d.sha256) == list(pd.read_csv(ROOT / "exposures.csv").sha256)
    d.to_csv(ROOT / "exposures.csv", index=False, float_format="%.14g")
    for k in range(2):
        np.savetxt(
            ROOT / f"visit{k+1}.csv",
            science[6 * k : 6 * k + 6],
            delimiter=",",
            fmt="%.6g",
        )
    np.savetxt(ROOT / "flags.csv", flags, delimiter=",", fmt="%d")


def psfs(root):
    tab = []
    rows = []
    for b in BANDS:
        raw = fetch(root, "lit/" + b + ".fits", LIB.format(b))
        assert b"END" in raw[:2880] and b"101" in raw[:2880]
        t = (
            np.frombuffer(raw, offset=2880, count=56 * 101**2, dtype=">f4")
            .reshape(8, 7, 101, 101)
            .astype(float)
        )
        # UVIS2, near detector coordinates 335,250.
        x, y = 335 / 682, 250 / 682
        stamp = (
            (1 - x) * (1 - y) * t[0, 0]
            + x * (1 - y) * t[0, 1]
            + (1 - x) * y * t[1, 0]
            + x * y * t[1, 1]
        )
        tab.append(stamp)
        rows.append([b, sha(raw)])
    d = pd.DataFrame(rows, columns=["band", "sha256"])
    if (ROOT / "library.csv").exists():
        assert list(d.sha256) == list(pd.read_csv(ROOT / "library.csv").sha256)
    d.to_csv(ROOT / "library.csv", index=False)
    np.savetxt(ROOT / "psf.csv", np.vstack(tab), delimiter=",", fmt="%.7g")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path)
    cache = ap.parse_args().cache
    images(cache)
    psfs(cache)
