from psf import *
import hashlib
from types import SimpleNamespace


def get(p, r):
    with fits.open(p) as h:
        w = WCS(h[1].header)
        im = h[1].data
        fw = h[1].header.get("FWHM", 4.1)
        pos = w.all_world2pix([[r.pta, r.ptd]], 0)[0]
        margin = min(pos[0], pos[1], 2045 - pos[0], 4093 - pos[1])
        if margin < 6:
            raise ValueError("edge " + str(round(margin, 1)))
        r.nm = r.key
        offset, template, num, scatter = prof(im, w, r, pos, fw)
        x, y = pos + offset[:2]
        i, j = round(x), round(y)
        rad = int(min(450, max(125, r.sx * 4 / 0.263)))
        square = np.full((rad * 2 + 1, rad * 2 + 1), np.nan, dtype=np.float32)
        x0, x1 = max(0, i - rad), min(i + rad + 1, im.shape[1])
        y0, y1 = max(0, j - rad), min(j + rad + 1, im.shape[0])
        square[y0 - j + rad : y1 - j + rad, x0 - i + rad : x1 - i + rad] = im[
            y0:y1, x0:x1
        ]
        u, v = w.all_pix2world(
            np.array([[pos[0] + 1, pos[1]], [pos[0], pos[1] + 1]]), 0
        ).T
        cd = np.array([(u - r.pta) * np.cos(np.radians(r.ptd)), v - r.ptd]) * 3600
        row = [
            r.name,
            r.key,
            p.stem,
            r.date,
            r.mjd,
            r.band,
            r.exposure,
            fw,
            r.pta,
            r.ptd,
            r.sx,
            r.sy,
            x,
            y,
            margin,
            num,
            scatter,
            *offset,
            *cd.flatten(),
            hashlib.sha256(im.astype("<f4").tobytes()).hexdigest(),
            r.md5sum,
        ]
        return row, square, template


names = "name key file date mjd band exp fw ra dec sx sy x y margin num scatter dx dy rel xx xy yx yy digest md5".split()


def project(row, candidates):
    cd = np.array([[row.xx, row.xy], [row.yx, row.yy]])
    x, y = np.linalg.inv(cd) @ candidates.T
    return np.c_[x + row.x - round(row.x), y + row.y - round(row.y)]


def evalstamp(row, offset=(0, 0), directory="measures"):
    z = np.load(Path(directory) / (row.file + ".npz"))
    t, im = z["tpl"], z["stamp"]
    d = im.shape[0] // 2
    u, v = project(row, np.array([offset]))[0]
    x, y = u + d, v + d
    if min(x, y, 2 * d - x, 2 * d - y) < 12:
        return [np.nan] * 9
    q = section(im, x, y)
    f = render(t, x - round(x), y - round(y))
    amp = ((q - q.mean()) * f).sum() / ((f - f.mean()) ** 2).sum()
    init = cent(im, x, y, row.fw)

    def fun(z):
        dx, dy, scale, bg = z
        model = render(t, dx + x - round(x), dy + y - round(y))
        return ((q - bg - scale * model) / noise)[R < 7]

    noise = mad(q)
    if not np.isfinite(q).all() or noise <= 0:
        return [np.nan] * 9
    res = least_squares(
        fun,
        [0, 0, amp, np.median(q)],
        bounds=([-4, -4, -np.inf, -np.inf], [4, 4, np.inf, np.inf]),
        loss="soft_l1",
        f_scale=2,
    )
    e, n = np.array([[row.xx, row.xy], [row.yx, row.yy]]) @ res.x[:2] + np.array(offset)
    sig = noise / np.sqrt(((f - f.mean()) ** 2).sum())
    return [
        e,
        n,
        res.x[2] / sig,
        amp / sig,
        init[3],
        init[5],
        np.median(abs(res.fun)),
        noise,
        res.x[2],
    ]


cats = "east north sn forced width gs med noise flux".split()
