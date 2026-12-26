"""One-filter distractions, aperture-scale examples, and exact geometric cross-checks."""

import numpy as np, pandas as pd
from detection import ROOT, M, get, DIST, E, N, forms
from geometry import projection


def maxima():
    _, u, _ = get()
    rows = []
    keep = (DIST >= 0.10 - 1.0e-9) & (DIST <= 1.05 + 1.0e-9)
    for k in range(2):
        t = u[k * 6 : k * 6 + 6]
        maps = forms(t)
        for j, name in enumerate(["F606W", "F814W", "both"]):
            a, b = np.unravel_index(
                np.argmax(np.where(keep, maps[j], -np.inf)), DIST.shape
            )
            for i in range(6):
                x = t[i, a, b]
                other = t[i, -1 - a, -1 - b]
                rows.append(
                    [
                        k + 1,
                        name,
                        E[a, b],
                        N[a, b],
                        M.id[6 * k + i],
                        M.band[6 * k + i],
                        x,
                        other,
                        x - other,
                        *maps[:3, a, b],
                    ]
                )
    return pd.DataFrame(
        rows,
        columns="visit peak E N id band value opposite residual visible red joint".split(),
    )


def radial():
    """Compare direct, opposite-side and annular estimates of the glare."""
    from control import compare

    _, raw, _ = get()
    _, val = compare()
    rr = np.rint(DIST * 100.0).astype(int)
    out = []
    for index, data in enumerate((raw[:6], raw[6:], val)):
        half = 0.5 if index == 2 else 0.8
        keep = (DIST >= 0.12 - 1.0e-9) & (DIST <= half + 1.0e-9)
        radial = data.copy()
        for frame in radial:
            prof = np.array([np.median(frame[rr == l]) for l in range(rr.max() + 1)])
            frame -= prof[rr]
        for name, arr in [
            ("raw", data),
            ("opposite", data - data[:, ::-1, ::-1]),
            ("annular", radial),
        ]:
            blue, red = (
                (arr[[0, 1, 6, 7]], arr[[2, 3, 4, 5]])
                if index == 2
                else (arr[:3], arr[3:])
            )
            z = np.minimum(np.median(blue, axis=0), np.median(red, axis=0))
            i, j = np.unravel_index(np.argmax(np.where(keep, z, -np.inf)), z.shape)
            out.append(
                [
                    ["October", "November", "Varda"][index],
                    name,
                    half,
                    E[i, j],
                    N[i, j],
                    z[i, j],
                ]
            )
    return pd.DataFrame(
        out, columns="source subtraction outer east north score".split()
    )


def masses():
    # Equal albedo, spherical bodies with equal density. These are scenarios only.
    out = []
    for size in (500.0, 694.0, 770.0, 870.0):
        for dm in (0.85, 1.30, 1.75):
            q = 10 ** (-0.4 * dm)
            d1 = size / np.sqrt(1 + q)
            d2 = d1 * np.sqrt(q)
            mass = np.pi / 6 * 1.0e12 * (d1**3 + d2**3)
            out.append([size, dm, q, d1, d2, mass])
    return pd.DataFrame(out, columns="effective_km dm q D1_km D2_km mass1_kg".split())


def check_projection():
    # Direct scan of common sight lines, separate from the closed form.
    rng = np.random.default_rng(16167)
    g = np.arange(10000) * np.pi / 10000
    for x, y, z, t in rng.normal(size=(250, 4)):
        f = projection(x, y, z, t)
        best = np.min(
            np.maximum(
                abs(x * np.sin(g) - y * np.cos(g)), abs(z * np.sin(g) - t * np.cos(g))
            )
        )
        assert f <= best + 1.0e-10
        assert best - f <= np.pi / 20000 * max(np.hypot(x, y), np.hypot(z, t)) + 1.0e-10


if __name__ == "__main__":
    check_projection()
    d = maxima()
    print(
        d.drop_duplicates(["peak", "visit"])
        .iloc[:, [0, 1, 2, 3, 9, 10, 11]]
        .round(4)
        .to_string(index=False)
    )
    d.to_csv(ROOT / "maxima.csv", index=False, float_format="%.10g")
    radial().to_csv(ROOT / "radial.csv", index=False, float_format="%.10g")
    masses().to_csv(ROOT / "masses.csv", index=False, float_format="%.10g")
