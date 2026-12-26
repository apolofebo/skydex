"""Free linear movement on four direct 2022 maps, separate from the static-field projection."""

from stacks import *


def fit(z, write=False):
    t = pd.read_csv("images.csv").iloc[25:29]
    a = t[["ra", "dec"]].values
    p = (a - a.mean(0)) * [3600 * np.cos(np.radians(a[:, 1].mean())), 3600.0]
    span = np.ptp(t.mjd.values)
    r = (t.mjd.to_numpy() - t.mjd.mean()) / span
    paths = p[-1] - p[0]
    vals = np.array([spline_filter(z["dirm" + str(i)]) for i in range(25, 29)])

    def objective(v):
        # The maps use offsets relative to each exposure's nominal position.
        start = np.asarray(v[:2])
        pos = start + r[:, None] * np.asarray(v[2:]) - p
        return -np.mean([float(at(u, *xy, True)) for u, xy in zip(vals, pos)])

    rows = []
    for label, m in [
        ("fixed", np.zeros(2)),
        ("reversed", -paths),
        ("predicted", paths),
        ("free", None),
    ]:
        sols = []
        for base in ([paths, [0.0, 0.0], -paths] if m is None else [m]):
            sol = minimize(
                objective,
                np.r_[0.0, 0.0, base],
                method="L-BFGS-B",
                bounds=[(-1, 1), (-1, 1)]
                + ([(-3, 3)] * 2 if m is None else [(i, i) for i in base]),
            )
            sols.append(sol)
        sol = min(sols, key=lambda x: x.fun)
        rows.append([label, span * 1440, *sol.x, np.linalg.norm(sol.x[2:]), -sol.fun])
    v = pd.DataFrame(
        rows, columns="model minutes east north travel_e travel_n length mean_response".split()
    )
    print(v.round(4))
    return writeorcheck(v, "trail", write)


if __name__ == "__main__":
    fit(read(), True)
