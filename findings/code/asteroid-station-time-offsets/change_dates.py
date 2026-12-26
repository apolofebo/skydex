"""Find the dates on which a station's time offset changed.

The history of a station is cut into periods of constant offset by dynamic programming. A cut must
lower the deviance by more than PENALTY. With the order of the nights shuffled, this penalty gives
about one false cut per 750 stations (checks.py shuffle).
"""
import numba
import numpy as np
import pandas as pd

from joint_model import deviance, robust_mean

PENALTY = 13.0
MIN_ASTEROIDS = 4                # different asteroids needed in every period
BIN_DAYS, MAX_BINS = 30.0, 160   # cuts are first placed between bins, then moved to the best night
SEARCH_DAYS = 250.0


@numba.njit(cache=True)
def best_cuts(edges, x, variance, asteroid, penalty):
    """For each bin edge, the best previous edge."""
    bins = len(edges) - 1
    best, previous = np.full(bins + 1, np.inf), np.zeros(bins + 1, np.int64)
    best[0] = -penalty
    for end in range(1, bins + 1):
        for start in range(end):
            i, j = edges[start], edges[end]
            if j - i < 4 or not np.isfinite(best[start]):
                continue
            seen = set()
            for k in range(i, j):
                seen.add(asteroid[k])
                if len(seen) >= MIN_ASTEROIDS:
                    break
            if len(seen) < MIN_ASTEROIDS:
                continue
            mean, _ = robust_mean(x[i:j], variance[i:j])
            total = best[start] + deviance(x[i:j], variance[i:j], mean).sum() + penalty
            if total < best[end]:
                best[end], previous[end] = total, start
    return best, previous


def refine(t, x, variance, periods):
    """Move every cut to the best night. Also returns the dates allowed within a deviance of 4."""
    periods, ranges = [list(p) for p in periods], []
    for before, after in zip(periods[:-1], periods[1:]):
        a, b, c = before[0], after[0], after[1]
        mean1, mean2 = robust_mean(x[a:b], variance[a:b])[0], robust_mean(x[b:c], variance[b:c])[0]
        low = max(a + 3, np.searchsorted(t, t[b] - SEARCH_DAYS))
        high = min(c - 3, np.searchsorted(t, t[b] + SEARCH_DAYS))
        cost = np.full(0, np.inf)
        if high > low:
            cut = np.arange(low, high + 1)
            cost1 = np.r_[0, np.cumsum(deviance(x[a:c], variance[a:c], mean1))]
            cost2 = np.r_[0, np.cumsum(deviance(x[a:c], variance[a:c], mean2))]
            cost = cost1[cut - a] + cost2[-1] - cost2[cut - a]
            new_night = np.floor(t[np.minimum(cut, len(t) - 1)] + 0.3) != np.floor(t[cut - 1] + 0.3)
            cost = np.where(new_night | (cut == a) | (cut == c), cost, np.inf)
        if not np.isfinite(cost).any():
            ranges.append((t[b - 1], t[b]))
            continue
        best, allowed = int(cut[np.argmin(cost)]), cut[cost < cost.min() + 4]
        before[1] = after[0] = best
        ranges.append((t[max(allowed.min() - 1, a)], t[min(allowed.max(), c - 1)]))
    return [tuple(p) for p in periods], ranges


def split_history(t, x, variance, asteroid, penalty=PENALTY):
    """Periods of constant offset. Returns the time order, the index ranges and the date ranges of the cuts."""
    order = np.argsort(t)
    t, x, variance = t[order], x[order], variance[order]
    asteroid = pd.factorize(np.asarray(asteroid)[order])[0].astype(np.int64)
    bins = np.floor((t - t[0]) / BIN_DAYS)
    edges = np.r_[np.flatnonzero(np.r_[True, bins[1:] != bins[:-1]]), len(t)]
    if len(edges) - 1 > MAX_BINS:
        every = int(np.ceil((len(edges) - 1) / MAX_BINS))
        edges = np.unique(np.r_[edges[:-1][::every], len(t)])
    best, previous = best_cuts(edges.astype(np.int64), x, variance, asteroid, penalty)
    if not np.isfinite(best[-1]):
        return order, [(0, len(t))], []
    periods, end = [], len(edges) - 1
    while end > 0:
        periods.append((int(edges[previous[end]]), int(edges[end])))
        end = previous[end]
    periods, ranges = refine(t, x, variance, periods[::-1])
    return order, periods, ranges
