"""Planted sources in unregistered FLC crops. Scramble locations across visits."""

from control import *


def run(flux, rng):
    e = pd.read_csv("exposures.csv")
    cube = []
    rows = []
    truth = {}
    for v, g in e.groupby("visit", sort=False):
        src = []
        for r in [0.5, 1.0, 1.8, 2.6]:
            phase = rng.uniform(0.0, 2 * np.pi)
            for a in phase + np.arange(4) * np.pi / 2:
                src.append([r * np.cos(a), r * np.sin(a), r])
        truth[v] = src
        for row in g.itertuples():
            cd = np.array([[row.xx, row.xy], [row.yx, row.yy]])
            plane = np.zeros(X.shape)
            for east, north, r in src:
                x, y = np.linalg.solve(cd, [east, north])
                dx, dy = x + row.fx, y + row.fy
                window = np.s_[
                    B + int(round(dy)) - 6 : B + int(round(dy)) + 7,
                    B + int(round(dx)) - 6 : B + int(round(dx)) + 7,
                ]
                kernel = np.exp(
                    -((X[window] - dx) ** 2 + (Y[window] - dy) ** 2) / (2 * 0.86**2)
                )
                plane[window] += rng.poisson(
                    max(0, row.flux) * flux * 1e-6 * kernel / kernel.sum()
                )
            new, image = reduce(p / (row.id + ".npz"), plane)
            rows.append(new)
            cube.append(image)
    e = pd.DataFrame(rows)
    cube = np.array(cube)
    ok = (e.flux / e.groupby("visit").flux.transform("median")).between(0.94, 1.06)
    reports = []
    for v, g in e[ok].groupby("visit", sort=False):
        cd = g[["xx", "xy", "yx", "yy"]].mean().values.reshape(2, 2)
        ix = g.index
        ref = np.median(cube[ok & (e.visit != v)], axis=0)
        z = np.array([merge(cube[a]) - ref for a in [ix, ix[::2], ix[1::2]]])
        hits = screen(z, cd)
        for east, north, r in truth[v]:
            x, y = np.linalg.solve(cd, [east, north])
            dist = min(
                [np.hypot(a["x"] - x, a["y"] - y) for a in hits if a["split"] < 0.7],
                default=np.nan,
            )
            reports.append(
                dict(
                    visit=v,
                    ppm=flux,
                    arcsec=r,
                    east=east,
                    north=north,
                    closest_px=dist,
                    pass_hit=int(dist < 1.25),
                )
            )
    return reports


if __name__ == "__main__":
    rng = np.random.default_rng(3124)
    results = []
    for flux in [200, 600]:
        results.extend(run(flux, rng))
        out = pd.DataFrame(results)
        print(out.groupby(["ppm", "arcsec"]).pass_hit.sum(), flush=True)
        out.to_csv("planted.csv", index=False)
