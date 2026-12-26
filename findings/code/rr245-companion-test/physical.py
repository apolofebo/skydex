"""Generate physical binary orbits and inject an independent, measured source profile."""

from geometry import D, T, T0, U, AS, axis, kepler
from inject import templates, single, NEAR, SCALE, LIMIT
from scene import ROOT
import numpy as np, pandas as pd
from scipy.interpolate import RectBivariateSpline


def real_templates():
    stars = np.loadtxt(ROOT / "stars.csv", delimiter=",").reshape(8, 21, 21)
    flags = np.loadtxt(ROOT / "starflags.csv", delimiter=",").reshape(stars.shape)
    y, x = np.mgrid[-10:11, -10:11]
    g = np.arange(-50, 51) / 4
    out = templates("standard")
    for i in range(12):
        # Rotate which field star exposure is reused between visits.
        ix = [0, 1, 6, 2, 3, 4, 1, 6, 7, 3, 4, 5][i]
        z = stars[ix].copy()
        assert np.max(z) < 20000 and not np.any(
            (flags[ix] != 0) & (np.hypot(x, y) <= 1.1)
        )
        z -= np.median(z[np.hypot(x, y) >= 8])
        w = np.where(x * x + y * y <= 3.5**2, np.maximum(z, 0), 0)
        cx, cy = [np.average(k, weights=w) for k in (x, y)]
        a = RectBivariateSpline(x[0], x[0], z)(g + cy, g + cx)
        ry, rx = np.meshgrid(g, g)
        a = np.where(ry**2 + rx**2 < 7**2, np.maximum(a, 0), 0.0)
        a = a / a.sum() * 16
        xy, _, flux, ref = out[i]
        out[i] = (xy, a, flux, ref)
    return out


def generate(n):
    rng = np.random.default_rng(523794)
    P = rng.uniform(55, 85, n)
    mass = rng.uniform(0.6, 3.0, n)
    e = rng.uniform(0, 0.15, n)
    phase = rng.uniform(0, 2 * np.pi, n)
    A = rng.normal(size=(n, 3))
    B = rng.normal(size=(n, 3))
    A /= np.linalg.norm(A, axis=1)[:, None]
    B -= np.sum(A * B, axis=1)[:, None] * A
    B /= np.linalg.norm(B, axis=1)[:, None]
    t = phase[:, None] + 2 * np.pi * (T - T0[0])[None, :] / P[:, None]
    x, y = kepler(t, e[:, None])
    xyz = axis(P, mass * 1e20)[:, None, None] * (
        A[:, None, :] * x[:, :, None] + B[:, None, :] * y[:, :, None]
    )
    east = np.column_stack([-U[:, 1], U[:, 0], np.zeros(len(U))])
    east /= np.linalg.norm(east, axis=1)[:, None]
    north = np.cross(U, east)
    off = AS * np.stack(
        [np.sum(xyz * arr[None, :, :], axis=2) / D for arr in [east, north]], axis=2
    )
    dist = np.linalg.norm(off, axis=2).reshape(n, 2, 6)
    sep = dist.mean(axis=2)
    k = sep.argmax(axis=1)
    meta = pd.DataFrame(
        dict(
            period=P,
            mass20=mass,
            e=e,
            phase=phase,
            sep1=sep[:, 0],
            sep2=sep[:, 1],
            visit=k + 1,
        )
    )
    assert np.all(dist[np.arange(n), k] > 0.12) and np.max(dist) < 0.8
    return meta, off


def run(n=2048):
    meta, off = generate(n)
    rng = np.random.default_rng(12237)
    table = real_templates()
    out = []
    for r in meta.itertuples():
        i = 6 * (r.visit - 1)
        y = off[r.Index, i : i + 6]
        grid = NEAR + np.rint(y.mean(0) / SCALE) * SCALE
        grid = grid[np.linalg.norm(grid, axis=1) >= 0.10 - 1.0e-9]
        q = 10 ** (-0.4 * 1.75)
        data = np.array(
            [single(i + j, pos, grid, table[i + j], q, rng) for j, pos in enumerate(y)]
        )
        a, b = np.median(data.reshape(2, 3, -1), axis=1)
        score = np.minimum(a, b).max()
        out.append(
            [
                *y.mean(0),
                np.max(np.linalg.norm(y - y.mean(0), axis=1)),
                score,
                int(score >= LIMIT),
            ]
        )
    return pd.concat(
        [meta, pd.DataFrame(out, columns=["E", "N", "motion", "score", "found"])],
        axis=1,
    )


if __name__ == "__main__":
    z = run()
    print(
        z.groupby("visit").agg(
            {"found": ["size", "sum"], "motion": "max", "score": ["min", "median"]}
        )
    )
    z.to_csv(ROOT / "orbits.csv", index=False, float_format="%.7g")
