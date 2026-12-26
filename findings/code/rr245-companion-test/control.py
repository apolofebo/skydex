"""Recovery of the known Varda–Ilmarë pair with four frames per band."""

from archive import ROOT, fetch, sha, BANDS
from detection import E, N, DIST, centroids, LIMIT
from scene import R
from scipy.ndimage import gaussian_filter, median_filter, map_coordinates
import numpy as np, pandas as pd
from itertools import combinations, product
import argparse, warnings
from pathlib import Path

REF = np.array([-0.0223, -0.1332])  # arcsec, Grundy et al. 2015 Table 1
KEYS = ["ibjb02u" + k + "q" for k in "6789abcd"]
L = 20


def extract(root):
    from astropy.io import fits
    from astropy.wcs import WCS, FITSFixedWarning
    import io

    warnings.filterwarnings("ignore", category=FITSFixedWarning)
    d = []
    stamps = []
    mask = []
    stars = []
    dq = []
    pos = []
    for k in KEYS:
        raw = fetch(
            root,
            "raw/" + k + "_flc.fits",
            f"https://s3.amazonaws.com/stpubdata/hst/public/ibjb/{k}/{k}_flc.fits",
        )
        with fits.open(io.BytesIO(raw)) as h:
            a = h[0].header
            w = WCS(h[1].header, h)
            assert a["PROPOSID"] == 12237 and h[1].header["CCDCHIP"] == 2
            x0, y0 = np.rint(
                w.all_world2pix([[a["RA_TARG"], a["DEC_TARG"]]], 0)[0]
            ).astype(int)
            z = h[1].data.astype(float)
            t = gaussian_filter(
                median_filter(z[y0 - 10 : y0 + 11, x0 - 10 : x0 + 11], 3), 1.0
            )
            y, x = np.unravel_index(t.argmax(), t.shape) + np.array([y0, x0]) - 10
            q = w.all_pix2world([[x, y], [x + 1, y], [x, y + 1]], 0)
            mat = (q[1:] - q[0]).T * 3600
            mat[0] *= np.cos(np.radians(q[0, 1]))
            point = gaussian_filter(median_filter(z[315:350, 120:155], 3), 1.0)
            i, j = np.unravel_index(point.argmax(), point.shape) + np.array([315, 120])
            stars.append(z[i - 10 : i + 11, j - 10 : j + 11].ravel())
            dq.append(h[3].data[i - 10 : i + 11, j - 10 : j + 11].ravel())
            pos.append([k, j, i])
            d.append(
                [
                    k,
                    a["FILTER"],
                    0.5 * (a["EXPSTART"] + a["EXPEND"]),
                    a["EXPTIME"],
                    x,
                    y,
                    *mat.ravel(),
                    sha(raw),
                ]
            )
            stamps.append(z[y - L : y + L + 1, x - L : x + L + 1].ravel())
            mask.append(h[3].data[y - L : y + L + 1, x - L : x + L + 1].ravel())
    t = pd.DataFrame(d, columns="id band mjd sec x y xx xy yx yy sha256".split())
    if (ROOT / "varda.csv").exists():
        assert list(t.sha256) == list(pd.read_csv(ROOT / "varda.csv").sha256)
    t.to_csv(ROOT / "varda.csv", index=False, float_format="%.14g")
    np.savetxt(ROOT / "comparison.csv", stamps, delimiter=",", fmt="%.6g")
    np.savetxt(ROOT / "stars.csv", stars, delimiter=",", fmt="%.6g")
    np.savetxt(ROOT / "starflags.csv", dq, delimiter=",", fmt="%d")
    pd.DataFrame(pos, columns=["id", "x", "y"]).to_csv(
        ROOT / "starpos.csv", index=False
    )
    np.savetxt(ROOT / "bad.csv", mask, delimiter=",", fmt="%d")


def compare():
    data = pd.read_csv(ROOT / "varda.csv")
    z = np.loadtxt(ROOT / "comparison.csv", delimiter=",").reshape(
        -1, 2 * L + 1, 2 * L + 1
    )
    ok = np.loadtxt(ROOT / "bad.csv", delimiter=",").reshape(z.shape) == 0
    mask = (DIST >= 0.10 - 1.0e-9) & (DIST <= 0.5 + 1.0e-9)
    maps = []
    for i, r in enumerate(data.itertuples()):
        img = gaussian_filter(np.where(ok[i], z[i] - np.median(z[i]), 0.0), 0.72)
        img /= np.maximum(gaussian_filter(ok[i].astype(float), 0.72), 0.05)
        c = centroids(np.pad(img, R - L))
        xy = np.linalg.inv([[r.xx, r.xy], [r.yx, r.yy]]) @ np.array(
            [E.ravel(), N.ravel()]
        )
        im = map_coordinates(img, (xy + (c + L)[:, None])[::-1], order=1).reshape(
            E.shape
        )
        maps.append(im / im[E.shape[0] // 2, E.shape[1] // 2])
    maps = np.array(maps)
    a = maps - maps[:, ::-1, ::-1]
    sets = [list(data.index[data.band == b]) for b in BANDS]
    configs = [sets] + list(product(*[combinations(ids, 3) for ids in sets]))
    rows = []
    for b, r in configs:
        m = np.minimum(np.median(a[list(b)], axis=0), np.median(a[list(r)], axis=0))
        p = np.argmax(m[mask])
        xy = np.array([E[mask][p], N[mask][p]])
        rows.append(
            [
                "f" + "".join(str(i) for i in b),
                "f" + "".join(str(i) for i in r),
                *xy,
                np.hypot(*xy),
                np.linalg.norm(xy - REF),
                m[mask][p],
                int(m[mask][p] >= LIMIT),
            ]
        )
    return (
        pd.DataFrame(
            rows, columns="blue red E N distance error score detected".split()
        ),
        maps,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--cache", type=Path)
    p.add_argument("--fetch", action="store_true")
    a = p.parse_args()
    if a.cache or a.fetch:
        extract(a.cache)
    t, _ = compare()
    print(t.round(5).to_string(index=False))
    t.to_csv(ROOT / "positive.csv", index=False, float_format="%.9g")
