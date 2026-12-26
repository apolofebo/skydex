"""Optional exploratory PS1 scan. The detailed PS1 tests instead use measure.py."""

from pixels import *
import psf, json, io, requests, tempfile
from pathlib import Path

gaia = Path("screen_stars")
gaia.mkdir(exist_ok=True)
read_gaia = psf.refs


def stars(r):
    f = gaia / (str(int(r.mjd)) + ".tsv")
    if not f.exists():
        params = {
            "-source": "I/355/gaiadr3",
            "-c": f"{r.pta:.6f} {r.ptd:+.6f}",
            "-c.rm": "2",
            "-out": "Source,RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag,RUWE",
            "Gmag": "14..20",
            "-out.max": 700,
        }
        for host in ["vizier.cfa.harvard.edu", "vizier.cds.unistra.fr"]:
            try:
                x = requests.get(
                    f"https://{host}/viz-bin/asu-tsv", params=params, timeout=31
                )
                if x.ok and "RA_ICRS" in x.text:
                    f.write_bytes(x.content)
                    break
            except requests.RequestException:
                pass
    return f


def cut(r):
    saved = Path("warps", r.shortname + ".npz")
    if saved.exists():
        z = np.load(saved)
        h = fits.Header.fromstring(str(z["hdr"]))
        return z["stamp"], json.loads(str(z["row"])), WCS(h)
    reply = requests.get(r.archive, timeout=90)
    reply.raise_for_status()
    with fits.open(io.BytesIO(reply.content), memmap=False) as hd:
        h = hd[1].header
        w = WCS(h)
        x, y = w.all_world2pix([[r.pta, r.ptd]], 0)[0]
        if min(x, y, h["NAXIS1"] - x, h["NAXIS2"] - y) < 25:
            raise ValueError("edge")
        i, j = int(round(x)), int(round(y))
        rad = 372
        i0 = max(0, i - rad)
        j0 = max(0, j - rad)
        image = hd[1].section[j0 : j + rad + 1, i0 : i + rad + 1].astype("f4")
        m = dict(
            x=x - i0,
            y=y - j0,
            i0=i0,
            j0=j0,
            exp=h["EXPTIME"],
            mid=h["MJD-OBS"] + h["EXPTIME"] / 172800,
        )
        return image, m, WCS(w.to_header())


def trial(r, ref):
    a, m, w = cut(r)
    if not 25 < m["x"] < a.shape[1] - 25 or not 25 < m["y"] < a.shape[0] - 25:
        raise ValueError("edge")
    w.wcs.crpix -= np.array([m["i0"], m["j0"]])
    p = w.all_world2pix([[r.pta, r.ptd]], 0)[0]
    if not np.isfinite(section(a, *p)).all():
        raise ValueError("masked")
    t = SimpleNamespace(name="2026HT28", nm=r.shortname, mjd=m["mid"])
    psf.refs = lambda *args: read_gaia(ref)
    offset, tpl, num, scatter = prof(a, w, t, p, 4.9)
    x, y = p + offset[:2]
    i, j = round(x), round(y)
    d = int(min(i, j, a.shape[1] - i - 1, a.shape[0] - j - 1))
    square = a[j - d : j + d + 1, i - d : i + d + 1]
    u, v = w.all_pix2world([p + [1, 0], p + [0, 1]], 0).T
    cd = np.array([(u - r.pta) * np.cos(np.radians(r.ptd)), v - r.ptd]) * 3600
    row = SimpleNamespace(
        file="temp",
        fw=4.9 * offset[2],
        x=x,
        y=y,
        xx=cd[0, 0],
        xy=cd[0, 1],
        yx=cd[1, 0],
        yy=cd[1, 1],
    )
    with tempfile.TemporaryDirectory() as stage:
        np.savez(Path(stage, "temp.npz"), stamp=square, tpl=tpl)
        e, n, s, f, width, *_ = evalstamp(row, directory=stage)
    return [s, f, e, n, width]


if __name__ == "__main__":
    d = pd.read_csv("ps1_screen.csv")
    output = []
    for r in d.itertuples(index=False):
        try:
            values = trial(r, stars(r))
            status = "measured"
        except Exception as err:
            values = [np.nan] * 5
            status = str(err)[:100]
        output.append([r.shortname, status, *values])
    pd.DataFrame(
        output,
        columns=["shortname", "status", "sn", "forced", "east", "north", "width"],
    ).to_csv("live_screen.csv", index=False)
