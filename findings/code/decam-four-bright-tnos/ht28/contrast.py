"""Registered PSF-matched i comparison on a common tangent grid, north and east positive."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pixels import *
from scipy.ndimage import map_coordinates, maximum_filter
from scipy.signal import fftconvolve
import json

cache = Path("ht28_cache")
d = pd.read_csv("ht28_positions.csv")
d = d[d.band == "i"].reset_index(drop=True)
grid = 186
pixel = 0.263
N, E = np.mgrid[-grid : grid + 1, -grid : grid + 1] * pixel
rad = np.hypot(N, E)
sky = (rad >= 5) & (rad < 40)
reference = d.iloc[1]


def cv(a, k):
    return fftconvolve(a, k, mode="same")


def grid_at(m):
    z = np.load(cache / (m.file + ".npz"))
    r = SimpleNamespace(**dict(zip(names, json.loads(str(z["row"])))))
    data = z["stamp"].astype(float)
    origin = (
        np.array(
            [
                (reference.ra_new - r.ra) * np.cos(np.radians(r.dec)),
                reference.de_new - r.dec,
            ]
        )
        * 3600
    )
    uv = project(r, origin + np.c_[E.ravel(), N.ravel()])
    image = map_coordinates(
        np.nan_to_num(data, nan=np.nanmedian(data)),
        len(data) // 2 + uv.T[::-1],
        order=3,
    ).reshape(E.shape)
    uv = project(r, pixel * np.c_[X.ravel(), Y.ravel()]) - project(r, np.zeros((1, 2)))
    psf = map_coordinates(z["tpl"], 10 + uv.T[::-1], order=3).reshape(X.shape)
    return image - np.median(image[sky]), psf / psf.sum()


layers = [grid_at(m) for m in d.itertuples(index=False)]


def standardize(a):
    return (a - np.median(a[sky])) / mad(a[sky])


def findscale(a, b):
    # Estimate image-to-image throughput on unsaturated sky and stars. Exclude the target.
    x, y = b[sky], a[sky]
    k = (x > 3 * mad(x)) & (x < np.percentile(x, 99.7))
    scale = np.median(y[k] / x[k])
    for _ in range(3):
        keep = k & (abs(y - scale * x) < 3 * mad(y - scale * x))
        scale = x[keep] @ y[keep] / (x[keep] @ x[keep])
    return scale


early = []
late = []
diff = []
factors = []
for i, (a, u) in enumerate(layers[:3]):
    for j, (b, v) in enumerate(layers[3:], 3):
        e, l = cv(a, v), cv(b, u)
        f = findscale(e, l)
        z = e - f * l
        s = mad(z[sky])
        early.append(e / s)
        late.append(f * l / s)
        diff.append(z / s)
        factors.append((d.key[i], d.key[j], f, s))
early, late, diff = [np.median(a, axis=0) for a in [early, late, diff]]
pd.DataFrame(factors, columns=["early", "template", "scale", "contrast_MAD"]).to_csv(
    "ht28_scales.csv", index=False
)
# Controls at a fixed 2.104 arcsec pitch with identical 1 arcsec peak search
# Keep the 5 to 40 arcsec annulus. These local comparisons are correlated.
selected = (
    sky
    & ((np.arange(-grid, grid + 1) % 8 == 0)[None, :])
    & ((np.arange(-grid, grid + 1) % 8 == 0)[:, None])
)
selected[grid, grid] = True
mask = (rad <= 1)[grid - 4 : grid + 5, grid - 4 : grid + 5]
table = {"east": E[selected], "north": N[selected]}
for key, p in [("early", early), ("late", late), ("contrast", diff)]:
    p = standardize(p)
    best = maximum_filter(p, footprint=mask)
    table[key] = p[selected]
    table[key + "_peak"] = best[selected]
    k = np.unravel_index(np.argmax(np.where(rad <= 1, p, -np.inf)), p.shape)
    print(
        key,
        "orig, peak, E,N, N(>=peak), total, max",
        p[grid, grid],
        p[k],
        E[k],
        N[k],
        sum(best[selected] >= p[k]) - 1,
        selected.sum() - 1,
        best[selected].max(),
    )
    print("  standardized at 0.526 east", p[grid, grid + 2])
# At the selected *difference* peak ask whether the late sky also contains flux.
# This is a screen for star-subtraction artifacts.
hits = []
A, B, D = map(standardize, [early, late, diff])
for i, j in zip(*np.where(selected)):
    a, b = np.unravel_index(
        np.argmax(np.where(mask, D[i - 4 : i + 5, j - 4 : j + 5], -np.inf)), mask.shape
    )
    y, x = i + a - 4, j + b - 4
    hits.append((E[y, x], N[y, x], A[y, x], B[y, x]))
q = pd.DataFrame(table)
q[["e_at_peak", "n_at_peak", "early_at_peak", "late_at_peak"]] = np.asarray(hits)
target = (q.east == 0) & (q.north == 0)
q["bright"] = q.contrast_peak >= q.loc[target, "contrast_peak"].iloc[0]
q["clean"] = (abs(q.late_at_peak) < 3) & (q.early_at_peak > 5)
print(
    "At least this bright and clean:",
    q[q.bright & q.clean].round(2).to_string(index=False),
)
q.to_csv("ht28_controls.csv", index=False, float_format="%.7g")
np.savez(cache / "ht28_reference.npz", image=B)
z = np.s_[grid - 43 : grid + 44, grid - 43 : grid + 44]
pd.DataFrame(
    dict(
        east=E[z].ravel(),
        north=N[z].ravel(),
        early=A[z].ravel(),
        late=B[z].ravel(),
        difference=D[z].ravel(),
    )
).to_csv("ht28_cutouts.csv", index=False, float_format="%.6g")
