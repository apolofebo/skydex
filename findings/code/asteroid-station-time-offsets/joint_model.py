"""The joint model of all station nights.

offset of a station night = offset of its period + nightly scatter (Student t, 5 degrees of freedom,
one width per station). The orbits were eliminated before, so each flyby links its nights through the
information matrix diag(q) - U U^T with right-hand side h.
"""
import numba
import numpy as np
import pandas as pd
import scipy.linalg

from common import DATA, year

FREEDOM = 5.0
THREADS = 4


@numba.njit(cache=True)
def free_common_shift(edges, q, h, u, precision):
    """Add a column to U that lets each flyby have a free time shift common to all its nights.

    precision: prior precision of the shift per flyby; infinity means no shift is allowed.
    """
    n, k = u.shape
    wide, right = np.zeros((n, k + 1)), h.copy()
    wide[:, :k] = u
    for f in range(len(edges) - 1):
        i, j = edges[f], edges[f + 1]
        if not np.isfinite(precision[f]):
            continue
        column = q[i:j].copy()
        for a in range(k):
            column -= u[i:j, a] * u[i:j, a].sum()
        information = column.sum()
        if information < 1e-9 * q[i:j].sum() + 1e-12:
            continue
        total = information + precision[f]
        wide[i:j, k] = column / np.sqrt(total)
        right[i:j] -= column * h[i:j].sum() / total
    return wide, right


@numba.njit(cache=True, parallel=True)
def normal_equations(edges, q, h, u, tight, group, n_groups):
    """Normal equations for the group offsets. tight = 1 / variance of the nightly scatter."""
    flybys, k, n = len(edges) - 1, u.shape[1], len(q)
    inverse = np.zeros((flybys, k, k))
    solved, left, middle = np.zeros(n), np.zeros((n, k)), np.zeros((n, k))
    for f in numba.prange(flybys):
        i, j = edges[f], edges[f + 1]
        core = np.eye(k) * (1 + 1e-9)
        projected = np.zeros(k)
        for r in range(i, j):
            t = 1 / (q[r] + tight[r])
            for a in range(k):
                projected[a] += u[r, a] * t * h[r]
                for b in range(k):
                    core[a, b] -= u[r, a] * t * u[r, b]
        core = np.linalg.inv(core)
        inverse[f] = core
        back = np.zeros(k)
        for a in range(k):
            for b in range(k):
                back[a] += core[a, b] * projected[b]
        for r in range(i, j):
            t = 1 / (q[r] + tight[r])
            solved[r] = h[r] * t
            for a in range(k):
                solved[r] += u[r, a] * t * back[a]
            if group[r] >= 0:
                for a in range(k):
                    left[r, a] = tight[r] * u[r, a] * t
                for a in range(k):
                    for b in range(k):
                        middle[r, a] += left[r, b] * core[b, a]
    parts, right = np.zeros((THREADS, n_groups, n_groups)), np.zeros(n_groups)
    for r in range(n):
        if group[r] >= 0:
            right[group[r]] += tight[r] * solved[r]
            parts[0, group[r], group[r]] += tight[r] - tight[r] * tight[r] / (q[r] + tight[r])
    for thread in numba.prange(THREADS):
        place = np.full(n_groups, -1, np.int64)
        for f in range(thread, flybys, THREADS):
            i, j = edges[f], edges[f + 1]
            present, m = np.empty(j - i, np.int64), 0
            for r in range(i, j):
                if group[r] >= 0 and place[group[r]] < 0:
                    place[group[r]] = m
                    present[m] = group[r]
                    m += 1
            sum_middle, sum_left = np.zeros((m, k)), np.zeros((m, k))
            for r in range(i, j):
                if group[r] >= 0:
                    for a in range(k):
                        sum_middle[place[group[r]], a] += middle[r, a]
                        sum_left[place[group[r]], a] += left[r, a]
            for x in range(m):
                for y in range(m):
                    s = 0.0
                    for a in range(k):
                        s += sum_middle[x, a] * sum_left[y, a]
                    parts[thread, present[x], present[y]] -= s
            for x in range(m):
                place[present[x]] = -1
    matrix = parts[0]
    for thread in range(1, THREADS):
        matrix += parts[thread]
    return matrix, right, inverse


@numba.njit(cache=True, parallel=True)
def nightly_offsets(edges, q, h, u, tight, mean, inverse):
    """Best offset of every station night, and its variance, given the group offsets."""
    n, k = u.shape
    value, variance = np.zeros(n), np.zeros(n)
    for f in numba.prange(len(edges) - 1):
        i, j = edges[f], edges[f + 1]
        projected, back = np.zeros(k), np.zeros(k)
        for r in range(i, j):
            t = (h[r] + tight[r] * mean[r]) / (q[r] + tight[r])
            for a in range(k):
                projected[a] += u[r, a] * t
        for a in range(k):
            for b in range(k):
                back[a] += inverse[f, a, b] * projected[b]
        for r in range(i, j):
            t = 1 / (q[r] + tight[r])
            value[r], variance[r] = (h[r] + tight[r] * mean[r]) * t, t
            for a in range(k):
                value[r] += u[r, a] * t * back[a]
                for b in range(k):
                    variance[r] += u[r, a] * t * inverse[f, a, b] * u[r, b] * t
    return value, variance


