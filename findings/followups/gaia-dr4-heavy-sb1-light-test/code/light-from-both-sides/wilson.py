"""Can one mass ratio explain the five observations of 2M21384695+0049371?"""

import sys

sys.dont_write_bytecode = True
from benchmark import HERE, pd, write
from scipy.optimize import minimize_scalar


def profile(q, visits):
    # Independent, Gaussian velocity errors in both components, each epoch has a free true RV.
    weight = 1 / (visits.e_RVel1**2 + q**2 * visits.e_RVel2**2)
    y = visits.rv + q * visits.rv2
    intercept = (weight * y).sum() / weight.sum()
    return (weight * (y - intercept) ** 2).sum(), intercept / (1 + q)


def main():
    all_visits = pd.read_csv(HERE / "witnesses.csv")
    x = all_visits[all_visits.ID == "2M21384695+0049371"]
    assert len(x) == 5
    rows = []
    for drop in [None] + list(x.index):
        t = x[x.index != drop]
        opt = minimize_scalar(
            lambda q: profile(q, t)[0], bounds=(0.01, 5), method="bounded"
        )
        assert opt.success
        chi, gamma = profile(opt.x, t)
        rows.append(
            dict(
                ID=t.ID.iloc[0],
                omit_mjd=x.at[drop, "mjd"] if drop is not None else None,
                n=len(t),
                q=opt.x,
                gamma=gamma,
                chi2=chi,
                dof=len(t) - 2,
                gamma_minus_gaia=gamma - t.center_of_mass_velocity.iloc[0],
            )
        )
    write(pd.DataFrame(rows), "wilson.csv")


if __name__ == "__main__":
    main()
