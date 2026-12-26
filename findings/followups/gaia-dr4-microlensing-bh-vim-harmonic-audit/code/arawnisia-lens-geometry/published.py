"""At the Wicker et al. Table 4 brightness ratios, refit the geometry from scratch."""

from check import *


def refit():
    rows = []
    for w in data("published").itertuples():
        f = 1 / (1 + w.blend_over_source)
        for s in [-1, 1]:
            guesses = list(seeds(f, s))
            for name, weight in [("blind", 0), ("joint", 1)]:
                fits = [solver(p, f, sw=weight) for p in guesses]
                sol, nums = min(fits, key=lambda a: a[0].cost)
                summary = result(sol, nums, name, f)
                p = pd.Series(sol.x, index=ALL)
                predicted = separation(p, "lens")
                norm = np.linalg.norm(predicted[2])
                mass = p.theta / (8.144 * np.hypot(p.pn, p.pe))
                bg, ratio = colours(data("colours").dropna())
                rows.append(
                    dict(
                        ratio_from=w.solution,
                        **summary,
                        sep=norm,
                        mass=mass,
                        blend_colour=contrast(bg, ratio, f),
                    )
                )
    return pd.DataFrame(rows)


if __name__ == "__main__":
    q = refit()
    q.to_csv(ROOT / "refits.csv", index=False)
    print(
        q[
            [
                "ratio_from",
                "fs",
                "sign",
                "label",
                "B0",
                "img",
                "score",
                "theta",
                "ps",
                "te",
                "pn",
                "pe",
                "sep",
                "mass",
                "blend_colour",
            ]
        ]
        .round(4)
        .to_string(index=False)
    )
