"""Nearest Gaia reference star accepted in all four frames, withheld from its own shift."""

from camera import *


def star(cache=Path("cache")):
    a = pd.read_csv("images.csv", float_precision="round_trip")
    g = pd.read_csv("stars.csv", dtype={"star": str})
    g = g[g.key.str.contains("220308") & (g.weight > 0)]
    h = g.groupby("star").agg({"key": "size", "distance": "mean"})
    which = h[h.key.eq(4)].distance.idxmin()
    rows = []
    patch = {}
    for i, r in enumerate(a.iloc[25:29].itertuples(index=False)):
        im, w, fw, ex = load(r, cache)
        df = g[g.key.eq(r.key)]
        row = df[df.star.eq(which)].iloc[0]
        other = df[df.star != which]
        L = np.average(other[["dx", "dy"]], axis=0, weights=other.weight)
        xy = np.array([row.x, row.y])
        pt = w.all_pix2world([xy], 0)[0]
        image, mat = stamp(im, w, L, pt, 24)
        d = np.array([row.dx, row.dy]) - L
        en = -0.263 * d @ np.linalg.inv(mat)
        rows.append([r.key, which, row.G, *pt, *en, np.linalg.norm(en), len(other)])
        patch["f" + str(i + 1)] = image.ravel()
    data = pd.DataFrame(rows, columns="frame source G ra dec east north radius other_stars".split())
    data.to_csv("benchmark.csv", index=False, float_format="%.12g")
    pd.DataFrame(patch).to_csv("benchmark_pixels.csv", index=False, float_format="%.4f")
    print(data.to_string(index=False))


if __name__ == "__main__":
    star()
