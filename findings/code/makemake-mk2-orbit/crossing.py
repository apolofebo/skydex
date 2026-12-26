"""Can a constant orbital plane yield a small projected separation in 2023–27?
Minimize using a soft one-sided penalty in km, then report data residuals alone.
This is a multi-start local sensitivity analysis, not a global exclusion.
"""

from replay import *

dates, yrs, lines = track()
lines = lines[(yrs >= 2023) & (yrs <= 2027)]


def lower(w):
    return (1 - np.linalg.norm(w[5:])) * w[1] * np.min(abs(lines @ pole(w)))


def capped(seed, err, threshold=900.0):
    sel = np.isfinite(err)

    def fun(w):
        data = ((orbit(w)[sel] - offset[sel]) / err[sel, None]).ravel()
        return np.r_[data, max(0.0, lower(w) - threshold) / 2.0]

    low = np.array([15, 1e4, -20, -0.6, -20, -0.35, -0.35])[: len(seed)]
    high = np.array([21, 4e4, 20, 0.6, 20, 0.35, 0.35])[: len(seed)]
    return least_squares(
        fun,
        seed,
        bounds=(low, high),
        ftol=1e-9,
        xtol=1e-11,
        x_scale="jac",
        max_nfev=480,
    )


def run():
    rows = []
    for err, sigma in [
        (u, "nominal"),
        (np.where(np.isfinite(u), 20.0, np.nan), "20mas"),
    ]:
        for per in 1 / (1 / 18.0432 + np.arange(-3, 4) / 2925):
            for side, w in enumerate(seeds(per)):
                a = fit(w, offset, err)
                b = fit([*a.x, 0.0, 0.0], offset, err)
                for kind, start in [("circular", a), ("elliptical", b)]:
                    r = capped(start.x, err)
                    rows.append(
                        dict(
                            errors=sigma,
                            kind=kind,
                            side=side,
                            seed=per,
                            free_chi2=2 * start.cost,
                            free_lower=lower(start.x),
                            required_chi2=np.sum(r.fun[:-1] ** 2),
                            required_lower=lower(r.x),
                            required_period=r.x[0],
                            required_ecc=np.linalg.norm(r.x[5:]),
                            status=r.status,
                        )
                    )
    t = pd.DataFrame(rows)
    print(
        t.groupby(["errors", "kind"])[
            ["free_chi2", "required_chi2", "required_lower", "status"]
        ].min()
    )
    print(
        t.sort_values("required_chi2")
        .groupby(["errors", "kind"])
        .head(2)
        .round(3)
        .to_string()
    )
    t.to_csv("crossing.csv", index=False)


if __name__ == "__main__":
    run()
