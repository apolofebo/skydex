"""Try alternate speeds and directions on the 2022 moving-source test."""

from motion import *
from stacks import maximize


def scan(path=Path("cache")):
    z = dict(np.load(path / "tiles.npz"))
    out = []
    for j in (22, 25):
        idx, delta, a, ps, template, score = field(z, j)
        p = q.loc[j, ["later_e", "later_n"]].values.astype(float)
        rad = 4.7 if j == 25 else 12.0
        n = a.shape[1] // 2
        r = np.hypot(*np.mgrid[-n : n + 1, -n : n + 1]) * step
        for spin, rate in [(0, r / 20.0) for r in range(1, 51)] + [
            (i, 1.0) for i in range(5, 360, 5)
        ]:
            M = template(rate=rate, angle=np.deg2rad(spin))
            for label, remove in [("direct", False), ("projected", True)]:
                ar, ps = score(M, remove)
                norm = np.sqrt(ps[n, n])
                med = np.median(ar[(r > 2.3) & (r < rad)])
                a1 = (ar - med) / norm
                arr, _, _ = standard(ar, ps, rad)
                v = float(sample(arr, *p))
                h = maximize(arr, p, 0.75)
                out.append([j, label, spin, rate, v, float(sample(a1, *p)), *h])
    d = pd.DataFrame(
        out, columns="idx mode rotation speed score nominal_norm east north optimized".split()
    )
    d.to_csv("motion22.csv", index=False, float_format="%.10g")
    for tag, h in d.groupby(["idx", "mode"]):
        print(tag)
        for f in [h[h.speed == 1], h[h.rotation == 0]]:
            print(f.nlargest(1, "score").round(3).to_string(index=False))
            print(f.nlargest(1, "nominal_norm").round(3).to_string(index=False))
    print(d[(d.speed == 1) & d.rotation.isin([0, 90, 180, 270])].round(3).to_string(index=False))


if __name__ == "__main__":
    scan()
