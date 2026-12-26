"""Export measured stamps on the original detector grid, scaled to ppm."""

from find import *

e = pd.read_csv("exposures.csv")
cube = np.load(p / "cube.npy")
ok = (e.flux / e.groupby("visit").flux.transform("median")).between(0.94, 1.06)
img = np.load(p / "res.npy")
v = []
for j, (a, g) in enumerate(e[ok].groupby("visit", sort=False)):
    if not a.startswith("ifmc"):
        continue
    k = np.s_[B - 38 : B + 39, B - 38 : B + 39]
    raw = np.where(R < 9, merge(cube[g.index]), 0)
    v.extend([img[j, 0][k], raw[k]])
np.savetxt("stamps.csv", np.vstack(v), fmt="%.3f", delimiter=",")
