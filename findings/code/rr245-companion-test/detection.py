"""Search two filters and three dithers per filter at a common sky position."""

import numpy as np, pandas as pd
from scipy.ndimage import gaussian_filter, map_coordinates
from scene import ROOT, IM, DQ, M, R, INV

T = pd.read_csv(ROOT / "fits.csv")
SCALE = 0.01
UV = np.arange(-110, 111) * SCALE
E, N = np.meshgrid(UV, UV)
C = np.stack([E, N])
DIST = np.hypot(E, N)
LIMIT = 0.080


def normalized(i, z=None, dq=True, s=0.72):
    good = DQ[i] == 0 if dq else np.ones_like(IM[i], bool)
    if z is None:
        z = IM[i]
    w = gaussian_filter(good.astype(float), s)
    result = gaussian_filter(np.where(good, z - T.sky[i], 0.0), s) / np.maximum(w, 0.05)
    return result


def centroids(z):
    # Weighted centroid refinement using inner four pixels, fixed crop seed.
    y, x = np.mgrid[-4:5, -4:5]
    patch = z[R - 4 : R + 5, R - 4 : R + 5]
    a, b = 0.0, 0.0
    for _ in range(5):
        w = np.maximum(patch, 0) * np.exp(-0.5 * ((x - a) ** 2 + (y - b) ** 2) / 1.1**2)
        a, b = np.sum(w * x) / w.sum(), np.sum(w * y) / w.sum()
    return np.array([a, b])


def stack(i, z=None, kind="baseline"):
    raw = normalized(i, z, dq=kind != "keep")
    center = centroids(raw)
    if kind == "fixed":
        center = T.loc[i, ["dx", "dy"]].to_numpy(float)
    points = np.einsum("ij,jkl->ikl", INV[i], C) + (center + R)[:, None, None]
    u = map_coordinates(raw, points[::-1], order=1)
    u /= u[len(UV) // 2, len(UV) // 2]
    return u, center


def forms(u):
    # Each band score must be supported in at least two of its three frames.
    a = u - u[:, ::-1, ::-1]
    blue, red = np.median(a.reshape(2, 3, len(UV), len(UV)), axis=1)
    return np.stack([blue, red, np.minimum(blue, red), np.median(a, axis=0)])


def get(kind="baseline"):
    rows = []
    cube = []
    data = []
    for i in range(12):
        u, c = stack(i, kind=kind)
        cube.append(u)
        data.append([M.id[i], *c])
    for k in range(2):
        maps = forms(np.array(cube)[6 * k : 6 * k + 6])
        for l, name in enumerate(["F606W", "F814W", "both", "median"]):
            z = maps[l]
            for r0, r1 in [
                (0.04, 0.08),
                (0.08, 0.12),
                (0.12, 0.16),
                (0.16, 0.25),
                (0.25, 0.4),
                (0.4, 0.6),
                (0.60, 0.8),
                (0.8, 1.0),
                (0.10, 1.05),
            ]:
                mask = (DIST >= r0 - 1e-9) & (DIST <= r1 + 1e-9)
                ix = np.argmax(z[mask])
                rows.append(
                    [
                        kind,
                        k + 1,
                        name,
                        r0,
                        r1,
                        np.max(z[mask]),
                        E[mask][ix],
                        N[mask][ix],
                        np.count_nonzero(z[mask] > LIMIT),
                    ]
                )
    return (
        pd.DataFrame(
            rows,
            columns="method visit filter inner outer peak east north above".split(),
        ),
        np.array(cube),
        pd.DataFrame(data, columns=["id", "x", "y"]),
    )


if __name__ == "__main__":
    ALL = pd.concat(
        [get(k)[0] for k in ("baseline", "keep", "fixed")], ignore_index=True
    )
    ALL.to_csv(ROOT / "search.csv", index=False, float_format="%.9g")
    print(ALL.query("outer==1.05 and filter=='both'").round(4).to_string(index=False))
    print(get()[2].round(3).to_string(index=False))
