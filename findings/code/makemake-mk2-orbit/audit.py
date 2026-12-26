"""Sensitivity to primary saturation and to local WCS variations."""

from find import *

e = pd.read_csv("exposures.csv")
cube = np.load(p / "cube.npy")
ok = (e.flux / e.groupby("visit").flux.transform("median")).between(0.94, 1.06)
sat = []
for i, r in e.iterrows():
    h = np.load(p / (r.id + ".npz"))
    a = h["dq"][r.y - 5 : r.y + 6, r.x - 5 : r.x + 6]
    sat.append(np.count_nonzero(a & 256))
    # Recenter using the outer wings of the primary (a smooth inner taper).
    im = cube[i]
    x = y = 0.0
    for _ in range(28):
        r2 = (X - x) ** 2 + (Y - y) ** 2
        wt = np.exp(-r2 / 32) * (1 - np.exp(-r2 / 6)) ** 2 * im
        x += 0.23 * ((X - x) * wt).sum() / wt.sum()
        y += 0.23 * ((Y - y) * wt).sum() / wt.sum()
    cube[i] = shift(im, (-y, -x), order=3)
e["sat"] = sat
hits = pd.read_csv("peaks.csv").query("score>=5 and split<0.7")
rows = []
for r in hits.itertuples():
    g = e[ok & (e.visit == r.visit)]
    z = merge(cube[g.index]) - np.median(cube[ok & (e.visit != r.visit)], axis=0)
    x, y, a, s = measure(z, r.X, r.Y)
    cd = g[["xx", "xy", "yx", "yy"]].median().values.reshape(2, 2)
    east, north = cd @ [x, y] * np.float64(1e3)
    rows.append(
        dict(
            visit=r.visit,
            n=len(g),
            flag256=(g.sat > 0).sum(),
            east=east,
            north=north,
            delta_mas=np.hypot(east - r.east, north - r.north),
        )
    )
out = pd.DataFrame(rows)
print(out.to_string())
out.to_csv("wings.csv", index=False)
