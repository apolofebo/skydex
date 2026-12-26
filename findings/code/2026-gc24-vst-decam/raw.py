from psf import *
from scipy.ndimage import maximum_filter, gaussian_filter, median_filter
from astropy.time import Time


def stars(r):
    nm = Time(r.mjd, format="mjd").strftime("%Y%m%d")
    g = refs(Path("refs") / (nm + ".tsv"))
    g = g[(g.RUWE < 1.5) & np.isfinite(g.pmRA) & (g.Gmag < 19.8)]
    dt = (r.mjd - 57388.5) / 365.25
    return np.c_[
        (g.RA_ICRS - r.a) * np.cos(np.radians(r.d)) * 3600 + g.pmRA * dt / 1000,
        (g.DE_ICRS - r.d) * 3600 + g.pmDE * dt / 1000,
    ]


def align(peaks, q, center, maxdiff=500):
    t = cKDTree(peaks)
    A = np.c_[np.ones(len(q)), q]
    pairs = cKDTree(q + center).sparse_distance_matrix(
        t, maxdiff, output_type="ndarray"
    )
    if len(pairs) < 4:
        return None
    delta = peaks[pairs["j"]] - q[pairs["i"]] - center
    nn = cKDTree(delta).query_ball_point(delta, 14, return_length=True)
    candidates = []
    for k in np.argsort(-nn)[:25]:
        b = np.array([delta[k], [0.0, 0.0], [0.0, 0.0]])
        for cut in [15, 10, 6, 4, 2.5, 1.7]:
            d, j = t.query(q + center + A @ b)
            ok = d < cut
            if ok.sum() < 5:
                break
            b = np.linalg.lstsq(A[ok], peaks[j[ok]] - q[ok] - center, rcond=None)[0]
        if ok.sum() >= 5 and abs(b[1:]).max() < 0.053:
            candidates.append((ok.sum(), -np.median(d[ok]), b))
    if candidates:
        n, err, b = max(candidates, key=lambda k: k[:2])
        return n, err, center + b[0], b[1:]


def better(im):
    y = im[20:-50, 52:-52].astype("f")
    med = np.median(y, axis=1)
    z = y - med[:, None]
    z -= np.median(z, axis=0)
    m = median_filter(z, 3)
    sm = gaussian_filter(m, 1.2) - gaussian_filter(m, 6)
    iy, ix = np.where((maximum_filter(sm, 9) == sm) & (sm > 5) & (sm < 3000))
    v = sm[iy, ix]
    ok = (z[iy, ix] < 4.4 * v) & (m[iy, ix] > 0.6 * v)
    ix = ix[ok]
    iy = iy[ok]
    v = v[ok]
    k = np.argsort(-v)[:600]
    return np.c_[ix[k] + 52, iy[k] + 20]


from scipy.signal import fftconvolve


