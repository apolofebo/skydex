"""Compute local forced response maps, static references and controls."""

from pixels import *
import json
from scipy.ndimage import map_coordinates, maximum_filter
from scipy.signal import fftconvolve

N = 72
step = 0.25
D, E = np.mgrid[-N : N + 1, -N : N + 1] * step
dist = np.hypot(E, D)
sky = (dist >= 3.5) & (dist <= 14.0)


def scale(v):
    s = mad(v[sky])
    if s == 0:
        return v * np.nan
    return (v - np.nanmedian(v[sky])) / s


def cv(a, b):
    return fftconvolve(a, b, mode="same")


def shifted(a, e, n):
    # image at local (E+e,N+n)
    return map_coordinates(
        a,
        [(D + n) / step + N, (E + e) / step + N],
        order=1,
        mode="constant",
        cval=np.nan,
    )


def kernel(path):
    z = np.load(path)
    r = SimpleNamespace(**dict(zip(names, json.loads(str(z["row"])))))
    t = z["tpl"]
    a = z["stamp"].astype(float)
    d = len(a) // 2
    uv = project(r, np.c_[E.ravel(), D.ravel()]) + d
    b = np.nanmedian(a)
    m = np.isfinite(a)
    clean = np.where(m, a - b, 0.0)
    coords = uv.T[::-1]
    good = map_coordinates(m.astype(float), coords, order=1).reshape(E.shape) > 0.999
    assert good[N - 11 : N + 12, N - 11 : N + 12].mean() >= 0.90
    f = t - t.mean()
    for ax in (X, Y):
        f -= ax * (f * ax).sum() / (ax * ax).sum()
    masked = cv((~m).astype(float), np.abs(f[::-1, ::-1])) > 0.025 * np.abs(f).sum()
    response = cv(clean, f[::-1, ::-1]) / np.sqrt((f * f).sum())
    from scipy.ndimage import median_filter

    var = median_filter(abs(clean), size=19) * 1.4826
    var[var <= 0] = np.nan
    response /= var
    response[masked] = np.nan
    response[:10, :] = np.nan
    response[-10:, :] = np.nan
    response[:, :10] = np.nan
    response[:, -10:] = np.nan
    img = map_coordinates(clean, coords, order=1).reshape(E.shape)
    img[~good] = np.nan
    sig = map_coordinates(response, coords, order=1, cval=np.nan).reshape(E.shape)
    return sig, img, r


def images(g):
    maps = {}
    meta = {}
    for row in g.itertuples(index=False):
        s, im, r = kernel(Path("cache", row.id + ".npz"))
        maps[row.id] = s, im
        meta[row.id] = row
    for row in g[g.point].itertuples(index=False):
        support = g[(~g.point) & (g.band == row.band)]
        f, raw = maps[row.id]
        off = np.nanmedian([maps[k][0] for k in support.id], axis=0)
        # Only the same-band off-date images serve as fixed-sky templates.
        yield row, np.stack([f, off, f - off])


def write():
    table = pd.read_csv("manifest.csv")
    offsets = []
    reports = []
    for key, g in table.groupby("group"):
        layers = list(images(g))
        path = np.array([[q.pe, q.pn] for q, t in layers])
        mid = path.mean(axis=0)
        sset = {}
        for label, r in [("orbit", 1.0), ("fixed", 0.0), ("reverse", -1.0)]:
            if len(path) == 1 and label != "orbit":
                continue
            ctr = mid + r * (path - mid)
            cube = np.stack(
                [[shifted(z, *uv) for z in m] for (_, m), uv in zip(layers, ctr)]
            )
            combined = np.mean(cube, axis=0)
            for (q, _), vals in zip(layers, cube):
                reports.append([key, label, q.id, *vals[:, N, N]])
            sset[label] = combined
        sig = sset["orbit"]
        # Archive the small central maps for display, centered on the prediction.
        mask = (np.abs(E) <= 6) & (np.abs(D) <= 6)
        frame = pd.DataFrame({"east": E[mask], "north": D[mask]})
        for label, arr in zip(["source", "reference", "difference"], sig):
            frame[label] = arr[mask]
        frame.to_csv("field_" + key + ".csv", index=False, float_format="%.6g")
        test = (
            sky
            & ((np.arange(-N, N + 1) % 3 == 0)[None, :])
            & ((np.arange(-N, N + 1) % 3 == 0)[:, None])
        )
        test[N, N] = True
        for label, arr in zip(["source", "reference", "difference"], sig):
            if label == "difference":
                continue
            offsets.append(
                pd.DataFrame(
                    {"east": E[test], "north": D[test], key + "_" + label: arr[test]}
                )
            )
        print(key, np.round(sig[:, N, N], 3), flush=True)
    a = offsets[0]
    for b in offsets[1:]:
        a = a.merge(b, on=["east", "north"])
    a.to_csv("translations.csv", index=False, float_format="%.7g")
    pd.DataFrame(
        reports, columns=["group", "path", "id", "source", "reference", "difference"]
    ).to_csv("motion.csv", index=False, float_format="%.8g")


if __name__ == "__main__":
    write()
