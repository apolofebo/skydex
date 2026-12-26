"""Replay the geometric registration, beam stress test, and spectral measurements."""

from pathlib import Path

import numpy as np
import pandas as pd
from astropy import units as u
from astropy.coordinates import SkyCoord
from controls import compare
from scipy.ndimage import distance_transform_edt, label
from scipy.optimize import curve_fit

D = Path(__file__).resolve().parent


def read(stem):
    return pd.read_csv(D / (stem + ".csv"))


C = 299792.458
alpha = read("alpha").iloc[0]
fast = read("fast").iloc[0]
V = alpha.Vhelio
origin = SkyCoord(alpha.RAdeg_HI, alpha.DECdeg_HI, unit="deg")
assert (fast.ra, fast.dec) == (alpha.RAdeg_HI, alpha.DECdeg_HI)
print(
    f"ALFALFA cz {V}, W50 {alpha.W50} ± {alpha.sigW}, F {alpha.HIflux} ± {alpha.sigflux}"
)
print(f"FAST cz {fast.v_opt}, Δv {fast.v_opt - V:+.2f}")
ag = read("ages")
g = SkyCoord(ag.ra_hms.to_numpy(), ag.dec_dms.to_numpy(), unit=(u.hourangle, u.deg))
dist = origin.separation(g).arcsec
for i, name in enumerate(ag.id):
    print(f"{name} offset {dist[i]:.2f} arcsec, Δv {ag.cz[i] - V:+.0f} km/s")
d = g[0].separation(g[1]).arcmin
print(
    f"AGES peak separation {d:.4f} arcmin, projected {np.deg2rad(d / 60) * alpha.Dist * 1000:.1f} kpc"
)
assert abs(dist[0] - 54.83) < 0.01

# Figure 14 left. Ticks in seconds relative to 11h37m, arcmin from +20 deg.
tx = np.array([30, 20, 10, 0, -10, -20, -30, -50, -60, -70])
xi = np.array([54, 78, 101, 124, 147, 170, 194, 240, 263, 286])
ty = np.array([5, 0, -5, -10])
yi = np.array([62, 111, 160, 210])
fx = np.polyfit(tx, xi, 1)
fy = np.polyfit(ty, yi, 1)
print(
    "tick RMS (pixels)",
    np.std(np.polyval(fx, tx) - xi),
    np.std(np.polyval(fy, ty) - yi),
)
scale = np.array([-15 * np.cos(np.deg2rad(20)) / fx[0], -60 / fy[0]])


def pixel(coord):
    return np.array(
        [
            np.polyval(fx, coord.ra.deg * 240 - 41820),
            np.polyval(fy, (coord.dec.deg - 20) * 60),
        ]
    )


p0 = pixel(origin)
p1, p2 = pixel(g).T.round().astype(int)
traces = {}
for (cut, key), t in read("outlines").groupby(["cut", "region"]):
    mask = np.zeros((277, 300), bool)
    for r in t.itertuples():
        mask[r.row, r.start : r.stop] = True
    traces[cut, key] = mask


def sample(mask, point):
    x, y = np.rint(point).astype(int)
    return mask[y, x]


def clearance(mask):
    i, j = p0.round().astype(int)
    return (
        distance_transform_edt(mask, sampling=scale[::-1])[j, i]
        - 0.5 * np.linalg.norm(scale)
        - np.linalg.norm(([i, j] - p0) * scale)
    )


cuts = []
for (cut, key), mask in traces.items():
    if key != "middle":
        continue
    components, _ = label(mask)
    assert (
        sample(components, p1) == sample(components, p2) == sample(components, p0) > 0
    )
    cuts.append(cut)
mid = traces[195, "middle"]
print(
    len(cuts), "closed cuts", min(cuts), max(cuts), "scale", scale, "arcsec per pixel"
)
print(
    "minimum AGC clearance (arcsec)", min(clearance(traces[c, "middle"]) for c in cuts)
)
for r in [60, 90, 180]:
    circle = origin.directional_offset_by(np.arange(360) * u.deg, r * u.arcsec)
    print(
        "shift by",
        r,
        "arcsec, directions within outline",
        sample(mid, pixel(circle)).sum(),
    )
for i in range(1, 30):
    components, _ = label(distance_transform_edt(mid) > i)
    if not (sample(components, p1) == sample(components, p2) > 0):
        break
