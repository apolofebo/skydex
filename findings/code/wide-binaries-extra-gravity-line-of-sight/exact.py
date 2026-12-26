"""The likelihood of engine.py without random orbits: a check on it, and fast enough for simulations.

With eccentricities f(e) = 2e and random orientations the density of orbits depends on the binding energy E alone. It goes as E^1.5 when pairs are
spread evenly over factors of orbit size (the choice of Chae et al.), and as E^2.1 when they thin out as size^-0.6. At a given place the velocity then
points in a random direction, and its size follows a beta distribution. Everything below is a sum over one table: the share of orbits per bin of
sky speed and line-of-sight speed at fixed projected separation. All speeds are in units of the circular speed at that separation.
"""
from functools import lru_cache
import numpy as np
import numba as nb
from scipy.interpolate import PchipInterpolator
from scipy.stats import beta

DP, DZ = .01, .04                                                        # bins of sky speed and of line-of-sight speed
PC, ZC = (np.arange(160) + .5) * DP, (np.arange(40) + .5) * DZ


@lru_cache(maxsize=None)
def orbit_table(slope=0., depth=None, scatter=.021):
    """slope: pairs per factor of orbit size go as size^slope. depth: (value, error) of the separation in depth, in projected separations.
    scatter: of the total mass, dex"""
    p = 1.5 - slope
    b = beta.ppf((np.arange(4000) + .5) / 4000, p + 1, 1.5)              # binding energy over potential
    c = (np.arange(400) + .5) / 400                                      # cosine of the angle between separation and line of sight
    w = (1 - c * c)**((p - 1.5) / 2)
    if depth is not None:
        z = c / np.sqrt(1 - c * c)
        w = w * (np.exp(-.5 * ((depth[0] - z) / depth[1])**2) + np.exp(-.5 * ((depth[0] + z) / depth[1])**2))
    u = np.sqrt(2 * (1 - b)[:, None] * np.sqrt(1 - c * c)[None, :])
    edges = np.linspace(0, 1.7, 3401)
    h, mid = np.histogram(u.ravel(), edges, weights=np.broadcast_to(w, u.shape).ravel())[0], (edges[1:] + edges[:-1]) / 2
    x = np.linspace(-3, 3, 31)
    h = sum(g * np.histogram(mid * 10**(.5 * scatter * a), edges, weights=h)[0] for a, g in zip(x, np.exp(-.5 * x * x)))
    T = 0.
    for m in c:                                                          # random direction: the cosine to the line of sight is uniform
        T = T + np.histogram2d(mid * np.sqrt(1 - m * m), mid * m, [np.arange(161) * DP, np.arange(41) * DZ], weights=h)[0]
    return T / T.sum()


@nb.njit(parallel=True, fastmath=True, cache=True)
def _sky(v, s, k, X):
    """sum over sky speeds R of X times the density of the measured speed v (error s per axis, random direction)"""
    out = np.empty(len(v))
    for i in nb.prange(len(v)):
        t = 0.
        for j in range(max(0, int((v[i] - 6.5 * s[i]) / k[1] * 1.5) - 2), len(k)):
            d = (v[i] - k[j]) / s[i]
            if d < -6.5:
                break
            if d > 6.5:
                continue
            y = v[i] * k[j] / s[i]**2                                    # exp(-y) I0(y), Abramowitz & Stegun 9.8
            if y < 3.75:
                q = (y / 3.75)**2
                i0 = np.exp(-y) * (1 + q * (3.5156229 + q * (3.0899424 + q * (1.2067492 + q * (.2659732 + q * (.0360768 + q * .0045813))))))
            else:
                q = 3.75 / y
                i0 = (.39894228 + q * (.01328592 + q * (.00225319 + q * (-.00157565 + q * (.00916281 + q * (-.02057706 + q * (.02635537 + q * (-.01647633 + q * .00392377)))))))) / np.sqrt(y)
            t += X[i, j] * np.exp(-.5 * d * d) * i0
        out[i] = t / s[i]**2 / 6.283185307
    return out


@nb.njit(parallel=True, fastmath=True, cache=True)
def _los(v, s, k):
    B = np.empty((len(v), len(k)))
    for i in nb.prange(len(v)):
        for j in range(len(k)):
            B[i, j] = .5 * (np.exp(-.5 * ((v[i] - k[j]) / s[i])**2) + np.exp(-.5 * ((v[i] + k[j]) / s[i])**2)) / s[i] * .3989422804
    return B


def likelihood(T, sky, los, esky, elos, gam, mode=3):
    """pairs x Gamma. mode 3 all directions, 1 sky only, 2 line of sight only"""
    out, ps, pz = np.empty((len(sky), len(gam))), np.tile(T.sum(1), (len(sky), 1)), T.sum(0)
    for g, k in enumerate(10.**np.asarray(gam)):
        if mode == 1:
            out[:, g] = _sky(sky, esky, k * PC, ps)
        else:
            B = _los(los, elos, k * ZC)
            out[:, g] = B @ pz if mode == 2 else _sky(sky, esky, k * PC, B @ T.T)
    return out


def middle(x, q):
    """median and 68 % range of a variable with log-probability q on the grid x"""
    X = np.linspace(x[0], x[-1], 4001)
    p = PchipInterpolator(x, q)(X)
    c = np.cumsum(np.exp(p - p.max()))
    return X[np.searchsorted(c, np.array([.5, .1587, .8413]) * c[-1])]


def table36(o, e, gam, mode=3, slope=0.):
    """the 36 pairs, rows of x, y, z, depth as in pairs36.csv, with the error floors of analyze.py"""
    sky, esky = np.hypot(o[:, 0], o[:, 1]), np.hypot((e[:, 0] + e[:, 1]) / 2, .03 if mode == 3 else 0.)
    if mode != 3:
        return likelihood(orbit_table(slope), sky, o[:, 2], np.maximum(esky, .02), e[:, 2], gam, mode)
    return np.concatenate([likelihood(orbit_table(slope, (o[i, 3], e[i, 3]) if e[i, 3] < 999 else None), sky[[i]], o[[i], 2], esky[[i]], e[[i], 2], gam) for i in range(len(o))])
