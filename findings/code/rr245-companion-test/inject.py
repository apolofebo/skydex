"""Place artificial companions on the real backgrounds and repeat the detector."""

from detection import *
from scene import INV, P, smooth, BANDS
import argparse, time

# Assess the original 10-mas sky grid out to 40 mas around each artificial position.
dy, dx = np.mgrid[-4:5, -4:5]
NEAR = np.stack([dx, dy], axis=-1)[dx * dx + dy * dy <= 16] * SCALE
Y0, X0 = np.mgrid[-8:9, -8:9]


def profile(template, center):
    x, y = center
    j, k = np.rint(center).astype(int)
    a, b = Y0 + k, X0 + j
    pix = map_coordinates(template, [50 + 4 * (a - y), 50 + 4 * (b - x)], order=1)
    return (a + R, b + R), np.clip(pix, 0, None)


def templates(kind):
    arrays = []
    for i in range(12):
        x, y = T.dx[i], T.dy[i]
        b = BANDS.index(M.band[i])
        base = smooth(P[b], T.sigma[i])
        psf = smooth(P[b], 0.48) if kind == "diffuse" else base
        flux = T.flux[i]
        xy = np.array([x, y])
        ref = IM[i].copy()
        ix, pr = profile(base, xy)
        ref[ix] -= pr * flux
        arrays.append((xy, psf, flux, ref))
    return arrays


def single(i, at, grid, template, q, rng):
    xy, psf, flux, ref = template
    ix, p = profile(psf, xy + INV[i] @ at)
    # Preserve approximate total light. Retain actual pixel noise in the original image.
    frac = q / (1 + q)
    z = IM[i] * (1 - frac) + ref * frac
    z[ix] += rng.poisson(p * flux * frac)
    a = normalized(i, z)
    c = centroids(a) + R
    g = grid @ INV[i].T
    pts = np.vstack((c + g, c - g, c))
    values = map_coordinates(a, pts.T[::-1], order=1)
    n = len(grid)
    return (values[:n] - values[n : 2 * n]) / values[-1]


def test(series, visit, meta, rng, radius, degree, contrast):
    ang = np.radians(degree)
    at = radius * np.array([np.sin(ang), np.cos(ang)])
    grid = NEAR + np.rint(at / SCALE) * SCALE
    g = np.linalg.norm(grid, axis=1)
    grid = grid[(g >= 0.10 - 1.0e-9) & (g <= 1.05 + 1.0e-9)]
    q = 10 ** (-0.4 * contrast)
    rows = []
    for i in range(6 * (visit - 1), 6 * visit):
        pos = at.copy()
        if series == "drift":
            t = (i % 6 - 2.5) / 2.5
            pos += 0.004 * t * np.array([-np.cos(ang), np.sin(ang)])
        rows.append(single(i, pos, grid, meta[i], q, rng))
    v = np.array(rows)
    # The middle value of each triplet must exceed the threshold at the same point.
    a, b = np.sort(v.reshape(2, 3, -1), axis=1)[:, 1]
    joint = np.minimum(a, b)
    ix = np.argmax(joint)
    return [series, visit, radius, degree, contrast, joint[ix], a[ix], b[ix], *grid[ix]]


def compute(quick=False):
    rng = np.random.default_rng(16167)
    columns = "series visit sep PA dm joint F606W F814W E N".split()
    stats = []
    for series, contrasts in [
        ("standard", [0.85, 1.3, 1.75, 2.2]),
        ("diffuse", [1.75]),
        ("drift", [1.75]),
    ]:
        shapes = templates(series)
        for visit in [1, 2]:
            for dm in contrasts:
                rlist = [
                    0.08,
                    0.10,
                    0.11,
                    0.12,
                    0.13,
                    0.14,
                    0.16,
                    0.18,
                    0.2,
                    0.24,
                    0.28,
                    0.32,
                    0.36,
                    0.40,
                    0.45,
                    0.50,
                    0.55,
                    0.60,
                    0.65,
                    0.7,
                    0.75,
                    0.80,
                    0.85,
                    0.90,
                    0.95,
                    1.0,
                ]
                for sep in rlist if not quick else [0.10, 0.12, 0.14, 0.20, 0.60, 0.90]:
                    for angle in range(0, 360, 10 if not quick else 30):
                        stats.append(test(series, visit, shapes, rng, sep, angle, dm))
    return pd.DataFrame(stats, columns=columns)


def summary(t):
    return (
        t.assign(found=t.joint >= LIMIT)
        .groupby(["series", "visit", "sep", "dm"])
        .agg(
            trials=("joint", "size"),
            recovered=("found", "sum"),
            minimum=("joint", "min"),
            median=("joint", "median"),
        )
        .reset_index()
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--quick", action="store_true")
    q = p.parse_args()
    t0 = time.time()
    z = compute(q.quick)
    s = summary(z)
    print(
        s.query("sep>=.12 and recovered<trials").round(3).to_string(index=False)[:900]
    )
    print(
        s.query("sep>=.12")
        .groupby(["series", "dm"])
        .agg({"recovered": "sum", "trials": "sum", "minimum": "min"})
    )
    if not q.quick:
        for i, d in z.groupby("visit"):
            d.drop(columns="visit").to_csv(
                ROOT / f"inject{i}.csv", index=False, float_format="%.5g"
            )
        s.to_csv(ROOT / "recovery.csv", index=False, float_format="%.8g")
    print("elapsed (s)", round(time.time() - t0, 3))