print("first disconnection at erosion radius", i, "pixels")
assert len(cuts) == 26 and i == 5


# Generous upper envelope anywhere on the perpendicular bisector, assuming
# isolated point sources, the same circular Gaussian PSF, and no noise.
def bisector(flux, theta, sep=d):
    return flux * 2 ** (-((sep / theta) ** 2))


for desc, flux, sep in [
    ("AGES", ag.S.sum(), d),
    ("high north", alpha.HIflux + ag.S[1], d),
    ("both shifted 30 arcsec inward", ag.S.sum(), d - 1),
    ("high north and shifts", alpha.HIflux + ag.S[1], d - 1),
]:
    print(
        desc, "flux", flux, "minimum beam for 0.3", sep / np.sqrt(np.log2(flux / 0.3))
    )
    for theta in (3.5, 3.8):
        B = bisector(flux, theta, sep)
        print(
            f"  {theta:.1f} arcmin -> {B:.4f} Jy km/s per beam, adding 10% response {B + 0.1 * flux:.4f}"
        )

# Exact channel-edge overlap. Compare matched non-overlapping windows anchored
# to the same lower endpoint, wholly outside 6200-7100 km/s.
radio = read("radio")
v = radio.v.values
assert np.all(np.diff(v) > 0) and len(v) == 1024
e = np.interp(np.arange(len(v) + 1) - 0.5, np.arange(len(v)), v)
e[0] = 2 * v[0] - e[1]
e[-1] = 2 * v[-1] - e[-2]


def integrate(lo, hi):
    overlap = np.maximum(0, np.minimum(e[1:], hi) - np.maximum(e[:-1], lo))
    assert np.isclose(overlap.sum(), hi - lo)
    return np.dot(radio.mJy, overlap) * 0.001


for hi in [6800, 6850]:
    a = integrate(6500, hi)
    step = hi - 6500
    starts = np.arange(6500 - 20 * step, 8000, step)
    off = np.array(
        [
            integrate(x, x + step)
            for x in starts
            if x >= e[0] and x + step <= e[-1] and (x + step <= 6200 or x >= 7100)
        ]
    )
    print(
        f"6500–{hi} integral {a:.4f}, {len(off)} off windows min/median/max",
        np.round(np.percentile(off, [0, 50, 100]), 4),
    )

# Local vacuum H-alpha Gaussian plus linear continuum
rest = 6564.614
expected = rest * (1 + V / C)


def model(x, b, m, a, x0, sig):
    return b + m * x + a * np.exp(-0.5 * ((x - x0) / sig) ** 2)


def fit(t, radius):
    t = t[np.abs(t.wave - expected) <= radius]
    x = t.wave.to_numpy() - expected
    y = t.flux.to_numpy()
    assert len(y) >= 8
    params, cov = curve_fit(
        model,
        x,
        y,
        p0=(
            np.median(y),
            0,
            max(y) - np.median(y),
            x[np.argmax(y)] if abs(x[np.argmax(y)]) < 4 else 0,
            2,
        ),
        sigma=t.sigma.to_numpy(),
        absolute_sigma=True,
        bounds=([-np.inf, -np.inf, 0, -5, 0.8], [np.inf, np.inf, np.inf, 5, 5]),
        maxfev=3000,
    )
    chi2 = np.sum(((model(x, *params) - y) / t.sigma.to_numpy()) ** 2) / (len(y) - 5)
    error = np.sqrt(np.diag(cov) * max(1.0, chi2))
    return V + params[3] * C / rest, error[3] * C / rest, params, chi2


sdss = []
for f, t in read("optical").groupby("fiber"):
    gal = SkyCoord(t.ra.iloc[0], t.dec.iloc[0], unit="deg")
    proj = origin.separation(gal).radian * alpha.Dist * 1000
    print(f"fiber {f}: {proj:.2f} kpc, pipeline {C * t.z.iloc[0]:.2f} km/s")
    for radius in (8, 9, 11):
        center, err, p, chi2 = fit(t, radius)
        print(f"  ±{radius} Å: {center:.2f} ± {err:.2f} km/s, reduced χ² {chi2:.2f}")
        if radius == 9:
            sdss.append((gal, proj, t, center, err, p))

compare(read)

if __name__ == "__main__":
    import sys

    if "--plot" in sys.argv:
        from figures import draw

        draw(globals())
