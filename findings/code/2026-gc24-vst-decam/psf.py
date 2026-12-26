from pathlib import Path
import io, warnings, sys
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree

warnings.simplefilter("ignore", category=Warning)


def cent(img, x, y, fw):
    n = 10
    m = int(np.round(x))
    o = int(np.round(y))
    if min(m, o, img.shape[0] - o, img.shape[1] - m) <= n:
        return [np.nan] * 7
    p = img[o - n : o + n + 1, m - n : m + n + 1].astype(float)
    X, Y = np.meshgrid(np.arange(m - n, m + n + 1) - x, np.arange(o - n, o + n + 1) - y)
    p -= np.nanmedian(p)
    err = 1.4826 * np.nanmedian(abs(p))
    if not np.isfinite(p).all() or err == 0:
        return [np.nan] * 7
    width = fw / 2.355
    init = [0.0, 0.0, 1.0, np.max(p[np.hypot(X, Y) < 3]), 0.0]

    def calc(z):
        dx, dy, rel, amp, level = z
        return (
            amp * np.exp(-0.5 * ((X - dx) ** 2 + (Y - dy) ** 2) / (width * rel) ** 2)
            + level
            - p
        ).ravel() / err

    fit = least_squares(
        calc,
        init,
        bounds=([-4, -4, 0.55, -np.inf, -np.inf], [4, 4, 1.75, np.inf, np.inf]),
    )
    dx, dy, rel, amp, bg = fit.x
    return [
        x + dx,
        y + dy,
        np.hypot(dx, dy),
        rel,
        amp / err,
        amp * np.sqrt(np.pi) * width * rel / err,
        np.std(fit.fun),
    ]


def mad(x):
    return 1.4826 * np.nanmedian(abs(x - np.nanmedian(x)))


def refs(fname):
    t = [
        x for x in fname.read_text().splitlines() if not x.startswith("#") and x.strip()
    ]
    return pd.read_csv(
        io.StringIO("\n".join(t[:1] + t[3:])), sep="\t", dtype=str
    ).apply(pd.to_numeric, errors="coerce")


n = 10
Y, X = np.mgrid[-n : n + 1, -n : n + 1]
R = np.hypot(X, Y)


def section(im, x, y):
    i, j = round(x), round(y)
    return im[j - n : j + n + 1, i - n : i + n + 1].astype(float)


def prof(im, w, r, pos, fw):
    ga = refs(Path("refs") / (r.nm[:10] + ".tsv"))
    g = ga[(ga.RUWE < 1.4) & (ga.Gmag >= 16) & np.isfinite(ga.pmRA)]
    dt = (r.mjd - 57388.5) / 365.25
    ra = g.RA_ICRS + g.pmRA * dt / 3600000 / np.cos(np.radians(g.DE_ICRS))
    dec = g.DE_ICRS + g.pmDE * dt / 3600000
    pp = w.all_world2pix(np.c_[ra, dec], 0)
    dist = cKDTree(pp).query(pp, k=2)[0][:, 1]
    st = []
    patches = []
    for (x, y), sep in zip(pp, dist):
        if (
            sep < 15
            or np.hypot(x - pos[0], y - pos[1]) < 30
            or not (16 < x < im.shape[1] - 16 and 16 < y < im.shape[0] - 16)
        ):
            continue
        xx, yy, d, rel, pk, sn, sc = cent(im, x, y, fw)
        if not (d < 4 and sn > 18 and 0.6 < rel < 1.45 and pk < 400 and sc < 5):
            continue
        patch = section(im, xx, yy)
        p = map_coordinates(
            patch, [Y + n + (yy - round(yy)), X + n + (xx - round(xx))], mode="nearest"
        )
        p -= np.median(p[R > 7])
        p *= np.clip(8 - R, 0, 1)
        if p.sum() <= 0:
            continue
        st.append([xx - x, yy - y, rel])
        patches.append(p / p.sum())
    st = np.array(st)
    if len(st) < 5:
        raise ValueError((r.nm, "insufficient stars", len(st)))
    d = np.linalg.norm(st[:, :2] - np.median(st[:, :2], 0), axis=1)
    k = d < max(0.2, 3 * np.median(d))
    tpl = np.median(np.array(patches)[k], axis=0)
    registration = np.median(st[k], axis=0)
    # Remove the separate x and y shifts before reporting per-coordinate RMS.
    residuals = st[k, :2] - registration[:2]
    rms = np.sqrt(np.mean(residuals**2)) * 0.214
    return registration, tpl / tpl.sum(), k.sum(), rms


def render(tpl, u, v):
    return map_coordinates(tpl, [Y + n - v, X + n - u], order=3)


def scores(im, uv, tpl, mask):
    i, j = np.rint(uv).astype(int).T
    good = (i > n) & (i < im.shape[1] - n) & (j > n) & (j < im.shape[0] - n)
    x = i[good, None, None] + X
    y = j[good, None, None] + Y
    p = im[y, x].astype(float)
    dx, dy = (uv[good] - np.rint(uv[good])).T
    t = render(tpl, dx[:, None, None], dy[:, None, None])
    t -= t.mean(axis=(1, 2), keepdims=True)
    for v in (X, Y):
        t -= v * (t * v).sum(axis=(1, 2), keepdims=True) / (v * v).sum()
    a = np.full(len(i), np.nan)
    a[good] = (t * p).sum((1, 2)) / (t * t).sum((1, 2))
    bad = (mask[y, x][:, R <= 5] != 0).sum(1)
    a[good] = np.where(bad > 0, np.nan, a[good])
    return a, bad[0]
