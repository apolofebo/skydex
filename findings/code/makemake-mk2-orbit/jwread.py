import pandas as pd, numpy as np, requests, concurrent.futures as cf, warnings
from astropy.io import fits
from io import BytesIO
from pathlib import Path

p = Path("work")
p.mkdir(exist_ok=True)
warnings.filterwarnings("ignore")


def get(q):
    j, name = q
    file = p / f"jw{j}.npz"
    if file.exists():
        return
    u = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/" + name
    for _ in range(2):
        try:
            r = requests.get(u, headers={"Range": "bytes=0-70000"}, timeout=20)
            h = fits.open(BytesIO(r.content))
            he = h[1].header
            x, y, z = he["NAXIS1"], he["NAXIS2"], he["NAXIS3"]
            d = h[1].fileinfo()["datLoc"]
            q = requests.get(
                u, headers={"Range": f"bytes={d}-{d + 4 * x * y * z - 1}"}, timeout=55
            )
            q.raise_for_status()
            im = np.frombuffer(q.content, dtype=">f4").reshape(z, y, x).astype("f4")
            w = he["CRVAL3"] + he["CDELT3"] * (np.arange(z) + 1 - he["CRPIX3"])
            print(
                j,
                im.shape,
                w[[0, -1]],
                np.unravel_index(np.nanargmax(np.nanmedian(im, axis=0)), (y, x)),
                he["BUNIT"],
                flush=True,
            )
            np.savez(file, im=im, w=w)
            break
        except Exception as e:
            print(j, str(e)[:120])


with cf.ThreadPoolExecutor(2) as ex:
    list(ex.map(get, enumerate(pd.read_csv("jwforecast.csv").name)))
