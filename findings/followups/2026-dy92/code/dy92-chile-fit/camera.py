"""Independent reduction using adaptive moments and locally weighted star offsets."""

import warnings, hashlib, io, requests
from pathlib import Path
import pandas as pd, numpy as np
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree

warnings.simplefilter("ignore", FITSFixedWarning)


def mad(a):
    return 1.4826 * np.median(abs(a - np.median(a)))


def load(t, cache):
    f = cache / (t.key + ".fits")
    if not f.exists():
        response = requests.get(t.url, timeout=180)
        response.raise_for_status()
        f.write_bytes(response.content)
    with fits.open(f) as h:
        im = h[1].data.astype("<f4")
        assert hashlib.sha256(im.tobytes()).hexdigest() == t.sha256
        assert h[1].header["EXTNAME"] == t.ext
        hdr = h[0].header
        assert abs(t.mjd - hdr["MJD-OBS"] - hdr["EXPTIME"] / 172800) < 2e-8
        return im, WCS(h[1].header), h[1].header["FWHM"], hdr["EXPTIME"]


def stars(t, im, w, fw):
    lines = [
        s
        for s in Path("refs/" + t.key[:10] + ".tsv").read_text().splitlines()
        if s and not s.startswith("#")
    ]
    x = pd.read_csv(io.StringIO("\n".join(lines[:1] + lines[3:])), sep="\t", dtype=str)
    ids = x.Source.astype(str).str.strip()
    g = x.apply(pd.to_numeric, errors="coerce")
    dt = (t.mjd - 57388.5) / 365.25
    a = g.RA_ICRS + dt * g.pmRA / 3.6e6 / np.cos(np.radians(g.DE_ICRS))
    d = g.DE_ICRS + dt * g.pmDE / 3.6e6
    ga = w.all_world2pix(np.c_[a, d], 0)
    ok = np.isfinite(ga).all(1)
    sep = np.zeros(len(x))
    sep[ok] = cKDTree(ga[ok]).query(ga[ok], k=2)[0][:, 1]
    ok &= (
        (sep > 19)
        & (g.Gmag.values > 15.5)
        & (g.RUWE.values < 1.4)
        & (np.minimum(ga, im.shape[::-1] - ga).min(1) > 19)
    )
    ok &= np.hypot(*(ga - [t.x, t.y]).T) > 40
    frames = []
    records = []
    Y, X = np.mgrid[-14:15, -14:15]
    for k in np.flatnonzero(ok):
        p = ga[k]
        c = np.rint(p).astype(int)
        z = im[c[1] + Y, c[0] + X].astype(float)
        if not np.isfinite(z).all():
            continue
        r = np.hypot(X, Y)
        noise = mad(z[r > 11])
        z -= np.median(z[r > 11])
        if noise <= 0 or z.max() > 600 * noise or z[r < 4].max() < 8 * noise:
            continue
        # Gaussian-weighted first moments. No target information enters this fit.
        dx, dy = p - c
        for j in range(9):
            r = np.hypot(X - dx, Y - dy)
            u = z * np.exp(-0.5 * (r / (0.55 * fw)) ** 2)
            if u.sum() <= 0:
                break
            dx, dy = [(v * u).sum() / u.sum() for v in (X, Y)]
        shift = c + [dx, dy] - p
        if np.linalg.norm(shift) > 2.5 or u.sum() < noise * 40:
            continue
        tile = map_coordinates(z, [Y + 14 + dy, X + 14 + dx], order=3)
        r = np.hypot(X, Y)
        tile *= np.clip(10 - r, 0, 1)
        if tile.sum() <= noise * 200:
            continue
        frames.append(tile / tile.sum())
        records.append([t.key, ids[k], g.Gmag.iloc[k], *p, *shift, tile.sum(), noise])
    s = pd.DataFrame(records, columns="key star G x y dx dy flux noise".split())
    e = s[["dx", "dy"]].values
    s["distance"] = np.linalg.norm(s[["x", "y"]].values - [t.x, t.y], axis=1)
    r = np.linalg.norm(e - np.median(e, 0), axis=1)
    good = r < max(0.35, 3.5 * np.median(r))
    assert good.sum() >= 5, (t.key, len(s), sum(good))
    wgt = 1 / (1 + (s.distance.values / 650) ** 2)
    wgt *= good
    s["weight"] = wgt
    shift = np.average(e, axis=0, weights=wgt)
    se = (e - shift) * 0.263
    s["loo_arcsec"] = np.linalg.norm(se, axis=1) / (1 - wgt / wgt.sum())
    tpl = np.median(np.array(frames)[good], axis=0)
    tpl *= np.clip(9 - rad(29), 0, 1)
    return shift, tpl / tpl.sum(), s


