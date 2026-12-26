import csv, re, requests, time, concurrent.futures as cf
from pathlib import Path
import numpy as np
from io import BytesIO
from astropy.io import fits
from astropy.wcs import WCS
import warnings, hashlib, sys

warnings.filterwarnings("ignore")
p = Path("work")
p.mkdir(exist_ok=True, parents=True)


def fetch(a):
    base = a["observation_id"]
    u = f"https://s3.amazonaws.com/stpubdata/hst/public/{base[:4]}/{base}/{base}_flc.fits"
    out = p / (base + ".npz")
    if out.exists():
        return
    for n in range(3):
        try:
            if (p / (base + ".fits")).exists():
                dat = (p / (base + ".fits")).read_bytes()
            else:
                r = requests.get(u, timeout=20)
                r.raise_for_status()
                dat = r.content
            with fits.open(BytesIO(dat)) as h:
                w = WCS(h[1].header, h)
                im = h[1].data
                dq = h[3].data
                dh = h[0].header
                meta = dict(
                    id=base,
                    mjd=(dh["EXPSTART"] + dh["EXPEND"]) / 2,
                    orient=h[1].header["ORIENTAT"],
                    exptime=dh["EXPTIME"],
                    filter=dh["FILTER"],
                    md5=hashlib.md5(dat).hexdigest(),
                    program=a["proposal_id"],
                )
                # Difference in physical sky coordinates for a one-pixel step on either axis, at target.
                from scipy.ndimage import gaussian_filter

                y, x = np.unravel_index(gaussian_filter(im, 2).argmax(), im.shape)
                origin, u1, v1 = w.all_pix2world([[x, y], [x + 1, y], [x, y + 1]], 0)
                cd = (np.array([u1, v1]) - origin).T * 3600
                cd[0] *= np.cos(np.deg2rad(origin[1]))
                meta.update(
                    xx=cd[0, 0],
                    xy=cd[0, 1],
                    yx=cd[1, 0],
                    yy=cd[1, 1],
                    x=x,
                    y=y,
                    peak=im[y, x],
                    max=im.max(),
                )
                np.savez(out, im=im.astype("f4"), dq=dq.astype("u2"), **meta)
                print(
                    base,
                    round(meta["mjd"], 4),
                    x,
                    y,
                    round(im[y, x]),
                    round(h[1].header["ORIENTAT"], 1),
                    flush=True,
                )
                break
        except Exception as e:
            print(base, str(e)[:115], flush=True)


if __name__ == "__main__":
    x = [
        dict(observation_id=a["id"], proposal_id=a["program"], md5=a["md5"])
        for fn in ["exposures.csv", "other.csv"]
        for a in csv.DictReader(open(fn))
    ]
    with cf.ThreadPoolExecutor(4) as ex:
        list(ex.map(fetch, x))
    for a in x:
        with np.load(p / (a["observation_id"] + ".npz")) as h:
            assert h["md5"].item() == a["md5"], (
                "Public calibration changed. Check and document differences before recomputing."
            )
    print("All", len(x), "HST files match the manifests.")
