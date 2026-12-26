"""Fixed field for the first candidate date, revisited the following night."""

from frames import *


def run(cache):
    a = pd.read_csv("images.csv").merge(pd.read_csv("outcomes.csv"), on="key")
    cen = a.loc[a.key.str.startswith("c4d_130416"), ["ra", "dec"]].mean().values
    s = [3600 * np.cos(np.deg2rad(cen[1])), 3600.0]
    x, y = np.meshgrid(np.arange(25, -26, -1) * 0.24, np.arange(25, -26, -1) * 0.24)
    samples = cen + np.c_[x.ravel(), y.ravel()] / s
    out = {}
    for r in a[a.key.str.startswith("c4d_1304")].itertuples():
        data, w, _ = fetch(r, cache)
        p = w.all_world2pix(samples, 0) + [r.shiftx, r.shifty]
        xy = np.floor(p.min(0)).astype(int) - 1
        patch = data[xy[1] : xy[1] + 60, xy[0] : xy[0] + 60].astype(float)
        val = map_coordinates(patch, (p - xy).T[::-1], order=1)
        out[r.key] = (val - np.median(val)) / mad(val)
    pd.DataFrame(out).to_csv("april.csv", index=False, float_format="%.4g")


if __name__ == "__main__":
    run(Path(sys.argv[1]))
