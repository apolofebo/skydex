"""Step 8: decide for which periods the evidence repeats.

"off"              all of these hold:
                   - at least 8 asteroids, whose weights are worth 6 equal ones or more
                   - both programs find an offset above 5 standard errors, and above 0.25 s with 95% confidence
                   - two separate halves of the asteroids agree
                   - a constant offset in time fits at least as well as a constant shift on the sky
"speed-dependent"  passes all but the last in the first program, but a constant shift on the sky fits clearly better
"good"             at least 8 asteroids, and in both programs within 0.2 s of zero with two standard errors added
"measured"         at least 8 asteroids and a standard error below 0.25 s
"weak"             everything else; these stations are not named

A station is called "still off" only if the past year alone shows it in both programs, with the same sign, more than
0.25 s and more than 3 standard errors.
"""
import argparse
import json

import numpy as np
import pandas as pd

from common import DATA, PAST_YEAR
from joint_model import FREEDOM, Solved

EXTRA_ERROR = 1.15              # the halves scatter 10 to 15% more than their formal errors
ZERO_ERROR = 0.04               # s; the two programs differ by 0.02 to 0.04 s on average, depending on how the periods are joined


def fit_line(design, y, variance):
    """Student t regression: coefficients and deviance."""
    weight = 1 / variance
    for _ in range(30):
        beta = np.linalg.solve(design.T @ (design * weight[:, None]), design.T @ (weight * y))
        left = y - design @ beta
        weight = (FREEDOM + 1) / (FREEDOM + left**2 / variance) / variance
    return beta, (FREEDOM + 1) * np.log1p(left**2 / variance / FREEDOM).sum()


def total_error(error):
    return np.hypot(EXTRA_ERROR * error, ZERO_ERROR)


def add_halves(solved):
    """Solve again with either half of the asteroids."""
    periods, des = solved.periods, solved.nights.des
    names = pd.Series(pd.unique(des))
    half = des.map(dict(zip(names, pd.util.hash_pandas_object(names, index=False) % 2))).to_numpy()
    for i, name in enumerate("AB"):
        use = half == i
        result, count = solved.again(use), solved.asteroids(use)
        periods[f"offset_{name}"], periods[f"error_{name}"] = result["offset"], result["error"]
        periods[f"asteroids_{name}"] = count
        periods.loc[count == 0, [f"offset_{name}", f"error_{name}"]] = np.nan
    periods["halves_pull"] = (periods.offset_A - periods.offset_B) / np.hypot(periods.error_A, periods.error_B)


def add_kind_of_shift(solved):
    """Does the offset grow with speed on the sky like an error in time, or is it a constant shift on the sky?

    Also counts the effective number of asteroids behind each period."""
    periods, nights, group = solved.periods, solved.nights, solved.group
    ok = (group >= 0) & np.isfinite(nights.measured)
    for i, g in nights[ok].groupby(group[ok]):
        y, variance = g.measured.to_numpy(), (g.measured_variance + g.scatter**2).to_numpy()
        _, in_time = fit_line(np.ones((len(g), 1)), y, variance)
        shift, on_sky = fit_line(1 / g.speed.to_numpy()[:, None], y, variance)
        periods.loc[i, "deviance_shift_minus_time"] = on_sky - in_time
        periods.loc[i, "sky_shift_arcsec"] = -shift[0]
        weight = 1 / variance * (FREEDOM + 1) / (FREEDOM + (y - periods.offset_s[i]) ** 2 / variance)
        by_asteroid = pd.Series(weight, index=g.des).groupby(level=0).sum()
        periods.loc[i, "effective_asteroids"] = by_asteroid.sum() ** 2 / (by_asteroid**2).sum()


def add_past_year(solved):
    """Offsets from the past year alone, for the last period of every unit."""
    periods = solved.periods
    last = periods.last_mjd == periods.groupby("unit").last_mjd.transform("max")
    chosen = np.flatnonzero(last & (periods.last_mjd >= PAST_YEAR))
    group, recent = solved.group.copy(), (solved.nights.mjd >= PAST_YEAR).to_numpy()
    for i, period in enumerate(chosen):
        group[recent & (solved.group == period)] = len(periods) + i
    result = solved.model.solve(group, solved.label, scatter0=solved.scatter, iterations=5)
    asteroids = solved.nights.des.groupby(group).nunique()
    for i, period in enumerate(chosen):
        k = len(periods) + i
        if k in asteroids.index:
            periods.loc[period, ["past_year_s", "past_year_error_s", "past_year_asteroids"]] = (
                result["offset"][k], total_error(result["error"][k]), asteroids[k])


def add_second_program(periods):
    whole = pd.read_csv(DATA / "second_solution/periods.csv").set_index("period")
    recent = pd.read_csv(DATA / "second_solution/past_year.csv")
    recent = recent.set_index(recent.period.str.rstrip("+"))
    for prefix, table in (("second", whole), ("second_past_year", recent)):
        periods[f"{prefix}_s"] = periods.period.map(table.offset_s)
        periods[f"{prefix}_error_s"] = periods.period.map(np.hypot(table.error_s, ZERO_ERROR))


def is_large(offset, error):
    """Above 5 standard errors, and above 0.25 s with 95% confidence."""
    return (offset.abs() > 5 * error) & (offset.abs() - 1.645 * error > 0.25)


def is_seen(offset, error, sign):
    """The rule for the past year, which has fewer nights."""
    return (offset * sign > 0.25) & (offset * sign > 3 * error)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--nights", default="nights")
    parser.add_argument("--solution", default="solution")
    parser.add_argument("--first-program-only", action="store_true", help="for the sideways control")
    options = parser.parse_args()
    solved = Solved(options.nights, options.solution, "periods.csv")
    add_halves(solved)
    add_kind_of_shift(solved)
    add_past_year(solved)

    p = solved.periods
    p["total_error_s"] = total_error(p.error_s)
    sign = np.sign(p.offset_s)
    halves = ((p.asteroids_A >= 3) & (p.asteroids_B >= 3) & (np.sign(p.offset_A) == np.sign(p.offset_B))
              & (p.offset_A.abs() > 2 * p.error_A) & (p.offset_B.abs() > 2 * p.error_B) & (p.halves_pull.abs() < 3.5))
    enough = p.asteroids >= 8
    repeats = halves & enough & (p.effective_asteroids >= 6) & is_large(p.offset_s, p.total_error_s)
    in_time = p.deviance_shift_minus_time >= 0
    on_time = p.offset_s.abs() + 2 * p.total_error_s < 0.2
    if not options.first_program_only:
        add_second_program(p)
        in_time &= is_large(p.second_s, p.second_error_s) & (np.sign(p.second_s) == sign)
        on_time &= p.second_s.abs() + 2 * p.second_error_s < 0.2
    p["status"] = np.select([repeats & in_time, repeats & (p.deviance_shift_minus_time < -4), enough & on_time,
                             enough & (p.total_error_s < 0.25)], ["off", "speed-dependent", "good", "measured"], "weak")
    if not options.first_program_only:
        recent = (p.status == "off") & p.past_year_s.notna()
        still = (is_seen(p.past_year_s, p.past_year_error_s, sign)
                 & is_seen(p.second_past_year_s, p.second_past_year_error_s, sign))
        p["still_off"] = np.where(recent, np.where(still, "yes", "not shown"), "")

    p.to_csv(DATA / options.solution / "evidence.csv", index=False)
    print(p.status.value_counts().to_dict(), "| stations off at some time:", p[p.status == "off"].station.nunique())


if __name__ == "__main__":
    main()
