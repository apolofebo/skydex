"""Remove the stationary sky separately at each spatial frequency, then test a moving PSF."""

from camera import Path, np, pd, mad
from scipy.ndimage import map_coordinates
from scipy.signal.windows import tukey
from scipy.optimize import minimize
from numpy.fft import fft2, ifft2, fftshift, ifftshift, fftfreq

step = 0.263
x = pd.read_csv("images.csv", float_precision="round_trip")
q = pd.read_csv("predictions.csv")
cal = pd.read_csv("camera.csv")


def sample(a, u, v):
    u, v = np.broadcast_arrays(u, v)
    pts = np.stack([v.ravel(), u.ravel()])
    return map_coordinates(a, a.shape[0] // 2 - pts / step, order=3, cval=np.nan).reshape(u.shape)


def field(z, j, keep=None, x=x, cal=cal):
    idx = np.array(
        [int(k[1:].split("_")[0]) for k in z if k.startswith("d") and k.endswith("_" + str(j))]
    )
    if keep is not None:
        idx = idx[np.isin(idx, keep)]
    a = np.array([z[f"d{i}_{j}"] for i in idx])
    psf = np.array([z[f"p{i}_{j}"] for i in idx])
    n = a.shape[1]
    noise = np.array([mad(v) for v in a])
    taper = tukey(n, alpha=0.17 if n > 100 else 0.27)
    t = a / noise[:, None, None] * np.outer(taper, taper)
    F = fft2(ifftshift(t, axes=(1, 2)))
    p = (n - psf.shape[1]) // 2
    P = fft2(ifftshift(np.pad(psf, ((0, 0), (p, p), (p, p))), axes=(1, 2)))
    P *= (cal.throughput.values[idx] / noise)[:, None, None]
    X, Y = np.meshgrid(fftfreq(n), fftfreq(n))
    A = np.sum(abs(P) ** 2, axis=0)
    coords = x[["ra", "dec"]].values[idx]
    if x.band[j] == "N708":
        pt = x[x.band.eq("N708")][["ra", "dec"]].values.mean(0)
    else:
        pt = x[["ra", "dec"]].values[j]
    delta = (coords - pt) * [3600 * np.cos(np.radians(pt[1])), 3600]
    # Velocity along the actual forecast, estimated from neighboring times in each band.
    b = x.band.eq(x.band[j])
    tt = x.mjd.values[b]
    rates = np.gradient(x[["ra", "dec"]].values[b], tt, axis=0) * [
        3600 * np.cos(np.radians(pt[1])),
        3600,
    ]
    trail = rates[np.searchsorted(tt, x.mjd.values[idx])] * cal.exptime.values[idx, None] / 86400

    def template(which=None, rate=1.0, angle=0.0):
        # Position shift on a grid where increasing x,y point west and south.
        rot = np.array([[np.cos(angle), np.sin(angle)], [-np.sin(angle), np.cos(angle)]])
        off = delta @ rot
        mv = trail @ rot
        reloc = np.exp(
            (2j * np.pi * rate / step) * (off[:, 0, None, None] * X + off[:, 1, None, None] * Y)
        )
        smear = np.sinc(rate / step * (mv[:, 0, None, None] * X + mv[:, 1, None, None] * Y))
        M = P * smear * reloc
        if which is not None:
            M[idx != which] = 0
        return M

    def score(M, remove=True):
        # Orthogonal projection off the static-star transfer vector P.
        if remove:
            M = M - P * np.sum(P.conj() * M, axis=0) / np.clip(A, 1e-20, None)
        # Mild suppression of residual gradients broader than the PSF.
        w = 1 - np.exp(-2 * np.pi**2 * 8**2 * (X * X + Y * Y))
        y = fftshift(ifft2(np.sum(M.conj() * F, axis=0) * w).real)
        ps = fftshift(ifft2(np.sum(abs(M) ** 2, axis=0) * w).real)
        return y, ps

    return idx, delta, a, psf, template, score


def standard(y, ps, radius):
    n = len(y) // 2
    r = np.hypot(*np.mgrid[-n : n + 1, -n : n + 1]) * step
    f = (r > 2.3) & (r < radius)
    m = np.median(y[f])
    sd = mad(y[f])
    return (y - m) / sd, ps / ps[n, n], ps[n, n] / sd


def peak(z, c, r=1.5):
    v = np.arange(-r, r + 0.01, 0.1)
    u, v = np.meshgrid(v + c[0], v + c[1])
    val = sample(z, u, v)
    val[np.hypot(u - c[0], v - c[1]) > r] = -np.inf
    i = np.unravel_index(np.nanargmax(val), u.shape)
    sol = minimize(
        lambda s: -float(sample(z, *s)),
        [u[i], v[i]],
        method="Nelder-Mead",
        options={"xatol": 2.0e-5},
    )
    return np.r_[sol.x, -sol.fun]


def measure(path=Path("cache")):
    z = dict(np.load(path / "tiles.npz"))
    out = {}
    rows = []
    for j in [*range(17), 17, 22, 25]:
        idx, delta, a, ps, template, score = field(z, j)
        radius = 12 if j != 25 else 4.7
        shift = q.loc[j, ["later_e", "later_n"]].values.astype(float)
        for k, T in [("direct", False), ("sub", True)]:
            if T and len(idx) == 1:
                continue
            u = template(j if j < 17 else None)
            arr, transfer, w = standard(*score(u, T), radius)
            out[f"{k}{j}"] = arr
            out[f"{k}ps{j}"] = transfer
            if j < 17:
                out[f"raw{j}"] = a[idx == j][0]
            y = peak(arr, shift)
            rows.append(
                [
                    j,
                    k,
                    len(idx),
                    w,
                    *shift,
                    float(sample(arr, 0, 0)),
                    float(sample(arr, *shift)),
                    *y,
                ]
            )
        if j >= 17:
            for i, t in enumerate(idx):
                out[f"raw{t}"] = a[i]
                for kind, T in [("dir", False), ("dif", True)]:
                    arr, transfer, w = standard(*score(template(t), T), radius)
                    out[f"{kind}m{t}"] = arr
                    out[f"{kind}p{t}"] = transfer
            out[f"deltas{j}"] = delta
    result = pd.DataFrame(
        rows, columns="idx mode count weight east north subaru later pe pn peak".split()
    )
    result.to_csv("measures.csv", index=False, float_format="%.11g")
    print(result.round(3).to_string(index=False))
    np.savez(path / "maps.npz", **out)


if __name__ == "__main__":
    measure()
