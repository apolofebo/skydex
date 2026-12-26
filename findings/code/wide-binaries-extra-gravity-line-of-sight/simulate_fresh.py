"""How far do the numbers of the fresh sample scatter from one sky to the next, and does the fit give back what was put in?

  python3 simulate_fresh.py [number of skies]    40 skies take about half a minute on 2 cores; the entry quotes 400

Real separations, masses, distances and errors of the 134 low-acceleration and 381 control pairs; simulated orbits under Newton, under the MOND
curve of Chae et al. or with a 60 % boost of the low-acceleration pairs; a hidden companion in 25 % of the pairs, dropped where Gaia DR4 would have noticed it.
Same mixture as mixture.py (clean orbits, orbits broadened by 0.15, 0.5 or 1.5 km/s, flat background), but the integral over orbits is exact, so
the scatter holds no noise from random orbits. The first lines give the real pairs with this exact integral.
"""
import os
import sys
import numpy as np
import numba as nb
import pandas as pd
import exact
from exact import DP, DZ, orbit_table
from mixture import TQ, W

HERE = os.path.dirname(os.path.abspath(__file__))
F = pd.read_csv(os.path.join(HERE, 'fresh_pairs.csv'))
LOW = (F.group == 'low').values
VC, LG = F.vc_kms.values, F.log_gN.values
GAM = np.round(np.arange(-.40, .5601, .02), 3)


def likelihood(T, sky, los, mode=3):
    """pairs x widths x Gamma; speeds in km/s, densities in circular speeds"""
    ex, ez = F.ex.values, F.ez.values
    return np.stack([exact.likelihood(T, sky / VC, los / VC, np.hypot(np.hypot(ex, w) / VC, .03), np.hypot(ez, w) / VC, GAM, mode) for w in W], 1)


def em(L, mode, steps=40):
    """best shares of the five parts at one Gamma, with the weak prior of mixture.em"""
    flat = (1 / (np.pi * 49) if mode & 1 else 1.) * (1 / 14 if mode & 2 else 1.)
    L = np.c_[L, np.full(len(L), flat)]
    f, prior = np.array([.75, .1, .07, .05, .03]), np.array([4, .5, .3, .2, .1])
    for _ in range(steps):
        r = L * f
        f = (r / (r.sum(1)[:, None] + 1e-300)).sum(0) + prior
        f /= f.sum()
    return np.log((L * f).sum(1) + 1e-300).sum() + (prior * np.log(f)).sum()


def middle(x, q):
    mid, lo, hi = exact.middle(x, q)
    return mid, (hi - lo) / 2


def constant(L, mode=3):
    return middle(GAM, np.array([em(L[:, :, j], mode) for j in range(len(GAM))]))


AG, G0 = np.arange(-3, 5.01, .5), np.arange(-.10, .1001, .02)


def strength(L, t=TQ(LG)):
    """A in Gamma = Gamma0 + A x MOND curve"""
    q, n = np.empty((len(AG), len(G0))), np.arange(len(L))
    for i, a in enumerate(AG):
        for j, g in enumerate(G0):
            x = (np.clip(g + a * t, GAM[0] + 1e-6, GAM[-1] - 1e-6) - GAM[0]) / .02
            k = x.astype(int)
            w = (x - k)[:, None]
            q[i, j] = em((1 - w) * L[n, :, k] + w * L[n, :, k + 1], 3, 25)
    return middle(AG, np.log(np.exp(q - q.max()).sum(1)))


