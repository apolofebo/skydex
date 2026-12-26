from stack import *
from scipy.ndimage import maximum_filter
from scipy.optimize import least_squares


def mad(x):
    return 1.4826 * np.median(abs(x - np.median(x)))


def merge(cube):
    a = np.median(cube, axis=0)
    err = 1.48 * np.median(abs(cube - a), axis=0)
    ok = abs(cube - a) < 3.5 * np.maximum(err, 4.0)
    return np.where(ok, cube, 0).sum(axis=0) / np.maximum(1, ok.sum(axis=0))


def filt(im):
    return blur(im, 0.76) - blur(im, 2.25)


def snr(im):
    u = filt(im)
    q = np.hypot(X, Y)
    radii = np.arange(4, 80)
    scale = np.array([mad(u[abs(q - r) < (1.25 if r < 19 else 3)]) for r in radii])
    return u / np.interp(q, radii, scale)


def measure(res, x0, y0):
    m = (X - x0) ** 2 + (Y - y0) ** 2 <= 8
    x, y, z = X[m] - x0, Y[m] - y0, res[m]

    def f(w):
        a, b, t, s, d, u, v = w
        return (
            np.exp(-((x - a) ** 2 + (y - b) ** 2) / (2 * s * s)) * t + d + x * u + y * v
        ) - z

    t0 = max(1, res[B + y0, B + x0] - np.median(z))
    k = least_squares(
        f,
        [0, 0, t0, 0.86, np.median(z), 0, 0],
        bounds=(
            [-1.75, -1.75, 0, 0.45, -np.inf, -np.inf, -np.inf],
            [1.75, 1.75, np.inf, 1.95, np.inf, np.inf, np.inf],
        ),
        loss="soft_l1",
        f_scale=max(1, t0 * 0.10),
    )
    a, b, t, s, *_ = k.x
    return np.array([x0 + a, y0 + b, t, s])


if __name__ == "__main__":
    e = pd.read_csv("exposures.csv")
    cube = np.load(p / "cube.npy")
    ok = (e.flux / e.groupby("visit").flux.transform("median")).between(0.94, 1.06)
    imgs = []
    rows = []
    det = []
    for j, (v, g) in enumerate(e[ok].groupby("visit", sort=False)):
        ix = g.index
        mask = (e.visit != v) & ok
        ref = np.median(cube[mask], axis=0)
        z = np.array([merge(cube[a]) - ref for a in [ix, ix[::2], ix[1::2]]])
        imgs.append(z)
        sn, s1, s2 = [snr(i) for i in z]
        arc = g[["xx", "xy", "yx", "yy"]].mean().values.reshape(2, 2)
        radii = np.hypot(arc[0, 0] * X + arc[0, 1] * Y, arc[1, 0] * X + arc[1, 1] * Y)
        peaks = np.argwhere(
            (maximum_filter(sn, 3) == sn) & (sn > 3.5) & (radii >= 0.21) & (radii <= 3)
        )
        vals = []
        for y, x in peaks:
            h = [u[y - 1 : y + 2, x - 1 : x + 2].max() for u in (s1, s2)]
            vals.append((min(h), sn[y, x], x - B, y - B, h[0], h[1]))
        for n, (t, s, x, y, h1, h2) in enumerate(sorted(vals, reverse=True)):
            if n > 6 and t < 5:
                break
            fits = np.array([measure(l, x, y) for l in z])
            dx, dy, amp, sig = fits[0]
            east, north = arc @ np.array([dx, dy]) * 1e3
            delta = np.linalg.norm(fits[1, :2] - fits[2, :2])
            det.append(
                dict(
                    visit=v,
                    j=j,
                    order=n,
                    score=t,
                    full=s,
                    s1=h1,
                    s2=h2,
                    X=x,
                    Y=y,
                    x=dx,
                    y=dy,
                    east=east,
                    north=north,
                    peak=amp,
                    sigma=sig,
                    split=delta,
                )
            )
            if n == 0 or t > 5:
                print(
                    f"{v} {t:5.1f} {s:5.1f} {dx:5.1f},{dy:5.1f} {east:7.1f},{north:7.1f} peak {amp:5.1f} sig {sig:4.2f} split {delta:5.2f}"
                )
    np.save(p / "res.npy", np.array(imgs))
    pd.DataFrame(det).to_csv("peaks.csv", index=False)