def rad(n):
    x = np.arange(n) - n // 2
    return np.hypot(x[:, None], x)


def scales(stars, rows):
    # Compute each relative throughput against matched Gaia star aperture fluxes.
    f = (
        stars[stars.weight > 0]
        .pivot(index="star", columns="key", values="flux")
        .reindex(columns=rows.key)
    )
    scales = np.zeros(len(rows))
    ncal = np.zeros(len(rows), int)
    for band, g in rows.groupby("band"):
        scale = np.zeros(len(g))
        for iteration in range(10):
            logf = np.log(f[g.key].dropna(how="all"))
            logf = logf.loc[logf.count(1) >= 2]
            med = (logf - scale).median(axis=1)
            scale = logf.sub(med, axis=0).median().to_numpy()
            scale -= np.median(scale)
        scales[g.index] = np.exp(scale)
        ncal[g.index] = logf.count().to_numpy()
    assert np.isfinite(scales).all()
    return scales, ncal


def stamp(im, w, shift, pt, k):
    # Common celestial frame, 0.263 arcsec. East left, north up.
    sc = [3600 * np.cos(np.radians(pt[1])), 3600]
    p = w.all_world2pix([pt], 0)[0]
    mat = w.all_world2pix(pt + np.diag(1 / np.array(sc)), 0) - p
    mat *= np.array([[-0.263], [-0.263]])
    p += shift
    if np.minimum(p, im.shape[::-1] - p).min() < k + 5:
        return None
    Y, X = np.mgrid[-k : k + 1, -k : k + 1]
    u = p + np.c_[X.ravel(), Y.ravel()] @ mat
    left = np.floor(u.min(0) - 3).astype(int)
    right = np.ceil(u.max(0) + 4).astype(int)
    cut = im[left[1] : right[1], left[0] : right[0]].astype(float)
    a = map_coordinates(cut, (u - left).T[::-1], order=3, cval=np.nan).reshape(Y.shape)
    if not np.isfinite(a).all():
        return None
    return a - np.median(a), mat


def extract(cache=Path("cache")):
    cache.mkdir(exist_ok=True)
    d = pd.read_csv("images.csv", float_precision="round_trip")
    allstars = []
    cal = []
    out = {}
    for i, t in enumerate(d.itertuples(index=False)):
        im, w, fw, ex = load(t, cache)
        v, psf, s = stars(t, im, w, fw)
        allstars.append(s)
        cal.append([t.key, fw, ex, *v, sum(s.weight > 0), s[s.weight > 0].loo_arcsec.median()])
        print(i, t.key, *np.round(cal[-1][1:], 3), flush=True)
        for j, r in enumerate(d.itertuples(index=False)):
            if r.band != t.band:
                continue
            if r.band != "g" and d[d.band.eq(r.band)].index[0] != j:
                continue
            k = {"g": 64, "N708": 24, "N540": 74, "VR": 72}[r.band]
            if r.band == "N708":
                pt = d[d.band == "N708"][["ra", "dec"]].values.mean(0)
            else:
                pt = np.array([r.ra, r.dec])
            a = stamp(im, w, v, pt, k)
            if a is None:
                continue
            cut, mat = a
            Y, X = np.mgrid[-13:14, -13:14]
            tpl = map_coordinates(
                psf, (np.c_[X.ravel(), Y.ravel()] @ mat).T[::-1] + 14, order=3
            ).reshape(X.shape)
            out[f"d{i}_{j}"] = cut
            out[f"p{i}_{j}"] = tpl / tpl.sum()
    ss = pd.concat(allstars)
    ss.to_csv("stars.csv", index=False, float_format="%.9g")
    row = pd.DataFrame(cal, columns="key fwhm exptime dx dy nstar loo_median".split())
    row["throughput"], row["ncal"] = scales(ss, d)
    row.to_csv("camera.csv", index=False, float_format="%.11g")
    np.savez(cache / "tiles.npz", **out)


if __name__ == "__main__":
    extract()
