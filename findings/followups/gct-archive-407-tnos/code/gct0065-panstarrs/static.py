"""Measure the maximum optical background at each path position, including controls."""

from pathlib import Path
import requests
from astropy.io import fits
from astropy.wcs import WCS
import numpy as np, pandas as pd
from scipy.ndimage import map_coordinates, gaussian_filter
from sampleps import mad


def backgrounds(d):
    p = Path("legacy")
    p.mkdir(exist_ok=True)
    rows = []
    for r in d.itertuples():
        fn = p / r.shortname
        url = f"https://www.legacysurvey.org/viewer/fits-cutout?ra={r.pta:.7f}&dec={r.ptd:.7f}&layer=ls-dr10&pixscale=0.262&size=201&bands=griz"
        if not fn.exists():
            h = requests.get(url, timeout=80)
            h.raise_for_status()
            fn.write_bytes(h.content)
        with fits.open(fn) as hd:
            a = hd[0].data.copy()
            w = WCS(hd[0].header).celestial
        grid = np.array(
            [(0, 0)]
            + [
                (u, v)
                for u in range(-10, 11)
                for v in range(-10, 11)
                if np.hypot(u, v) > 1.7
            ]
        )
        xx, yy = w.all_world2pix(
            r.ra_both + grid[:, 0] * 2.25 / 3600 / np.cos(np.deg2rad(r.dec_both)),
            r.dec_both + grid[:, 1] * 2.25 / 3600,
            0,
        )
        scores = []
        for im in a:
            t = map_coordinates(
                gaussian_filter(im.astype(float), 2), [yy, xx], order=1, cval=np.nan
            )
            scores.append((t - np.nanmedian(t[1:])) / mad(t[1:]))
        rows.append([r.shortname, *np.nanmax(scores, axis=0)])
    return pd.DataFrame(rows, columns=["file", "on"] + ["c%d" % i for i in range(432)])


if __name__ == "__main__":
    d = pd.read_csv("pan.csv")
    b = backgrounds(d[d.status == "usable"])
    b.to_csv("background.csv", index=False, float_format="%.5g")
    print(b.on.describe())