class JointModel:
    """All station nights of a reduced data set, ready to be solved for any grouping."""

    def __init__(self, name):
        nights = pd.read_parquet(DATA / name / "reduced.parquet").sort_values(["flyby_id", "night"]).reset_index(drop=True)
        nights["year"] = year(nights.mjd)
        self.nights = nights
        flyby = nights.flyby_id.to_numpy()
        self.edges = np.flatnonzero(np.r_[True, flyby[1:] != flyby[:-1], True]).astype(np.int64)
        self.q, self.h0 = nights.q.to_numpy().copy(), nights.h.to_numpy().copy()
        self.u0 = np.ascontiguousarray(nights[[f"u{k}" for k in range(6)]].to_numpy())
        # Earth's rotation alone fixes the common time of a flyby only to within a bias of about 0.2 s. So an
        # ordinary flyby may only compare stations; radar or an extremely close pass sets the absolute zero.
        flybys = pd.read_csv(DATA / name / "flybys.csv")
        self.radar_fixed = (flybys.radar & (flybys.common_all > 10 * flybys.common_optical)).to_numpy()
        self.very_close = (flybys.common_optical > 25).to_numpy() & ~self.radar_fixed
        self.fix_zero(self.radar_fixed | self.very_close)

    def fix_zero(self, absolute):
        """absolute: flybys whose common time shift is taken at face value."""
        u, self.h = free_common_shift(self.edges, self.q, self.h0, self.u0, np.where(absolute, np.inf, 1e-4))
        self.u = np.ascontiguousarray(u)

    def solve(self, group, scatter_group, scatter0=0.4, use=None, iterations=60, tolerance=0.02, prior_sd=20.0,
              freedom=FREEDOM):
        """Offsets of the groups (-1 = no group) and the nightly scatter of the scatter groups."""
        n_groups = int(group.max()) + 1
        member = group >= 0 if use is None else (group >= 0) & use
        group = np.where(member, group, -1).astype(np.int64)
        label, names = pd.factorize(scatter_group)
        count = np.bincount(label[member], minlength=len(names))
        scatter = np.broadcast_to(np.asarray(scatter0, float), len(names)).copy()
        weight = np.ones(len(group))
        for _ in range(iterations):
            variance = np.where(member, scatter[label] ** 2 / weight, 1e7)        # 1e7: no information
            matrix, right, inverse = normal_equations(self.edges, self.q, self.h, self.u, 1 / variance, group, n_groups)
            matrix[np.diag_indices(n_groups)] += 1 / prior_sd**2
            factor = scipy.linalg.cho_factor((matrix + matrix.T) / 2, lower=True)
            offset = scipy.linalg.cho_solve(factor, right)
            mean = np.where(member, offset[np.maximum(group, 0)], 0.0)
            value, spread = nightly_offsets(self.edges, self.q, self.h, self.u, 1 / variance, mean, inverse)
            square = (value - mean) ** 2 + spread
            weight = np.where(member, (freedom + 1) / (freedom + square / scatter[label] ** 2), 1.0)
            total = np.bincount(label[member], (weight * square)[member], len(names))
            # four imaginary nights with a scatter of 0.3 s keep rarely seen stations stable
            new = np.sqrt(np.clip((total + 4 * 0.3**2) / (count + 4), 0.03**2, None))
            change = np.abs(np.log(new / scatter))[count >= 10].max(initial=0)
            scatter = np.maximum(scatter * np.clip((new / scatter) ** 1.7, 0.3, 3), 0.03)
            if change < tolerance:
                break
        covariance = scipy.linalg.cho_solve(factor, np.eye(n_groups))
        # what each night says about its own offset, given all other nights
        with np.errstate(divide="ignore", invalid="ignore"):
            own = 1 / spread - 1 / variance
            own = np.where(own > 1e-6, own, np.nan)
            measured = (value / spread - mean / variance) / own
        return dict(offset=offset, covariance=covariance, error=np.sqrt(np.diag(covariance)),
                    scatter=dict(zip(names, scatter)), night_scatter=scatter[label], measured=measured,
                    measured_variance=1 / own, mean=mean, member=member)


class Solved:
    """A finished solution together with the data it came from, for tests that solve parts of it again."""

    def __init__(self, nights="nights", solution="solution", table="evidence.csv"):
        self.model = JointModel(nights)
        self.periods = pd.read_csv(DATA / solution / table, dtype={"station": str, "unit": str})
        saved = pd.read_parquet(DATA / solution / "nights.parquet")
        self.nights = self.model.nights
        self.group, self.label = saved.period.to_numpy(), saved.scatter_group.to_numpy()
        self.scatter = saved.groupby("scatter_group", sort=False).scatter.first().reindex(pd.unique(self.label)).to_numpy()
        for column in ("unit", "period", "scatter", "measured", "measured_variance"):
            self.nights[column] = saved[column].to_numpy()

    def again(self, use=None, iterations=5, **options):
        return self.model.solve(self.group, self.label, scatter0=self.scatter, use=use, iterations=iterations, **options)

    def asteroids(self, use):
        """Number of asteroids behind each period among the chosen nights."""
        chosen = use & (self.group >= 0)
        count = self.nights[chosen].groupby(self.group[chosen]).des.nunique()
        return count.reindex(range(len(self.periods)), fill_value=0)


@numba.njit(cache=True)
def robust_mean(x, variance, iterations=25):
    """Mean of values with Student t errors, and its standard error."""
    mean = np.median(x) if len(x) > 4 else np.sum(x / variance) / np.sum(1 / variance)
    total = 0.0
    for _ in range(iterations):
        weight = (FREEDOM + 1) / (FREEDOM + (x - mean) ** 2 / variance) / variance
        total = weight.sum()
        previous, mean = mean, np.sum(weight * x) / total
        if abs(mean - previous) < 1e-4:
            break
    return mean, np.sqrt(1 / total)


@numba.njit(cache=True)
def deviance(x, variance, mean):
    """-2 log likelihood of each value under the Student t model, without constants."""
    return (FREEDOM + 1) * np.log1p((x - mean) ** 2 / variance / FREEDOM)
