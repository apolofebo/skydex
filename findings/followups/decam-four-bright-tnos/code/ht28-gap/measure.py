"""Retrieve the DECam CCDs and PS1 warps and repeat the stellar calibrations."""

from pixels import *
import psf, json, requests, time

cache = Path("cache")
raw = Path("raw")
original = psf.refs


def fetch(q):
    ps = q.site == "F51"
    path = raw / (q.key if ps else f"{q.key}-{int(q.hdu)}.fits")
    if not path.exists():
        url = (
            "https://ps1images.stsci.edu" + q.product
            if ps
            else f"https://astroarchive.noirlab.edu/api/retrieve/{q.md5}/?hdus=0,{int(q.hdu)}"
        )
        for trial in range(4):
            try:
                r = requests.get(url, timeout=120)
                r.raise_for_status()
                if not r.content.startswith(b"SIMPLE"):
                    raise ValueError("Missing FITS")
                path.write_bytes(r.content)
                break
            except (ValueError, requests.RequestException):
                if trial == 3:
                    raise
                time.sleep(3)
    return path


def warp(fn, q):
    with fits.open(fn, memmap=False) as z:
        h = z[1].header
        w = WCS(h)
        mt = h["MJD-OBS"] + h["EXPTIME"] / 172800
        assert abs(mt - q.mjd) < 1e-7
        pos = w.all_world2pix([[q.ra0, q.de0]], 0)[0]
        i, j = np.round(pos).astype(int)
        rad = int(min(i - 1, j - 1, h["NAXIS1"] - i - 1, h["NAXIS2"] - j - 1, 417))
        a = z[1].section[j - rad : j + rad + 1, i - rad : i + rad + 1].astype(float)
        p = pos - [i - rad, j - rad]
        w.wcs.crpix -= np.array([i - rad, j - rad])
        t = SimpleNamespace(name="2026HT28", nm=q.key, mjd=mt)
        offset, tpl, num, scatter = prof(a, w, t, p, 4.9)
        x, y = p + offset[:2]
        i, j = round(x), round(y)
        rad = int(min(i, j, a.shape[1] - i - 1, a.shape[0] - j - 1, 166))
        stamp = a[j - rad : j + rad + 1, i - rad : i + rad + 1].astype("f4")
        u, v = w.all_pix2world([p + [1, 0], p + [0, 1]], 0).T
        cd = np.array([(u - q.ra0) * np.cos(np.radians(q.de0)), v - q.de0]) * 3600
        row = [
            "2026HT28",
            q.key,
            q.id,
            q.group,
            mt,
            q.band,
            q.exp,
            4.9 * offset[2],
            q.ra0,
            q.de0,
            0,
            0,
            x,
            y,
            rad,
            num,
            scatter,
            *offset,
            *cd.flatten(),
            hashlib.sha256(fn.read_bytes()).hexdigest(),
            "",
        ]
        return row, stamp, tpl


def reduce_frame(q):
    f = cache / (q.id + ".npz")
    if not f.exists():
        path = fetch(q)
        psf.refs = lambda ignored: original(Path(q.gaia))
        if q.site == "F51":
            row, im, tpl = warp(path, q)
        else:
            v = SimpleNamespace(
                name="2026HT28",
                key=q.key,
                pta=q.ra0,
                ptd=q.de0,
                sx=20,
                sy=10,
                mjd=q.mjd,
                date=q.group,
                band=q.band,
                exposure=q.exp,
                md5sum=q.md5,
            )
            row, im, tpl = get(path, v)
            row[2] = q.id
        np.savez(f, row=json.dumps(row, default=float), stamp=im, tpl=tpl)
    r = SimpleNamespace(**dict(zip(names, json.loads(str(np.load(f)["row"])))))
    assert r.digest == q.sha256, q.id
    r0 = evalstamp(r, (q.pe, q.pn), directory=cache)
    e, n = r0[:2]
    return [
        q.id,
        r.num,
        r.scatter,
        r.fw,
        r.dx,
        r.dy,
        *r0,
        q.ra0 + e / 3600 / np.cos(np.radians(q.de0)),
        q.de0 + n / 3600,
    ]


if __name__ == "__main__":
    cache.mkdir(exist_ok=True)
    raw.mkdir(exist_ok=True)
    out = []
    for q in pd.read_csv("manifest.csv", float_precision="round_trip").itertuples(
        index=False
    ):
        out.append(reduce_frame(q))
        print(q.id, q.key, np.round(out[-1][6:10], 3), flush=True)
    pd.DataFrame(
        out,
        columns=[
            "id",
            "stars",
            "scatter",
            "fw",
            "chip_dx",
            "chip_dy",
            *cats,
            "ra",
            "dec",
        ],
    ).to_csv("photometry.csv", index=False)
