"""Second program, part 3: solve all flybys together for the time offset of every period.

Only the dates of the periods come from the first program, not its offsets. Every flyby has its own orbit and one common
time shift. That shift is free for an ordinary flyby, which then only compares stations with each other, and held at zero
for a flyby with radar echoes. Errors come from drawing the asteroids anew many times (bootstrap), enlarged by the factor
by which separate halves of the asteroids scatter more than that.
"""
import pickle

import numba
import numpy as np
import pandas as pd
import scipy.linalg
import scipy.sparse

from common import DATA, PAST_YEAR, folder
from second_fit import NIGHT, RIGHT, extra_scatter, five_years
from second_motion import PARTIALS

ZERO_SD = 0.06                  # s, common time shift allowed to a flyby with radar
FREEDOM = 4                     # of the Student t distribution that describes the nights
ROUNDS, ROUNDS_FOR_HALVES = 10, 6
DRAWS, SPLITS = 200, 8
MEDIAN_OF_CHI2 = 0.918          # median of chi-squared for 8 splits, in units of its mean


class Flybys:
    """The normal equations of all station nights, in the order of the flybys."""

    def __init__(self, fits):
        self.fits = fits
        self.asteroid = pd.factorize(np.array([f["des"] for f in fits]))[0]
        count = np.array([len(f["unit"]) for f in fits])
        self.edges = np.r_[0, np.cumsum(count)]
        self.flyby = np.repeat(np.arange(len(fits)), count)
        self.unit, self.mjd, self.speed, self.along, self.across = (
            np.concatenate([f[k] for f in fits]) for k in ("unit", "mjd", "speed", "products_a", "products_c"))
        self.speed = np.maximum(self.speed, 1e-3)
        self.radar = [(i, f["radar"]) for i, f in enumerate(fits) if "radar" in f]

    def noise_groups(self):
        """Nights that share their scatter: a station in five years, or a rarely seen station, or all the rest."""
        label = pd.Series(self.unit) + " " + pd.Series(five_years(self.mjd)).astype(str)
        label = label.where(label.map(label.value_counts()) >= 12, self.unit)
        label = label.where(label.map(label.value_counts()) >= 8, "few nights")
        return pd.factorize(label)[0]


def read_periods(split_at=None):
    """Unit and dates of the periods. With split_at, the last period of a unit is cut at that date (MJD)."""
    periods = pd.read_csv(DATA / "solution/periods.csv", dtype={"unit": str})[["period", "unit", "first_mjd", "last_mjd"]]
    if split_at:
        periods = periods.sort_values(["unit", "first_mjd"])
        ends = periods[~periods.duplicated("unit", keep="last") & (periods.first_mjd < split_at) & (periods.last_mjd > split_at)]
        periods.loc[ends.index, "last_mjd"] = split_at
        periods = pd.concat([periods, ends.assign(first_mjd=split_at, period=ends.period + "+")], ignore_index=True)
    return periods.sort_values(["unit", "first_mjd"]).reset_index(drop=True)


def number_nights(data, periods):
    """Number of the period of every night. A unit without dated periods gets one number of its own."""
    number, count = np.empty(len(data.unit), int), len(periods)
    dates = {unit: (g.index.to_numpy(), g.first_mjd.to_numpy()) for unit, g in periods.groupby("unit")}
    for unit, rows in pd.Series(np.arange(len(data.unit))).groupby(data.unit).indices.items():
        if unit in dates:
            numbers, start = dates[unit]
            number[rows] = numbers[np.maximum(np.searchsorted(start, data.mjd[rows] + 0.5, side="right") - 1, 0)]
        else:
            number[rows] = count
            count += 1
    return number, count


def without_night(products, prior):
    """Eliminate the effect of every night, which has the variance `prior`."""
    column = products[:, :, NIGHT]
    return products - column[:, :, None] * (column / (products[:, NIGHT, NIGHT] + 1 / prior)[:, None])[:, None, :]


