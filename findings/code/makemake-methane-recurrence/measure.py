"""Rebuild the spectra and continuum-subtracted spatial maps from the verified cubes."""

import warnings

import numpy as np
import pandas as pd
from get import ROOT, TABLE, WORK, digest
from scipy.ndimage import gaussian_filter

from replay import masks


def center(im):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        q = np.nan_to_num(np.nanmedian(im[1:-1], axis=0), nan=0.0)
    y, x = np.indices(q.shape)
    py, px = np.unravel_index(gaussian_filter(q, 0.8).argmax(), q.shape)
    for _ in range(8):
        weights = np.exp(-((y - py) ** 2 + (x - px) ** 2) / (2 * 1.2**2)) * np.maximum(
            q, 0.0
        )
        px, py = (
            (weights * x).sum() / weights.sum(),
            (weights * y).sum() / weights.sum(),
        )
    return px, py


def process(row):
    h = np.load(WORK / (row.key + ".npz"))
    raw, w = h["im"], h["w"]
    assert digest(raw) == row.sci_sha256
    y, x = np.indices(raw.shape[1:])
    if row.sky:
        px, py = x.mean(), y.mean()
    else:
        px, py = center(raw)
    x, y = x - px, y - py
    d = np.hypot(x, y)
    band = (w >= 3.18) & (w <= 3.44)
    w = w[band]
    cube = raw[band].astype(float) * 1e12 * np.deg2rad(0.1 / 3600) ** 2
    bg = np.nanmedian(cube[:, (d >= 6) & (d < 10)], axis=1)
    cube = cube - bg[:, None, None]
    data = dict(key=row.key, um=w, sky_per_pix=bg)

    def add(name, ap):
        z = cube[:, ap]
        data[name] = np.nansum(z, axis=1)
        data[name + "_bad"] = np.count_nonzero(~np.isfinite(z), axis=1)

    for r in [1.5, 2.2, 3.0]:
        add("r%d" % round(10 * r), d < r)
    if not row.sky:
        dx, dy = -row.east_mas / 100, row.north_mas / 100
        moon = np.hypot(x - dx, y - dy)
        add("moon", moon < 1.4)
        add("core", d < 1.4)
        for n, angle in enumerate(np.arange(12) * np.pi / 6):
            add(
                "offset%d" % n,
                np.hypot(x - 8 * np.cos(angle), y - 8 * np.sin(angle)) < 2.2,
            )
    spec = pd.DataFrame(data)
    stamp = None
    if row.key in ("jw3", "jw4", "jw5", "jw6"):
        a = (abs(x) < 5.5) & (abs(y) < 5.5)
        q, r = masks(w)
        fl = cube[:, a]
        stamp = pd.DataFrame(
            dict(
                key=row.key,
                dx=x[a],
                dy=y[a],
                Q=q @ fl,
                other=r @ fl,
                local=np.nanmean(fl[(w > 3.25) & (w < 3.37)], axis=0),
            )
        )
    return spec, stamp


if __name__ == "__main__":
    spectra, stamps = zip(*(process(row) for row in pd.read_csv(TABLE).itertuples()))
    s = pd.concat(spectra)
    print(s[["key", "r22_bad", "r30_bad"]].groupby("key").max())
    s[
        ["key", "um", "r15", "r22", "r30", "r22_bad", "sky_per_pix", "moon", "core"]
    ].to_csv(ROOT / "spectra.csv", index=False, float_format="%.12g")
    s.loc[
        s["key"].isin(["jw3", "jw4", "jw5", "jw6"]),
        ["key", "um"] + [f"offset{i}" for i in range(12)],
    ].to_csv(ROOT / "offsets.csv", index=False, float_format="%.12g")
    pd.concat(stamps).to_csv(ROOT / "stamps.csv", index=False, float_format="%.12g")
