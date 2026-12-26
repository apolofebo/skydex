"""Re-measure precovery and off-time pixels at fixed centroids."""

import sys, os, hashlib, requests, warnings
from pathlib import Path
import pandas as pd, numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree

warnings.filterwarnings("ignore")
sec = 3600.0


def mad(x):
    return 1.4826 * np.nanmedian(abs(x - np.nanmedian(x)))


Y, X = np.mgrid[-10:11, -10:11]
R = np.hypot(X, Y)


def stars(im, w, p, cat, epoch, fw):
    yrs = (epoch - 57388.5) / 365.25
    xy = w.all_world2pix(
        np.c_[
            cat.RA_ICRS + cat.pmRA * yrs / 3.6e6 / np.cos(np.deg2rad(cat.DE_ICRS)),
            cat.DE_ICRS + cat.pmDE * yrs / 3.6e6,
        ],
        0,
    )
    sep = cKDTree(xy).query(xy, k=2)[0][:, 1]
    candidates = np.argsort(np.hypot(*(xy - p).T))
    accepted = []
    for j in candidates:
        if len(accepted) >= 65:
            break
        x, y = xy[j]
        u, v = np.rint([x, y]).astype(int)
        if not (
            15 < u < im.shape[1] - 15
            and 15 < v < im.shape[0] - 15
            and sep[j] > 20
            and np.hypot(x - p[0], y - p[1]) > 28
        ):
            continue
        a = im[v + Y, u + X].astype(float)
        a -= np.nanmedian(a[R > 7])
        noise = mad(a[R > 7])
        if not noise > 0 or not np.isfinite(a).all():
            continue
        s, t = x - u, y - v
        for _ in range(10):
            h = np.exp(-0.5 * ((X - s) ** 2 + (Y - t) ** 2) / (fw / 2.355) ** 2)
            b = h * a
            if b.sum() <= 0:
                break
            s, t = np.sum(X * b) / b.sum(), np.sum(Y * b) / b.sum()
        sn = b.sum() / noise / np.sqrt(np.sum(h * h))
        if not (20 < sn < 800 and np.hypot(u + s - x, v + t - y) < 3.5):
            continue
        q = map_coordinates(a, [10 + Y + t, 10 + X + s]) * np.clip(8 - R, 0, 1)
        if q.sum() > 0:
            accepted.append(
                [
                    u + s - x,
                    v + t - y,
                    q / q.sum(),
                    cat.Gmag.iloc[j] + 2.5 * np.log10(q.sum()),
                ]
            )
    if len(accepted) < 4:
        raise ValueError("Too few reference stars")
    e = np.array([a[:2] for a in accepted])
    d = np.linalg.norm(e - np.median(e, 0), axis=1)
    ok = d < max(0.3, 3 * np.median(d))
    tpl = np.median(np.array([a[2] for a in accepted])[ok], 0)
    zp = np.median(np.array([a[3] for a in accepted])[ok])
    return np.median(e[ok], 0), np.std(e[ok]) * 0.263, tpl / tpl.sum(), zp, ok.sum()