@numba.njit(cache=True)
def eliminate_orbits(edges, start, local, along, across, weight_a, weight_c, extra, blocks, right, answer, inverse):
    """Solve every flyby for its orbit and common shift; what is left are equations for the station offsets.

    along, across: products [7 orbit parameters, time offset, measured value] of every night.
    extra: normal matrix and right side of each flyby from radar and priors.
    Fills the normal matrix (blocks) and right side for the periods in a flyby, and the answer of the orbit to them."""
    place = 0
    for f in range(len(edges) - 1):
        k = start[f + 1] - start[f]
        normal, mixed, own = extra[f, :, :8].copy(), np.zeros((8, k + 1)), np.zeros((k, k + 1))
        mixed[:, k] = extra[f, :, 8]
        for g in range(edges[f], edges[f + 1]):
            for i in range(8):
                for j in range(8):
                    normal[i, j] += weight_a[g] * along[g, i, j]
                    if i < NIGHT and j < NIGHT:
                        normal[i, j] += weight_c[g] * across[g, i, j]
                mixed[i, local[g]] += weight_a[g] * along[g, i, NIGHT]
                mixed[i, k] += weight_a[g] * along[g, i, RIGHT]
                if i < NIGHT:
                    mixed[i, k] += weight_c[g] * across[g, i, RIGHT]
            own[local[g], local[g]] += weight_a[g] * along[g, NIGHT, NIGHT]
            own[local[g], k] += weight_a[g] * along[g, NIGHT, RIGHT]
        size = 1 / np.sqrt(np.diag(normal))
        scaled = normal * size
        for i in range(8):
            scaled[i] *= size[i]
            scaled[i, i] += 1e-13
        inverse[f] = np.linalg.inv(scaled) * size
        for i in range(8):
            inverse[f, i] *= size[i]
        solved = inverse[f] @ mixed
        own -= mixed[:, :k].T.copy() @ solved
        blocks[place:place + k * k] = own[:, :k].copy().ravel()
        right[start[f]:start[f + 1]] = own[:, k]
        answer[start[f]:start[f + 1]] = solved[:, :k].T
        answer[len(right) + f] = solved[:, k]
        place += k * k


def solve(data, number, count, rounds=ROUNDS):
    """Offsets of all periods, and the sparse equations behind them for the bootstrap."""
    flybys = len(data.edges) - 1
    # the periods that occur in every flyby
    pairs, place = np.unique(data.flyby * count + number, return_inverse=True)
    pair_flyby, member = pairs // count, pairs % count
    start = np.searchsorted(pair_flyby, np.arange(flybys + 1))
    local, size = place - start[data.flyby], np.diff(start)
    row = np.concatenate([np.repeat(member[a:b], b - a) for a, b in zip(start[:-1], start[1:])])
    column = np.concatenate([np.tile(member[a:b], b - a) for a, b in zip(start[:-1], start[1:])])
    blocks, right = np.empty(len(row)), np.empty(len(member))
    answer, inverse = np.empty((len(member) + flybys, 8)), np.empty((flybys, 8, 8))

    group = data.noise_groups()
    rows_of = [r for r in pd.Series(np.arange(len(group))).groupby(group).indices.values() if len(r) >= 8]
    jitter, shift = np.full(group.max() + 1, 0.2), np.full(group.max() + 1, 0.12)          # s and arcsec
    weight_a, weight_c = np.ones(len(group)), np.ones(len(group))
    radar_weight = [np.ones(len(r["left"])) for _, r in data.radar]
    variance_a, variance_c = 1 / data.along[:, NIGHT, NIGHT], 1 / data.across[:, NIGHT, NIGHT]
    a1_prior, a1_change = (np.array([f[k] for f in data.fits]) for k in ("a1_prior", "a1_change"))

    for n_round in range(rounds):
        extra = np.zeros((flybys, 8, 9))
        extra[:, range(6), range(6)] = 1e-14
        extra[:, 6, 6], extra[:, 6, 8] = 1 / a1_prior**2, -a1_change / a1_prior**2
        extra[:, 7, 7] = 1e-6                                       # the common shift is free
        for (i, r), w in zip(data.radar, radar_weight):
            scaled = r["slopes"] * (w / r["sigma"] ** 2)[:, None]
            extra[i, :7, :7] += scaled.T @ r["slopes"]
            extra[i, :7, 8] += scaled.T @ r["left"]
            extra[i, 7, 7] = 1 / ZERO_SD**2                         # radar sets the zero
        prior_a, prior_c = jitter[group] ** 2 + (shift[group] / data.speed) ** 2, shift[group] ** 2
        eliminate_orbits(data.edges, start, local, without_night(data.along, prior_a), without_night(data.across, prior_c),
                         weight_a, weight_c, extra, blocks, right, answer, inverse)
        left_side = scipy.sparse.csr_matrix((blocks, (row * count + column, np.repeat(np.arange(flybys), size**2))),
                                            shape=(count**2, flybys))
        right_side = scipy.sparse.csr_matrix((right, (member, pair_flyby)), shape=(count, flybys))
        offset, covariance = solve_offsets(left_side, right_side, np.ones(flybys), n_round == rounds - 1)
        if n_round == rounds - 1:
            break
        # orbits for these offsets, and what every night says about its own offset
        change = answer[len(member):].copy()
        np.subtract.at(change, pair_flyby, answer[:len(member)] * offset[member, None])
        of_night = change[data.flyby]
        measured = ((data.along[:, NIGHT, RIGHT] - (data.along[:, NIGHT, :PARTIALS] * of_night[:, :PARTIALS]).sum(1)) * variance_a
                    - of_night[:, PARTIALS])
        sideways = (data.across[:, NIGHT, RIGHT] - (data.across[:, NIGHT, :PARTIALS] * of_night[:, :PARTIALS]).sum(1)) * variance_c
        left = measured - offset[number]
        for k, (i, r) in enumerate(data.radar):
            miss = np.abs(r["left"] - r["slopes"] @ change[i, :PARTIALS]) / r["sigma"]
            radar_weight[k] = np.minimum(1, (3 / np.maximum(miss, 1e-9)) ** 2)
        if n_round > 0:
            for rows in rows_of:
                g = group[rows[0]]
                shift[g] = np.clip(extra_scatter(sideways[rows], variance_c[rows], 2.0), 0.03, 1)
                fast = rows[data.speed[rows] > 0.15]
                fast = fast if len(fast) >= 8 else rows
                jitter[g] = max(0.02, extra_scatter(left[fast], variance_a[fast] + (shift[g] / data.speed[fast]) ** 2, 10.0))
        prior_a, prior_c = jitter[group] ** 2 + (shift[group] / data.speed) ** 2, shift[group] ** 2
        weight_a = (FREEDOM + 1) / (FREEDOM + left**2 / (variance_a + prior_a))
        weight_c = (FREEDOM + 1) / (FREEDOM + sideways**2 / (variance_c + prior_c))
    return offset, np.sqrt(np.diag(covariance)), left_side, right_side


