"""Score the Rubin and VST solution on fresh measurements only."""

from tracks import *


def select(q):
    return ((q.site == "F51") & (q.band == "y")) | (
        (q.site == "Q55") & (q.exp >= 60) & q.band.isin(list("gri"))
    )


def main(cache=None):
    q = pd.read_csv("responses.csv").query("status=='used'")
    q = q[select(q)]
    if cache:
        z = np.load(cache / "arrays.npz")
        a = pd.DataFrame({i: np.rint(z[i + "_2"][1:] * 1000) for i in q.id})
        a.to_csv("reverse.csv", index=False, float_format="%.0f")
    else:
        a = pd.read_csv("reverse.csv")
    for name, sub in [
        ("PS_y", q[q.site == "F51"]),
        ("SM_gri", q[q.site == "Q55"]),
        ("joint", q),
    ]:
        rng = np.random.default_rng(63019)
        bins = []
        for night, g in sub.groupby("night"):
            y = a[g.id].dropna().to_numpy() / 1000
            bins.append(
                np.r_[g.z2.sum(), y[rng.choice(len(y), size=65535)].sum(axis=1)]
            )
        w = np.sum(bins, axis=0) / np.sqrt(len(sub))
        print("VST + Rubin", name, len(sub), round(w[0], 4), (w[1:] >= w[0]).sum())


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
