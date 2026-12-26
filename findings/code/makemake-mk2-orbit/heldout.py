from find import *
from orbit import obs, orbit, t, seeds, fit, offset, u
from scipy.ndimage import map_coordinates


def prepare():
    files = [
        f
        for f in sorted(p.glob("i*.npz"))
        if f.stem in set(pd.read_csv("other.csv").id)
    ]
    pp = [reduce(f) for f in files]
    dx = pd.DataFrame([r for r, im in pp])
    dx.to_csv("other.csv", index=False)
    np.save(p / "col.npy", np.array([im.astype("f4") for r, im in pp]))


def run():
    dx = pd.read_csv("other.csv")
    C = np.load(p / "col.npy")
    print(dx.groupby(["filter", "visit"]).flux.agg(["min", "max", "count"]))
    dx = dx[
        (dx.flux / dx.groupby(["filter"]).flux.transform("median")).between(0.83, 1.17)
    ]
    f = fit(seeds()[0], offset, u)
    rows = []
    for (band, visit), g in dx.groupby(["filter", "visit"]):
        msk = (dx["filter"] == band) & (dx["visit"] != visit)
        ref = np.median(C[dx[msk].index], axis=0)
        dt = g.mjd.mean() - obs[obs.visit == visit].mjd.item()
        east, north = orbit(f.x, t + dt)[list(obs.visit).index(visit)]
        cd = g[["xx", "xy", "yx", "yy"]].mean().values.reshape(2, 2) * 1000
        x, y = np.linalg.solve(cd, [east, north])
        image = merge(C[g.index]) - ref
        filtered = filt(image)
        ang = np.arange(72) * np.pi / 36
        shp = map_coordinates(
            filtered,
            [
                B + y * np.cos(ang) + x * np.sin(ang),
                B + x * np.cos(ang) - y * np.sin(ang),
            ],
            order=1,
        )
        i, j = np.rint([x, y]).astype(int)
        dx1, dy1, amp, sigma = measure(image, i, j)
        rad = np.hypot(east, north)
        rr = (shp - np.median(shp[3:-2])) / mad(shp[3:-2])
        r, dist = rr[0], np.hypot(x - dx1, y - dy1)
        ctrl = rr[3:-2]
        rows.append(
            dict(
                visit=visit,
                band=band,
                n=len(g),
                x=x,
                y=y,
                sep_mas=rad,
                score=r,
                delta_px=dist,
                rank=1 + (ctrl >= r).sum(),
                peak=amp,
                sig=sigma,
            )
        )
        print(
            visit,
            band,
            len(g),
            f"{x:5.2f} {y:5.2f}",
            f"score {r:5.1f} dist {dist:.2f} rank {1 + (ctrl >= r).sum()}",
        )
    pd.DataFrame(rows).to_csv("heldout.csv", index=False)


if __name__ == "__main__":
    prepare()
    run()