def solve_offsets(left_side, right_side, weight, with_covariance=False):
    count = right_side.shape[0]
    normal = (left_side @ weight).reshape(count, count)
    normal[np.diag_indices(count)] += 1 / 20**2                    # a loose prior of 20 s
    factor = scipy.linalg.cho_factor(normal, lower=True, overwrite_a=True)
    return (scipy.linalg.cho_solve(factor, right_side @ weight),
            scipy.linalg.cho_solve(factor, np.eye(count)) if with_covariance else None)


def bootstrap(data, left_side, right_side, seed=5):
    """Standard deviation of the offsets when every asteroid gets a random weight."""
    rng = np.random.default_rng(seed)
    draws = [solve_offsets(left_side, right_side, rng.exponential(size=data.asteroid.max() + 1)[data.asteroid])[0]
             for _ in range(DRAWS)]
    return np.std(draws, axis=0)


def scatter_of_halves(data, number, count, error, seed=77):
    """Factor by which the halves of the asteroids differ more than the errors say."""
    rng, squares = np.random.default_rng(seed), []
    for _ in range(SPLITS):
        first = rng.random(data.asteroid.max() + 1) < 0.5
        offsets = []
        for half in (first, ~first):
            mine = half[data.asteroid]
            part = Flybys([f for f, m in zip(data.fits, mine) if m])
            numbers = number[mine[data.flyby]]
            offset = solve(part, numbers, count, ROUNDS_FOR_HALVES)[0]
            offset[np.bincount(numbers, minlength=count) == 0] = np.nan
            offsets.append(offset)
        squares.append(((offsets[0] - offsets[1]) / 2) ** 2)
    ratio = np.mean(squares, axis=0) / error**2
    return max(1.0, float(np.sqrt(np.nanmedian(ratio) / MEDIAN_OF_CHI2)))


def measure(data, periods, factor=None):
    number, count = number_nights(data, periods)
    offset, formal, left_side, right_side = solve(data, number, count)
    error = np.maximum(formal, bootstrap(data, left_side, right_side))
    dated = np.arange(count) < len(periods)
    if factor is None:
        factor = scatter_of_halves(data, number, count, np.where(dated, error, np.nan))
        print(f"halves of the asteroids scatter {factor:.2f} times more than the bootstrap says")
    fast = data.speed > 0.12
    asteroids = pd.Series(data.asteroid[data.flyby][fast]).groupby(number[fast]).nunique().reindex(range(count), fill_value=0)
    table = periods.assign(offset_s=offset[dated], error_s=factor * error[dated], asteroids=asteroids[dated].to_numpy())
    return table[table.asteroids > 0], factor


def main():
    data = Flybys([fit for path in sorted((DATA / "second_fits").glob("*.pickle")) for fit in pickle.loads(path.read_bytes())])
    print(len(data.fits), "flybys of", data.asteroid.max() + 1, "asteroids,", len(data.unit), "station nights,",
          len(data.radar), "flybys with radar", flush=True)
    target = folder("second_solution")
    table, factor = measure(data, read_periods())
    table.to_csv(target / "periods.csv", index=False)
    past_year, _ = measure(data, read_periods(split_at=PAST_YEAR), factor)
    past_year[past_year.first_mjd >= PAST_YEAR].to_csv(target / "past_year.csv", index=False)
    print(len(table), "periods,", (past_year.first_mjd >= PAST_YEAR).sum(), "parts in the past year")


if __name__ == "__main__":
    main()
