"""Independent aperture reductions on the same TESS exposures as QLP."""

from pathlib import Path
import zipfile, hashlib, io
import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import get_body_barycentric, SkyCoord
from astropy.constants import c
import astropy.units as u
import replay as r
from more import peers


def process(z):
    f = Path(z.path)
    sector, sid = map(int, f.stem[1:].split("-"))
    tic = next(k for k, v in peers.items() if v[0] == sid)
    if not f.exists():
        res = requests.get(z.URL, timeout=120)
        res.raise_for_status()
        with zipfile.ZipFile(io.BytesIO(res.content)) as arc:
            f.write_bytes(
                arc.read(next(k for k in arc.namelist() if k.endswith(".fits")))
            )
    if hashlib.sha256(f.read_bytes()).hexdigest() != z.sha256:
        print(f, "check for regenerated FITS metadata")
    g = r.targets().query("source_id==@sid").iloc[0]
    r.F = float(r.readtab(f"gaia_{sid}.tsv")[0]["Freq"])
    r.P = 1 / r.F
    q = (
        pd.read_csv("timings.csv")
        .query("tic==@tic and sector==@sector and harmonics==10")
        .iloc[0]
    )
    b = q.raw_s
    with fits.open(f) as hd:
        x0, y0 = WCS(hd[2].header).all_world2pix([[g.ra_gaia, g.dec_gaia]], 0)[0]
        d = hd[1].data
        m = (
            (d.QUALITY == 0)
            & np.isfinite(d.TIME)
            & np.isfinite(d.FLUX).all(axis=(1, 2))
        )
        t, cube, corr = (arr[m].astype(float) for arr in [d.TIME, d.FLUX, d.TIMECORR])
    grid = np.linspace(t.min(), t.max(), 100)
    earth = get_body_barycentric(
        "earth", Time(grid, format="jd", scale="tdb", val2=2457000.0)
    )
    v = SkyCoord(g.ra_gaia * u.deg, g.dec_gaia * u.deg).cartesian.xyz
    t = t + np.interp(t, grid, (v @ (earth.xyz / c)).to_value(u.day)) - corr
    yy, xx = np.mgrid[:5, :5]
    distance = np.hypot(xx - round(x0), yy - round(y0))
    a = cube - np.median(cube[:, distance > 2], axis=1)[:, None, None]
    ph = abs(((t - 2000 - b / 86400) * r.F + 0.25) % 0.5 - 0.25)
    im = np.median(a[ph > 0.16], axis=0) - np.median(a[ph < 0.035], axis=0)
    dx, dy = [
        np.sum(im.clip(min=0) * coord) / im.clip(min=0).sum()
        for coord in [xx - x0, yy - y0]
    ]
    qdata = fits.getdata(next(Path("phot").glob(f"*s{sector:04d}-*{tic}_*.fits")))
    valid = (qdata.QUALITY == 0) & np.isfinite(qdata.TIME + qdata.DET_FLUX)
    qt = qdata.TIME[valid]
    j = np.searchsorted(t, qt)
    j = np.where(
        abs(t[j.clip(0, len(t) - 1)] - qt) < abs(t[(j - 1).clip(0, len(t) - 1)] - qt),
        j,
        j - 1,
    ).clip(0, len(t) - 1)
    ok = abs(t[j] - qt) < 0.001
    print(
        "timediff sec",
        np.percentile((t[j[ok]] - qt[ok]) * 86400, [1, 50, 99]),
        "common",
        ok.sum(),
        len(qt),
    )
    for rad in [0, 1, 1.5]:
        flux = np.sum(a[:, distance <= rad], axis=1)
        norm = (
            pd.Series(flux, index=pd.to_timedelta(t, unit="D"))
            .rolling("1D", center=True, min_periods=10)
            .median()
        )
        v1, d1, d2 = r.measured(t, flux / norm.to_numpy())
        vraw = r.measured(t, flux / np.median(flux))[0]
        vmatch = r.measured(t[j[ok]], flux[j[ok]] / np.median(flux[j[ok]]))[0]
        vqlp = r.measured(
            qt[ok], qdata.DET_FLUX[valid][ok] / np.median(qdata.DET_FLUX[valid][ok])
        )[0]
        yield dict(
            raw=vraw,
            matched=vmatch,
            qlp_matched=vqlp,
            tic=tic,
            sector=sector,
            n=len(t),
            x=x0,
            y=y0,
            dx=dx,
            dy=dy,
            centroid_offset=np.hypot(dx, dy),
            radius=rad,
            qlp=b,
            pixel=v1,
            d1=d1,
            d2=d2,
        )


if __name__ == "__main__":
    out = pd.DataFrame(
        [i for z in pd.read_csv("pixels.csv").itertuples() for i in process(z)]
    )
    out.to_csv("apertures.csv", index=False)
    print(out.round(4).to_string(index=False))
