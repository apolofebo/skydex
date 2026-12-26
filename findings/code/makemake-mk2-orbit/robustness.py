from orbit import *


def ac(v):
    return np.array(
        [
            v[0],
            v[1],
            np.rad2deg(v[2]) % 360,
            np.rad2deg(np.arccos(v[3])),
            np.rad2deg(v[4]) % 360,
        ]
    )


def search():
    results = []
    for per in 1 / (1 / 18.0432 + np.arange(-14, 16) / 2925):
        for a, seed in enumerate(seeds(per)):
            f = fit(seed, offset, u)
            g = fit([*f.x, 0.0, 0.0], offset, u)
            results.append(
                [per, a, f.x[0], 2 * f.cost, g.x[0], 2 * g.cost, np.hypot(*g.x[-2:])]
            )
    alg = pd.DataFrame(
        results,
        columns=[
            "start",
            "side",
            "period_circular",
            "chi2_circular",
            "period_elliptical",
            "chi2_elliptical",
            "eccentricity",
        ],
    )
    alg.to_csv("aliases.csv", index=False)
    print(alg.sort_values("chi2_elliptical").head(7).to_string())


def hold():
    rows = []
    for ix in np.where(np.isfinite(u))[0]:
        z = u.copy()
        z[ix] = np.nan
        f = fit(seeds()[0], offset, z)
        dx, dy = (orbit(f.x) - offset)[ix]
        rows.append([obs.visit.iloc[ix], dx, dy, np.hypot(dx, dy), f.x[0]])
    R = pd.DataFrame(
        rows, columns=["visit", "delta_east_mas", "delta_north_mas", "miss_mas", "P_d"]
    )
    R.to_csv("leaveout.csv", index=False)
    print(R)


def fitpair():
    n = obs.mjd > 60000
    for mask in [~n]:
        for s in seeds():
            f = fit(s, offset, np.where(mask, u, np.nan))
            print("prior", ac(f.x), f.cost, np.round(orbit(f.x)[n] - offset[n]))
    for j in [1, 2]:
        result = fit(seeds()[0], offset, u * j)
        print("coordinates", ac(result.x))


if __name__ == "__main__":
    hold()
    fitpair()
    search()
