"""Repeat fixed-sky checks and recover the Pan-STARRS g-band panel."""

import numpy as np, pandas as pd, requests
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates

p = Path("stack")
p.mkdir(exist_ok=True)
d = pd.read_csv("complete.csv").set_index("file")
for table in ["psfinal", "ps2019", "psband", "panstarrs"]:
    for r in pd.read_csv(table + ".csv").itertuples():
        if table == "panstarrs" and "220903" not in r.file:
            continue
        t = d.loc[r.file]
        f = p / r.url.split("/")[-1]
        if not f.exists():
            h = requests.get(r.url, timeout=160)
            h.raise_for_status()
            f.write_bytes(h.content)
        with fits.open(f) as z:
            w = WCS(z[1].header)
            if table == "panstarrs":
                t = pd.read_csv("excluded_initial.csv").set_index("file").loc[r.file]
            if table == "psfinal":
                t = pd.read_csv("training.csv").set_index("key").loc[t.key]
            x, y = w.all_world2pix([[t.ra, t.dec]], 0)[0]
            i, j = round(x), round(y)
            v = z[1].section[j - 100 : j + 101, i - 100 : i + 101].astype(float)
            m = gaussian_filter(v, 2, truncate=3)
            K = (
                np.array(
                    [(0, 0)]
                    + [
                        (a, b)
                        for a in range(-9, 10)
                        for b in range(-9, 10)
                        if np.hypot(a, b) > 1.6
                    ]
                )
                * 8
            )
            S = map_coordinates(
                m, [y - j + 100 + K[:, 1], x - i + 100 + K[:, 0]], order=1, cval=np.nan
            )
            u = np.nanmedian(S[1:])
            a = (S[0] - u) / (1.4826 * np.nanmedian(abs(S[1:] - u)))
            print(r.file, r.filter, round(a, 3), round(r.score, 3))
            if r.file.startswith("c4d_190602") and r.filter == "g":
                Y, X = np.mgrid[-25:26, -25:26]
                xx, yy = w.all_world2pix(
                    t.pred_ra - X * 0.263 / 3600 / np.cos(np.deg2rad(t.pred_dec)),
                    t.pred_dec - Y * 0.263 / 3600,
                    0,
                )
                patch = map_coordinates(v, [yy - j + 100, xx - i + 100], order=1)
                np.testing.assert_allclose(
                    patch, pd.read_csv("june_ps1.csv").values, rtol=0.00001, atol=0.0001
                )