def solve(r):
    nm = r.dp_id
    h = fits.open("split-" + nm + ".fits")
    arr = h[1].data
    w = WCS(h[1].header)
    sky = np.array([r.a, r.d])
    pos = w.all_world2pix([sky], 0)[0]
    pix = (
        w.all_world2pix(sky + np.diag([1 / np.cos(np.deg2rad(r.d)), 1]) / 3600, 0) - pos
    )
    x0, y0 = (np.rint(pos).astype(int) - 1100).clip(0)
    a = arr[
        y0 : min(y0 + 2200, arr.shape[0] - 52), x0 : min(x0 + 2200, arr.shape[1] - 52)
    ].astype(float)
    pos -= [x0, y0]
    scale = 0.214
    idx = h[0].header["RAWEXT"]
    xy = better(a)
    gaia = stars(r)
    q = gaia @ pix
    first = align(xy, q, pos, 300)
    if first is None or first[0] < 8:
        raise ValueError(("registration", str(first)[:70]))
    n1, er, p0, d = first
    b = pix @ (np.eye(2) + d)
    model = p0 + gaia @ b
    ds, j = cKDTree(xy).query(model)
    width = 7.5 if nm.startswith("OMEGA.2020") else 4.1
    mi = []
    for k in np.where(ds < 2.2)[0]:
        x, y = xy[j[k]]
        if min(x, y, a.shape[1] - x, a.shape[0] - y) < 14:
            continue
        xx, yy, dist, rel, pk, sn, sc = cent(a, x, y, width)
        if 0.57 < rel < 1.73 and dist < 2.4 and pk < 550 and sn > 13 and sc < 6:
            mi.append([*gaia[k], xx, yy, rel])
    if len(mi) < 6:
        raise ValueError(("calib", len(mi)))
    t = np.array(mi)
    A = np.c_[np.ones(len(mi)), t[:, :2]]
    ok = np.ones(len(mi), bool)
    for cut in [2.5, 1.7, 1.15, 1.0]:
        beta = np.linalg.lstsq(A[ok], t[ok, 2:4], rcond=None)[0]
        err = A @ beta - t[:, 2:4]
        ok = np.linalg.norm(err, axis=1) < cut
        if ok.sum() < 5:
            raise ValueError(("few", n1, len(mi), sum(ok)))
    dhat = np.diag(A[ok] @ np.linalg.pinv(A[ok]))
    rms = np.sqrt(np.mean((err[ok] / (1 - dhat)[:, None]) ** 2)) * scale
    pos = beta[0]
    pix = beta[1:]
    if rms > 0.19:
        raise ValueError(("large scatter", rms))
    fw = np.median(t[ok, 4]) * width
    stamps = []
    for xx, yy in t[ok, 2:4]:
        z = section(a, xx, yy)
        z = map_coordinates(
            z, [Y + 10 + yy - round(yy), X + 10 + xx - round(xx)], mode="nearest"
        )
        z -= np.median(z[R > 7])
        z *= np.clip(8 - R, 0, 1)
        if z.sum() > 0:
            stamps.append(z / z.sum())
    tpl = np.median(stamps, 0)
    tpl /= tpl.sum()
    x, y = np.rint(pos).astype(int)
    if min(x, y, a.shape[1] - x, a.shape[0] - y) < 30:
        raise ValueError(("edge", x, y))
    v = np.pad(a, 160, mode="edge")[y : y + 321, x : x + 321]
    v -= np.median(v)
    # Correlate with the PSF after removing a constant and two linear gradients.
    kernel = tpl - tpl.mean()
    for j in [X, Y]:
        kernel -= j * np.sum(j * kernel) / np.sum(j * j)
    m = fftconvolve(v, kernel[::-1, ::-1], mode="same")

    def sample(s):
        uv = pos - [x, y] + 160 + s @ pix
        values = map_coordinates(m, uv.T[::-1], order=3)
        px, py = (pos + s @ pix).T
        valid = (px > 14) & (py > 14) & (px < a.shape[1] - 14) & (py < a.shape[0] - 14)
        return np.where(valid, values, np.nan)

    rng = np.random.default_rng(18515)
    theta = rng.uniform(0, np.pi * 2, 4095)
    rad = np.sqrt(rng.uniform(12**2, 28**2, len(theta)))
    coords = np.vstack(([0.0, 0.0], np.c_[rad * np.cos(theta), rad * np.sin(theta)]))
    z = sample(coords)
    sig = mad(z[1:])
    bg = np.nanmedian(z[1:])
    z = (z - bg) / sig
    row = dict(
        id=nm,
        nstar=int(ok.sum()),
        rms=rms,
        fw=fw * scale,
        x=pos[0],
        y=pos[1],
        chip=idx,
        ge=(z[1:] >= z[0]).sum(),
    )
    print(
        nm,
        ok.sum(),
        round(rms, 3),
        round(fw * scale, 2),
        np.round(z[:1], 2),
        flush=True,
    )
    row["z"] = z[0]
    return row, z


if __name__ == "__main__":
    rows, results = zip(*(solve(r) for r in pd.read_csv("raw-gr.csv").itertuples()))
    pd.DataFrame(rows).to_csv("raw-results.csv", index=False)
    pd.DataFrame(np.array(results).T, columns=[r["id"] for r in rows]).to_csv(
        "splits.csv", float_format="%.6f", index=False
    )