def measure(r, cat, path):
    with fits.open(path) as hd:
        im = hd[1].data
        h = hd[1].header
        w = WCS(h)
        fw = h.get("FWHM", 4.0)
        if not 1 < fw < 12:
            fw = 4.0
        p = w.all_world2pix([[r.pta, r.ptd]], 0)[0]
        d, scatter, tpl, zp, nref = stars(im, w, p, cat, r.mjd, fw)
        x, y = p + d
        u, v = np.rint([x, y]).astype(int)
        tpl = map_coordinates(tpl, [10 + Y - y + v, 10 + X - x + u])
        positive = tpl.copy()
        positive[R > 5] = 0
        positive = np.maximum(positive, 0)
        tpl -= tpl.mean()
        for z in X, Y:
            tpl -= z * (z * tpl).sum() / (z * z).sum()

        def amplitude(i, j):
            return (tpl * im[j[:, None, None] + Y, i[:, None, None] + X]).sum(
                (1, 2)
            ) / (tpl**2).sum()

        iy, ix = np.mgrid[-63:64:7, -63:64:7]
        k = (
            (np.hypot(ix, iy) > 14)
            & (ix + u > 10)
            & (iy + v > 10)
            & (ix + u < im.shape[1] - 11)
            & (iy + v < im.shape[0] - 11)
        )
        sky = amplitude(ix[k] + u, iy[k] + v)
        rms = mad(sky)
        jy, jx = np.mgrid[-3:4, -3:4]
        keep = np.hypot(jx, jy) < 2.6
        vals = amplitude(jx[keep] + u, jy[keep] + v) - np.nanmedian(sky)
        z = vals / rms
        t = np.nanargmax(z)

        def light(i, j):
            patch = im[j[:, None, None] + Y, i[:, None, None] + X].astype(float)
            sky = np.nanmedian(patch[:, R > 7], 1)
            return ((patch - sky[:, None, None]) * positive).sum((1, 2)) / (
                positive**2
            ).sum()

        bg = light(ix[k] + u, iy[k] + v)
        bg0 = np.nanmedian(bg)
        sig = mad(bg)
        f = light(jx[keep] + u, jy[keep] + v) - bg0
        center = f[len(z) // 2]
        return dict(
            core_flux=center,
            core_rms=sig,
            core=center / sig,
            core_peak=np.nanmax(f) / sig,
            sha256=hashlib.sha256(im.astype("<f4").tobytes()).hexdigest(),
            fw=fw * 0.263,
            nref=nref,
            scatter=scatter,
            dx=d[0],
            dy=d[1],
            zp=zp,
            flux=vals[len(z) // 2],
            rms=rms,
            forced=z[len(z) // 2],
            nearmax=z[t],
            radius=np.hypot(jx[keep][t], jy[keep][t]) * 0.263,
        )


def crops(df, imgs):
    # Native pixels around the Gaia-corrected candidate location.
    y, x = np.mgrid[-17:18, -17:18]
    a = {"dx_pix": x.ravel(), "dy_pix": y.ravel()}
    for key, label in [
        ("tu1829050.fits.fz", "off_2013_i"),
        ("c4d_210423_083426", "on_2021_i"),
    ]:
        r = df[df.key == key].iloc[0]
        with fits.open(imgs / f"{key}-{r.i}.fits") as h:
            p = WCS(h[1].header).all_world2pix([[r.pta, r.ptd]], 0)[0] + [r.dx, r.dy]
            u, v = np.rint(p).astype(int)
            a[label] = h[1].data[v + y, u + x].astype(float).ravel()
    return pd.DataFrame(a)


def replay():
    os.chdir(Path(__file__).resolve().parent)
    online = "--tables" not in sys.argv
    imgs = Path("chips")
    if online:
        imgs.mkdir(exist_ok=True)
    df = pd.read_csv("measurements.csv")
    stars = pd.read_csv("references.csv")
    cut = pd.read_csv("mb349_pixels.csv")
    assert cut.shape == (1225, 4) and np.isfinite(cut.values).all()
    for r in df.itertuples(index=False):
        assert (
            abs(r.forced - r.flux / r.rms) < 1e-6
            and abs(r.core - r.core_flux / r.core_rms) < 1e-6
        )
        assert r.nearmax >= r.forced and r.core_peak >= r.core
        if not online:
            continue
        p = imgs / f"{r.key}-{r.i}.fits"
        if not p.exists():
            z = requests.get(r.url, timeout=130)
            z.raise_for_status()
            p.write_bytes(z.content)
        m = measure(r, stars[stars.on == r.on], p)
        assert m["sha256"] == r.sha256
        assert (
            abs(m["core"] - r.core) < 0.01 and abs(m["core_peak"] - r.core_peak) < 0.01
        )
        assert (
            abs(m["forced"] - r.forced) < 0.01 and abs(m["nearmax"] - r.nearmax) < 0.01
        )
    if online:
        assert np.allclose(cut.values, crops(df, imgs).values, rtol=1e-7)
    for r in pd.read_csv("controls.csv").itertuples(index=False):
        a = df[df.on == r.on].set_index("key")
        src = a.loc[r.on]
        b = a.loc[r.off]
        assert abs(src.mjd - b.mjd) > 6 and abs(r.delta_days - b.mjd + src.mjd) < 1e-6
        assert (src.pta, src.ptd) == (b.pta, b.ptd) and r.off not in set(df.on)
        assert abs(src.core - r.on_core) < 0.01 and abs(b.core - r.off_core) < 0.01
        assert (
            abs(b.nearmax - r.off_peak) < 0.01 and abs(b.core_peak - r.core_max) < 0.01
        )
        assert (
            abs(
                src.core_flux * 10 ** (0.4 * (b.zp - src.zp)) / b.core_rms
                - r.core_expect
            )
            < 0.01
        )
        assert abs(src.flux * 10 ** (0.4 * (b.zp - src.zp)) / b.rms - r.expected) < 0.01
        assert (
            abs(r.off_score - b.forced) < 0.01 and abs(r.on_score - src.forced) < 0.01
        )
    print(
        len(df),
        "image measurements checked" if online else "tabulated measurements checked",
    )


if __name__ == "__main__":
    replay()
