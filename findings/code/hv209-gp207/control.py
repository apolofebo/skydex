"""Check the April 16 sky location on April 17 using the measured Gaia registration."""

from frames import *
from scipy.ndimage import gaussian_filter


def run(cache):
    a = pd.read_csv("images.csv").merge(pd.read_csv("outcomes.csv"), on="key")
    early = a[a.key.str.startswith("c4d_130416")]
    both = a[a.key.str.startswith(("c4d_130416", "c4d_130417"))]
    cen = early[["ra", "dec"]].mean().values
    records = []
    for r in both.itertuples():
        data, w, fw = fetch(r, cache)
        for name, xy in [("April16", cen), ("predicted", [r.ra, r.dec])]:
            x, y = w.all_world2pix([xy], 0)[0] + [r.shiftx, r.shifty]
            i, j = int(round(x)), int(round(y))
            patch = data[j - 22 : j + 23, i - 22 : i + 23].astype(float)
            if patch.shape != (45, 45):
                continue
            s = fw / 2.355
            v = gaussian_filter(patch, s) - gaussian_filter(patch, 3 * s)
            v0 = map_coordinates(v, [[22 + y - j], [22 + x - i]], order=1)[0]
            c = np.hypot(*np.mgrid[-22:23, -22:23])
            a0 = v[(c > 9) & (c < 20)]
            scale = mad(patch)
            core = (patch - np.nanmedian(patch)) / scale
            mx = np.unravel_index(np.argmax(core), patch.shape)
            records.append(
                dict(
                    key=r.key,
                    target=name,
                    filtered=(v0 - np.median(a0)) / mad(a0),
                    peak=core.max(),
                    peak_arcsec=np.hypot(mx[0] - 22 - y + j, mx[1] - 22 - x + i)
                    * 0.263,
                )
            )
    p = pd.DataFrame(records)
    print(p.round(3).to_string(index=False))
    p.to_csv("stationary.csv", index=False)


if __name__ == "__main__":
    run(Path(sys.argv[1]))