@nb.njit(cache=True)
def _companion(m, d, gaia):
    """velocity (sky x, sky y, line of sight; km/s) that an unseen companion adds to a star of mass m at d parsec over the 5.5 years of Gaia DR4.
    Periods and mass ratios of Sun-like stars; drawn again where DR4 would resolve it or see the wobble or the changing velocity."""
    for _ in range(2000):
        q, lp = np.random.uniform(.05, 1.), np.random.normal(5.03, 2.28) - 2.5626
        if lp < -3 or lp > 4:
            continue
        P = 10**lp
        a = (m * (1 + q) * P * P)**(1 / 3)
        e = np.random.uniform(0, .8) if P > .03 else 0.
        if (a / d > .7 and q > .3) or (a / d > .15 and q > .6):
            continue
        ph, w, O, ci = np.random.uniform(0, 6.283185), np.random.uniform(0, 6.283185), np.random.uniform(0, 6.283185), np.random.uniform(-1, 1)
        si, n = np.sqrt(1 - ci * ci), 34
        X, Y, V, T = np.empty(n), np.empty(n), np.empty(n), np.linspace(-2.75, 2.75, n)
        for i in range(n):
            M = (ph + 6.283185307 * T[i] / P) % 6.283185307
            E = M + e * np.sin(M)
            for _k in range(12):
                E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
            x, y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
            x1, y1 = (x * np.cos(w) - y * np.sin(w)) * a, (x * np.sin(w) + y * np.cos(w)) * a * ci
            X[i], Y[i] = x1 * np.cos(O) - y1 * np.sin(O), x1 * np.sin(O) + y1 * np.cos(O)
            V[i] = 6.283185307 * a / P / np.sqrt(1 - e * e) * 4.740470463 * si * (np.cos(np.arctan2(y, x) + w) + e * np.cos(w)) * q / (1 + q)
        g = q / (1 + q) - q**4 / (1 + q**4)                              # the star's light moves with the pair's centre of light
        S = (T * T).sum()
        bx, by = (T * X).sum() / S * g, (T * Y).sum() / S * g
        r = ((X * g - X.mean() * g - bx * T)**2 + (Y * g - Y.mean() * g - by * T)**2).mean()
        if np.sqrt(r / 2) / d * 1000 > .08 or V.max() - V.min() > 1.5:
            continue
        return np.array([bx * 4.740470463, by * 4.740470463, V.mean() if gaia else V[np.random.randint(n)]])
    return np.zeros(3)


@nb.njit(cache=True)
def companions(m, d, gaia, share, seed):
    np.random.seed(seed)
    K = np.zeros((len(m), 3))
    for i in range(len(m)):
        if np.random.random() < share:
            K[i] = _companion(m[i], d[i], gaia[i])
    return K


def sky(T, gamma, rng, share=.25):
    """one simulated sky: speed across the sky and velocity along the line of sight, km/s"""
    n = len(F)
    a, b = np.unravel_index(rng.choice(T.size, n, p=T.ravel()), T.shape)
    v, z, ph = (a + rng.random(n)) * DP * VC * 10**gamma, (b + rng.random(n)) * DZ * VC * 10**gamma * rng.choice([-1, 1], n), rng.random(n) * 2 * np.pi
    o = np.c_[v * np.cos(ph), v * np.sin(ph), z] + rng.standard_normal((n, 3)) * F[['ex', 'ex', 'ez']].values
    o += companions(F.mass_msun.values / 2, F.distance_pc.values, (F.velocity_source == 'G').values, share, int(rng.integers(2**31)))
    return np.hypot(o[:, 0], o[:, 1]), o[:, 2]


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    T = orbit_table()
    real = {m: likelihood(T, np.hypot(F.vx, F.vy).values, F.vz.values, m) for m in (3, 1, 2)}
    for m, lab in ((3, 'all directions'), (1, 'sky only'), (2, 'line of sight only')):
        print('real pairs, exact integral, %-18s low %+.3f +- %.3f, control %+.3f +- %.3f' % (lab, *constant(real[m][LOW], m), *constant(real[m][~LOW], m)))
    print('real pairs, MOND strength A = %.2f +- %.2f (error of the fit)' % strength(real[3]), flush=True)
    low0, control0 = constant(real[3][LOW])[0], constant(real[3][~LOW])[0]
    rng = np.random.default_rng(1)
    for name, g in (('Newton', 0 * LG), ('MOND', TQ(LG)), ('60 % boost below 1e-9 m/s2, Newton above', np.where(LOW, .102, 0.))):
        r = []
        for _ in range(N):
            v, z = sky(T, g, rng)
            L = likelihood(T, v, z)
            r.append((constant(L[LOW])[0], constant(L[~LOW])[0], strength(L)[0] if name[0] != '6' else np.nan))
        low, control, A = np.array(r).T
        print(f'{N} skies, {name}: low {low.mean():+.3f} scatter {low.std():.3f}, control {control.mean():+.3f} scatter {control.std():.3f}, low minus control {(low - control).mean():+.3f} scatter {(low - control).std():.3f}'
              + (f', A {A.mean():.2f} scatter {A.std():.2f}' if name[0] != '6' else
                 f'. The real pairs lie {(low.mean() - low0) / low.std():.1f} sigma below in the low group ({np.sum(low <= low0)} skies as low) and '
                 f'{((low - control).mean() - low0 + control0) / (low - control).std():.1f} sigma below in low minus control ({np.sum(low - control <= low0 - control0)} skies as low)'), flush=True)
