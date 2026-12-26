from psf import *


def norm(v):
    return np.linalg.norm(v, axis=-1)


def calib(w, im, r):
    ga = refs(Path("refs") / (r.nm[:10] + ".tsv"))
    g = ga[(ga.RUWE < 1.4) & (ga.Gmag >= 16) & np.isfinite(ga.pmRA)]
    dt = (r.mjd - 57388.5) / 365.25
    ra = g.RA_ICRS + g.pmRA * dt / 3600000 / np.cos(np.radians(g.DE_ICRS))
    dec = g.DE_ICRS + g.pmDE * dt / 3600000
    pp = w.all_world2pix(np.c_[ra, dec], 0)
    st = []
    for (x, y), iid in sorted(
        zip(pp, g.index), key=lambda z: np.hypot(z[0][0] - r.x, z[0][1] - r.y)
    ):
        if np.hypot(x - r.x, y - r.y) > 1120 or not (
            12 < x < im.shape[1] - 12 and 12 < y < im.shape[0] - 12
        ):
            continue
        if len(st) >= 70:
            break
        xx, yy, d, rel, pk, sn, sc = cent(im, x, y, r.fw)
        if d < 4 and sn > 15 and 0.6 < rel < 1.45 and pk < 400 and sc < 6:
            st.append([x, y, xx - x, yy - y])
    st = np.array(st)
    if len(st) < 4:
        return np.zeros(2), 0, np.nan
    vals = st[:, 2:]
    keep = norm(vals - np.median(vals, 0)) < 1.0
    for _ in range(2):
        center = np.median(vals[keep], axis=0)
        d = norm(vals - center)
        keep = d < max(0.15, 3.0 * np.median(d[keep]))
    y = vals[keep]
    return (
        np.median(y, axis=0),
        len(y),
        np.sqrt(np.mean((y - np.median(y, axis=0)) ** 2)) * 0.263,
    )


table = pd.read_csv("decam.csv")
for r in table.itertuples():
    with fits.open(r.file) as h:
        w = WCS(h[1].header)
        x, y = w.all_world2pix([[r.predra, r.preddec]], 0)[0]
        starfield = pd.Series(
            dict(
                nm=r.nm.replace("c4d_210426", "gc4_210426"),
                mjd=r.mjd,
                x=x,
                y=y,
                fw=r.fw,
            )
        )
        shift, n, sc = calib(w, h[1].data, starfield)
        xx, yy, dr, rel, pk, sn, scatter = cent(
            h[1].data, x + shift[0], y + shift[1], r.fw
        )
        ra, dec = w.all_pix2world([[xx - shift[0], yy - shift[1]]], 0)[0]
        print(r.nm, n, ra, dec, sn, rel, sc)
        assert np.max(np.abs([ra - r.ra, dec - r.dec])) < 0.001 / 3600
        assert r.selected == (sn > 3 and rel > 0.70 and sc < 0.15)
