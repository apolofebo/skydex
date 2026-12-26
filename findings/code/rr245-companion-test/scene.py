"""Sample WFC3 PSFs on the detector grid, and fit primary sources."""

from archive import ROOT, BANDS, R
import numpy as np, pandas as pd
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter
from scipy.optimize import least_squares

M = pd.read_csv(ROOT / "exposures.csv")
H = pd.read_csv(ROOT / "horizons.csv")
V = H[["x", "y", "z"]].to_numpy()
IM = np.vstack(
    [np.loadtxt(ROOT / f"visit{i}.csv", delimiter=",") for i in (1, 2)]
).reshape(12, 2 * R + 1, 2 * R + 1)
DQ = np.loadtxt(ROOT / "flags.csv", delimiter=",", dtype=int).reshape(IM.shape)
P = np.loadtxt(ROOT / "psf.csv", delimiter=",").reshape(2, 101, 101)
Y, X = np.mgrid[-R : R + 1, -R : R + 1]
CD = M[["xx", "xy", "yx", "yy"]].values.reshape(-1, 2, 2)
INV = np.linalg.inv(CD)
G = np.arange(-50, 51) / 4


def smooth(ras, blur):
    return gaussian_filter(ras, 4 * blur)


def point(raster, x, y):
    return RectBivariateSpline(G, G, raster).ev(y, x)


def fit(i):
    m = (np.hypot(X, Y) < 5.0) & (DQ[i] == 0)
    x = X[m]
    y = Y[m]
    z = IM[i, m]
    f = BANDS.index(M.band[i])
    sky = np.median(IM[i])
    noise = np.sqrt(np.clip(z, 15, None) + 18)

    def loss(p):
        a, b, F, c, s = p
        return (point(smooth(P[f], s), x - a, y - b) * F + c - z) / noise

    s = least_squares(
        loss,
        [0.0, 0.0, 10000, sky, 0.18],
        bounds=([-1.5, -1.5, 2800, sky - 10, 0.025], [1.5, 1.5, 30000, sky + 10, 0.65]),
        x_scale="jac",
        loss="soft_l1",
        f_scale=2.0,
    )
    return [M.id[i], *s.x, sky, np.median(abs(s.fun)), np.max(abs(s.fun))]


def centres():
    return pd.DataFrame(
        [fit(i) for i in range(len(M))],
        columns="id dx dy flux floor sigma sky med max".split(),
    )


if __name__ == "__main__":
    t = centres()
    t.to_csv(ROOT / "fits.csv", index=False, float_format="%.10g")
    print(t.round(4).to_string(index=False))
