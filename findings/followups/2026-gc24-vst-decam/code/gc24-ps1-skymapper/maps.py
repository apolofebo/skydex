"""Rebuild a frozen-position comparison from archived warps and small cutouts."""

import numpy as np, pandas as pd
from astropy.wcs import WCS
from astropy.io import fits
from scipy.ndimage import gaussian_filter, map_coordinates
from pathlib import Path
import hashlib, requests, io, sys


def field(r, cache):
    if r.site == "Q55":
        f = cache / (r.id + ".fits")
    else:
        f = cache / "ps" / "pixels" / (r.id[1:] + ".npz")
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        a = requests.get(r.url, timeout=120)
        a.raise_for_status()
        digest = hashlib.sha256(a.content).hexdigest()
        assert digest == r.sha256, r.id
        if r.site == "Q55":
            f.write_bytes(a.content)
        else:
            with fits.open(io.BytesIO(a.content)) as h:
                hdr = h[1].header
                x, y = np.rint(
                    WCS(hdr).all_world2pix([[r.center_ra, r.center_dec]], 0)[0]
                ).astype(int)
                np.savez_compressed(
                    f,
                    header=hdr.tostring(),
                    cx=x,
                    cy=y,
                    im=h[1].section[y - 150 : y + 151, x - 150 : x + 151],
                    sha256=digest,
                )
    if r.site == "Q55":
        assert hashlib.sha256(f.read_bytes()).hexdigest() == r.sha256
        a, h = fits.getdata(f, header=True)
        return a.astype(float), WCS(h), np.zeros(2)
    with np.load(f) as p:
        assert str(p["sha256"]) == r.sha256
        return (
            p["im"].astype(float),
            WCS(fits.Header.fromstring(str(p["header"]))),
            np.array([p["cx"], p["cy"]]) - 150,
        )


def response(a, s):
    ok = np.isfinite(a)

    def blur(w):
        wt = gaussian_filter(ok.astype(float), w)
        return gaussian_filter(np.where(ok, a, 0), w) / np.maximum(wt, 1e-6), wt

    x, u = blur(s)
    b, v = blur(3 * s)
    return x - b, ((u > 0.999) & (v > 0.90)).astype(float)


def shifts():
    rng = np.random.default_rng(93277)
    phi = rng.uniform(0, 2 * np.pi, 4095)
    r = np.sqrt(rng.uniform(6**2, 28**2, len(phi)))
    return np.vstack([[0.0, 0.0], np.c_[r * np.cos(phi), r * np.sin(phi)]])


def evaluate(r, cache):
    a, w, corner = field(r, cache)
    if not np.isfinite(a).any():
        return "blank"
    scale = np.array([3600 * np.cos(np.deg2rad(r.dec0)), 3600])
    loc = np.array([r.ra0, r.dec0])
    xy = w.all_world2pix(loc[None], 0)[0]
    transform = w.all_world2pix(loc + np.diag(1 / scale), 0) - xy
    v, valid = response(a, r.fwhm_pix / 2.355)

    def measure(sh):
        pts = (xy - corner + sh @ transform).T[::-1]
        good = map_coordinates(valid, pts, order=1) > 0.999
        return np.where(good, map_coordinates(v, pts, order=1), np.nan)

    offsets = shifts()
    dy = (np.array([r.ra1, r.dec1]) - loc) * scale
    h = np.arange(40, -41, -1) * 0.1
    u, b = np.meshgrid(h, h)
    grid = np.c_[u.ravel(), b.ravel()]
    results = []
    for delta in (np.zeros(2), dy, (np.array([r.ra2, r.dec2]) - loc) * scale):
        vals = measure(offsets + delta)
        if len(results) == 2 and (
            not np.isfinite(vals[0]) or np.isfinite(vals).sum() < 384
        ):
            return results
        if not np.isfinite(vals[0]):
            return "masked"
        if np.isfinite(vals).sum() < 384:
            return "edge"
        avg = np.nanmedian(vals[1:])
        sc = 1.4826 * np.nanmedian(abs(vals[1:] - avg))
        if sc <= 0:
            return "flat"
        results.append(
            (
                np.clip((vals - avg) / sc, -4, 4),
                np.clip((measure(grid + delta) - avg) / sc, -4, 4).reshape(81, 81),
            )
        )
    return results


def run(cache):
    data = pd.read_csv("visits.csv")
    allvals = {}
    graphics = {}
    rec = []
    for r in data.itertuples():
        v = evaluate(r, cache)
        y = dict(id=r.id, night=r.night, band=r.band, site=r.site, exp=r.exptime)
        if isinstance(v, str):
            y["status"] = v
        else:
            y["status"] = "used"
            for k, (a, g) in enumerate(v):
                allvals[f"{r.id}_{k}"] = a
                graphics[f"{r.id}_{k}"] = g
                y[f"z{k}"] = a[0]
                y[f"valid{k}"] = np.isfinite(a[1:]).sum()
        rec.append(y)
    pd.DataFrame(rec).to_csv("responses.csv", index=False, float_format="%.8g")
    np.savez_compressed(cache / "arrays.npz", **allvals)
    np.savez_compressed(cache / "grid.npz", **graphics)


if __name__ == "__main__":
    run(Path(sys.argv[1]))
