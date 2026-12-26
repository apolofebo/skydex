"""Update the public filenames' midpoint Horizons vectors and HST predictions."""

from orbit import *
from horizon import horizons

T = pd.read_csv("jwforecast.csv")
T["mjd"] = (T.start + T.end) / 2
a = horizons(T.mjd.values, "500@-170")
K, r = proj(a)
f = fit(seeds()[0], offset, u)
T[["east", "north"]] = orbit(
    f.x, T.mjd.values - r * 499.00478 / 86400, K[:, :2] @ base.T, r
)
T[["x", "y", "z"]] = a
T.to_csv("jwforecast.csv", index=False)
