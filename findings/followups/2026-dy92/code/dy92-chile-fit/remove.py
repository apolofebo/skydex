"""Drop one N708 exposure while retaining the original reference sky position."""

from motion import *
from stacks import maximize


def check(path=Path("cache")):
    z = dict(np.load(path / "tiles.npz"))
    out = []
    maps = {}
    for j in range(25, 29):
        idx, delta, a, ps, template, score = field(z, 25, [k for k in range(25, 29) if k != j])
        v, _, _ = standard(*score(template()), 4.7)
        out.append([x.key[j], *maximize(v, [0.0, 0.0], 1.25)])
        maps["drop" + str(j)] = v.ravel()
    pd.DataFrame(out, columns="key east north peak".split()).to_csv(
        "remove22.csv", index=False, float_format="%.10g"
    )
    pd.DataFrame(maps).to_csv("dropfields.csv", index=False, float_format="%.5f")


if __name__ == "__main__":
    check()
