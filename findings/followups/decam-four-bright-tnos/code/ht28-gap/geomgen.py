"""Rebuild the integrated planetary table and the site vectors with JPL DE440s."""

from geom import *

df = pd.read_csv("manifest.csv")
t = 61200 + 2400000.5 + np.arange(-640 * 2, 32 * 2 + 1) * 5.0
P = np.stack(
    [eph[0, k].compute(t).T / au for k in [10, 1, 2, 3, 4, 5, 6, 7, 8]], axis=1
).reshape(len(t), 27)
for j, v in enumerate(np.array_split(P, 3)):
    np.savetxt(f"knots{j}.csv", v, delimiter=",", fmt="%.16g")
dt = df[df.point].copy()
b, ob, _, ok = sky(dt.mjd.to_numpy(), dt.site.tolist())
assert ok.all()
dt["tdb"] = b
dt[["ox", "oy", "oz"]] = ob
dt[["id", "tdb", "ox", "oy", "oz"]].to_csv("observers.csv", index=False)
