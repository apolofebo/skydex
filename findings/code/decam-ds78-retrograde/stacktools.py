"""Read full PS1 skycells overlapping the accepted positions and export stamps."""

from pathlib import Path
import requests, sys
import os
import pandas as pd, numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, gaussian_filter


def read(p, r):
    with fits.open(p, memmap=False) as h:
        o = h[1]
        w = WCS(o.header)
        x, y = w.all_world2pix([[r.meas_ra, r.meas_dec]], 0)[0]
        i, j = round(x), round(y)
        m = o.section[j - 100 : j + 101, i - 100 : i + 101].astype(float)
        uv = (
            np.array(
                [(0, 0)]
                + [
                    (i, j)
                    for i in range(-9, 10)
                    for j in range(-9, 10)
                    if np.hypot(i, j) > 1.6
                ]
            )
            * 8
        )
        t = map_coordinates(
            gaussian_filter(m, 2, truncate=3),
            [100 + y - j + uv[:, 1], 100 + x - i + uv[:, 0]],
            order=1,
            cval=np.nan,
        )
        center = np.nanmedian(t[1:])
        sc = 1.4826 * np.nanmedian(abs(t[1:] - center))
        dy, dx = np.mgrid[-25:26, -25:26]
        xx, yy = w.all_world2pix(
            r.ra - dx * 0.263 / 3600 / np.cos(np.radians(r.dec)),
            r.dec - dy * 0.263 / 3600,
            0,
        )
        tile = map_coordinates(m, [100 + yy - j, 100 + xx - i], order=1)
        return (t[0] - center) / sc, tile


def main(root):
    z = pd.read_csv(root / "panstarrs.csv")
    d = pd.read_csv(root / "photometry.csv").set_index("file")
    out = []
    path = Path("stack")
    path.mkdir(exist_ok=True)
    for a in z.itertuples():
        r = d.loc[a.file]
        p = path / (r.key + a.filter + ".fits")
        if not p.exists():
            res = requests.get(a.url, timeout=150)
            res.raise_for_status()
            p.write_bytes(res.content)
        s, t = read(p, r)
        assert abs(a.score - s) < 0.003
        out.append([a.file, a.filter, *t.ravel()])
    pd.DataFrame(
        out, columns=["file", "filter"] + ["p%d" % i for i in range(2601)]
    ).to_csv(root / "sky.csv", index=False, float_format="%.4g")


if __name__ == "__main__":
    main(Path(__file__).resolve().parent)
