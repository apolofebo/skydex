"""Extract a small, common GOODS-S sky region from the JADES DR2 science layers."""

import io
import hashlib
import requests
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS


def url(band):
    return (
        "https://archive.stsci.edu/hlsps/jades/dr2/goods-s/images/"
        f"hlsp_jades_jwst_nircam_goods-s-deep_f{band}w_v2.0_drz.fits"
    )


def block(link, first, length):
    with requests.get(
        link,
        headers={"Range": f"bytes={first}-{first+length-1}"},
        timeout=140,
        stream=True,
    ) as r:
        if r.status_code != 206 or not r.headers["Content-Range"].startswith(
            f"bytes {first}-{first+length-1}/"
        ):
            raise ValueError((r.status_code, r.headers.get("Content-Range")))
        body = r.content
        assert len(body) == length
        return body


def read(band, cache):
    cache.mkdir(parents=True, exist_ok=True)
    f = cache / f"jades-{band}.fits"
    if not f.exists():
        link = url(band)
        header = io.BytesIO(block(link, 0, 65536))
        fits.Header.fromfile(header)
        h = fits.Header.fromfile(header)
        assert h["EXTNAME"] == "SCI" and h["BITPIX"] == -32 and h["BUNIT"] == "MJy/sr"
        w = WCS(h, fix=False)
        x, y = np.rint(w.all_world2pix([[53.15734, -27.77856]], 0)[0]).astype(int) - 512
        n = h["NAXIS1"]
        image = np.empty((1024, 1024), dtype=">f4")
        for i in range(0, 1024, 128):
            offset = header.tell() + 4 * ((y + i) * n + x)
            raw = block(link, offset, (127 * n + 1024) * 4)
            a = np.frombuffer(raw, dtype=">f4")
            image[i : i + 127] = a[: 127 * n].reshape(127, n)[:, :1024]
            image[i + 127] = a[127 * n :]
            print(band, i + 128, flush=True)
        view = w[y : y + 1024, x : x + 1024]
        fits.PrimaryHDU(image, header=view.to_header()).writeto(f)
    data, h = fits.getdata(f, header=True)
    sha = hashlib.sha256(data.astype(">f4").tobytes()).hexdigest()
    return data, WCS(h, fix=False), sha
