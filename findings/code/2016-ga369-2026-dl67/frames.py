"""Build the pixel tests with no target recentering."""

from psf import *
import json, requests, hashlib, sys
from types import SimpleNamespace
from scipy.ndimage import gaussian_filter
from pathlib import Path


def fetch(r, cache):
    f = cache / (r.key + ".fits")
    if not f.exists():
        a = requests.get(r.url, timeout=160)
        a.raise_for_status()
        assert a.content.startswith(b"SIMPLE")
        f.write_bytes(a.content)
    with fits.open(f) as h:
        a = h[1].data
        hdr = h[1].header
        t = h[0].header["MJD-OBS"] + h[0].header["EXPTIME"] / 172800
        assert abs(r.mjd - t) < 1.0e-8 and hdr["EXTNAME"] == r.ext
        assert hashlib.sha256(a.astype("<f4").tobytes()).hexdigest() == r.sha256
        return a, WCS(hdr), hdr.get("FWHM", 4.0)


def measure(r, cache):
    im, w, fw = fetch(r, cache)
    pt = np.array([r.ra, r.dec])
    p = w.all_world2pix([pt], 0)[0]
    # The archive affine geometry is fixed at the prediction. Offsets are east and north in arcsec.
    scale = np.array([3600 * np.cos(np.radians(r.dec)), 3600.0])
    mat = w.all_world2pix(pt + np.diag(1 / scale), 0) - p
    v, tpl, ct, sc = prof(im, w, SimpleNamespace(nm=r.key, mjd=r.mjd), p, fw)
    p += v[:2]
    rng = np.random.default_rng(9342)
    angle = rng.uniform(0, 2 * np.pi, 2047)
    rad = np.sqrt(rng.uniform(4**2, 20**2, len(angle)))
    samples = np.vstack(([0.0, 0.0], np.c_[rad * np.cos(angle), rad * np.sin(angle)]))
    val, _ = scores(im, p + samples @ mat, tpl, ~np.isfinite(im))
    m = np.nanmedian(val[1:])
    sd = mad(val[1:])
    z = (val - m) / sd
    xx, yy, dist, rel, pk, sn, scat = cent(im, *p, fw)
    ra, dec = w.all_pix2world([np.array([xx, yy]) - v[:2]], 0)[0]
    off = np.hypot(*((np.array([ra, dec]) - pt) * scale))
    # Common orientation. Only interpolate a local section.
    g = np.arange(40, -41, -1) * 0.2
    u, b = np.meshgrid(g, g)
    pix = p + np.c_[u.ravel(), b.ravel()] @ mat
    x0, y0 = np.rint(p).astype(int) - 36
    box = im[y0 : y0 + 73, x0 : x0 + 73].astype(float)
    sky = map_coordinates(box, (pix - [x0, y0]).T[::-1], order=1, cval=np.nan).reshape(
        81, 81
    )
    sky = (sky - np.nanmedian(sky)) / mad(sky)
    row = dict(
        key=r.key,
        night=r.key[4:10],
        x=p[0],
        y=p[1],
        fw=fw,
        ref=ct,
        scatter=sc,
        shiftx=v[0],
        shifty=v[1],
        z=z[0],
        ge=sum(z[1:] >= z[0]),
        valid=np.isfinite(z[1:]).sum(),
        ra_fit=ra,
        dec_fit=dec,
        offset=off,
        width=rel,
        snr_proxy=sn,
    )
    return row, z, sky


def main(cache):
    cache.mkdir(exist_ok=True, parents=True)
    store = cache / "checks"
    store.mkdir(exist_ok=True)
    results = []
    stamps = {}
    values = {}
    for r in pd.read_csv("images.csv").itertuples():
        f = store / (r.key + ".npz")
        if not f.exists():
            row, z, sky = measure(r, cache)
            np.savez(f, summary=json.dumps(row, default=float), z=z, sky=sky)
        obj = np.load(f)
        row = json.loads(str(obj["summary"]))
        print(
            row["key"],
            round(row["z"], 2),
            round(row["offset"], 3),
            round(row["width"], 2),
            row["ref"],
            flush=True,
        )
        results.append(row)
        stamps[r.key] = obj["sky"].ravel()
        values[r.key] = obj["z"]
    pd.DataFrame(results).to_csv("outcomes.csv", index=False, float_format="%.13g")
    pd.DataFrame(values).to_csv("offsets.csv", index=False, float_format="%.5g")
    for j in range(0, len(stamps), 9):
        pd.DataFrame({k: stamps[k] for k in list(stamps)[j : j + 9]}).to_csv(
            f"pixels_{j//9}.csv", index=False, float_format="%.3f"
        )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
