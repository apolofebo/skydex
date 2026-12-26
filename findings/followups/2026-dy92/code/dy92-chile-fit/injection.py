"""Injection tests on the measured linear response fields with random subpixel phases."""

from stacks import *


def trial(yy, kern, amp, center, rng, n, low, high, exclude=2.4):
    # At fixed registration, scaling, local scatter and linear filtering a source
    # adds its response kernel. Robust clipping is excluded in this local fit.
    ph = rng.uniform(0, 2 * np.pi, n)
    r = np.sqrt(rng.uniform(low**2, high**2, n))
    delta = np.c_[r * np.cos(ph), r * np.sin(ph)]
    g = np.arange(-1.0, 1.001, 0.1)
    a, b = np.meshgrid(g, g)
    transfer = amp * at(kern, a, b)
    # Find a local peak within a square of width two arcseconds.
    y = at(yy, delta[:, 0, None, None] + a, delta[:, 1, None, None] + b)
    y += transfer[None]
    i, j = np.unravel_index(np.argmax(y.reshape(n, -1), axis=1), a.shape)

    def quad(i, j, axis):
        t = np.arange(n)
        p, l = (1, 0) if axis == 0 else (0, 1)
        yh = y[t, (i + p) % len(g), (j + l) % len(g)]
        yl = y[t, (i - p) % len(g), (j - l) % len(g)]
        return 0.05 * (yh - yl) / np.maximum(1e-7, 2 * y[t, i, j] - yl - yh)

    bound = (i == 0) | (i == len(g) - 1) | (j == 0) | (j == len(g) - 1)
    raw = np.c_[
        g[j] + np.where(bound, 0.0, quad(i, j, 1)), g[i] + np.where(bound, 0.0, quad(i, j, 0))
    ]
    return np.c_[delta, raw, np.linalg.norm(raw, axis=1), bound]


def test(z, table, peaks, write=False):
    rng = np.random.default_rng(314159)
    rows = []
    # Actual positions can contaminate displaced tests. Stay away from central peak.
    for label in ("full", "joint25"):
        if label == "full":
            val, w, ps, idx = group(z, table, range(17))
            y = np.average(val, axis=0, weights=w)
            low, high = 4.0, 10.0
        else:
            y = z["sub25"]
            ps = z["subps25"]
            low, high = 2.9, 4.5
        p = peaks[(peaks.subset == label) & (peaks["mode"] == "sub")].iloc[0]
        for scale in (0.7, 1.0, 1.3):
            data = trial(y, ps, p.amplitude * scale, None, rng, 512, low, high)
            for j, v in enumerate(data):
                rows.append([label, scale, j, *v])
    d = pd.DataFrame(rows, columns="stack scale trial east north de dn radial edge".split())
    d["edge"] = d.edge.astype(int)
    print(d.groupby(["stack", "scale"]).radial.quantile([0.5, 0.68, 0.95, 0.99]).unstack().round(3))
    print(d.groupby(["stack", "scale"]).edge.sum().to_dict())
    return writeorcheck(d, "injections", write)


if __name__ == "__main__":
    test(read(), pd.read_csv("measures.csv"), pd.read_csv("peaks.csv"), True)
