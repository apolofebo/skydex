"""Extract visit cross-correlations directly from the APOGEE detector arrays."""

import numpy as np
import pandas as pd
import requests, hashlib
from pathlib import Path
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
from scipy.signal import correlate

speed = 299792.458
lag = np.arange(-90, 91)
ids = {
    "2M09193551+3429514": 702393458327135360,
    "2M19134154+4251250": 2102906461607999488,
}


def read(path, bc, smoothing=24, mask=0x40FF):
    out = []
    with fits.open(path) as hd:
        f, err, m, w = [hd[i].data for i in range(1, 5)]
        for i in range(3):
            z = f[i].astype(float)
            use = (
                (z > 0)
                & np.isfinite(z + w[i] + err[i])
                & (err[i] > 0)
                & (err[i] < 1e6)
                & ((m[i] & mask) == 0)
            )
            keep = (z > np.median(z[use]) * 0.25) & (z < np.median(z[use]) * 1.5) & use
            j = np.where(keep)[0]
            cont = gaussian_filter1d(np.interp(np.arange(len(z)), j, z[j]), smoothing)
            r = 1 - z / cont
            j = np.flatnonzero(keep & (abs(r) < 0.35))
            x = speed * np.log(w[i] / 16000) + bc
            j = j[np.argsort(x[j])]
            xx = np.arange(-17000, 18000)
            val = np.interp(xx, x[j], r[j])
            loc = np.searchsorted(x[j], xx).clip(1, len(j) - 1)
            val[(x[j][loc] - x[j][loc - 1] > 16) | (xx < x[j[0]]) | (xx > x[j[-1]])] = (
                np.nan
            )
            out.append(val)
    return np.array(out)


def cross(spec, tpl):
    # Masked cosine similarity, evaluated only on jointly observed pixels.
    def dot(f, g):
        return correlate(np.nan_to_num(f), np.nan_to_num(g), method="fft")[
            len(f) - 1 + lag
        ]

    return dot(spec, tpl) / np.sqrt(
        dot(spec**2, np.isfinite(tpl) * 1.0) * dot(np.isfinite(spec) * 1.0, tpl**2)
    )


def process(base, smoothing=24, mask=0x40FF, template=None):
    rows = []
    spec = []
    for file in sorted(base.glob("[1K]*+*.fits")):
        for z in fits.getdata(file, 9):
            b = base / z["filename"]
            h = fits.getheader(b)
            s = ids[h["OBJID"]]
            rows.append(
                dict(
                    source_id=s,
                    name=b.name,
                    mjd=z["jd"] - 2400000.5,
                    bc=z["bc"],
                    snr=h["SNR"],
                    v_apogee=z["vhelio"],
                )
            )
            spec.append(read(b, z["bc"], smoothing, mask))
    visits = pd.DataFrame(rows)
    if template is None:
        template = visits[visits.mjd > 58590].index
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        tpl = np.nanmedian(np.array(spec)[template], axis=0)
    profile = np.array([[cross(a, b) for a, b in zip(z, tpl)] for z in spec])
    return visits, profile


if __name__ == "__main__":
    import sys

    base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("spectra")
    base.mkdir(exist_ok=True)
    paths = pd.read_csv("spec.csv")
    for z in paths.itertuples():
        p = base / z.name
        if not p.is_file():
            r = requests.get(z.url, timeout=90)
            r.raise_for_status()
            p.write_bytes(r.content)
        if hasattr(z, "sha256"):
            assert hashlib.sha256(p.read_bytes()).hexdigest() == z.sha256
    paths["sha256"] = [
        hashlib.sha256((base / n).read_bytes()).hexdigest() for n in paths.name
    ]
    paths.to_csv("spec.csv", index=False)
    v, a = process(base)
    v.to_csv("visits.csv", index=False)
    pd.DataFrame(a.reshape(-1, len(lag)), columns=lag).to_csv(
        "cross.csv", index=False, float_format="%.7f"
    )
