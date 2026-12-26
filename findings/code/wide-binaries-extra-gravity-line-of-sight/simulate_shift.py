"""What does the published kind of fit return under Newton's law when the starlight shift is left in 21 of the 36 pairs?

  python3 simulate_shift.py [number of sets]    2000 sets take about half a minute on 2 cores; the entry quotes 10,000

Newtonian (or slightly boosted) copies of the 36 pairs with their real errors. The same simulated velocities are fitted twice: clean, and with the
shift of starlight.py left in the line of sight of the 21 pairs. No hidden companions, no depth information. The integral is exact (exact.py).
The last line of each block asks how often line of sight and sky then differ by 0.17 in Gamma or more, as they do in the real pairs.
"""
import os
import sys
import numpy as np
import pandas as pd
import exact
from engine import orbits
from starlight import CORRECTED

C = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pairs36.csv'))
C = C[C.clean36 == 1].reset_index(drop=True)
LEFT_IN = ~C.rv_source.isin(CORRECTED).values
SHIFT = np.where(LEFT_IN, C.starlight_kms.fillna(0), 0) / C.vc_kms.values              # circular speeds; the measured velocities carry minus this
ESKY = C[['dr4sky_ex', 'dr4sky_ey']].mean(axis=1).values
EFIT = C.dr4sky_ez.values                                                              # errors given to the fit, as published
NOISE = np.where(LEFT_IN, np.hypot(C.raw_dv_err_kms, .04) / C.vc_kms, EFIT)            # noise put into the 21: raw error and 0.04 km/s of jitter
GAM = np.round(np.arange(-.6, .7001, .04), 3)
TABLE = exact.orbit_table()


def fit(o, n, mode):
    """median Gamma of each of the n sets"""
    L = exact.likelihood(TABLE, np.hypot(o[:, 0], o[:, 1]), o[:, 2], np.tile(np.hypot(ESKY, .02), n), np.tile(EFIT, n), GAM, mode)
    q = np.log(np.maximum(L, 1e-300)).reshape(n, 36, -1).sum(1)
    return np.array([exact.middle(GAM, a)[0] for a in q])


def sets(n, gamma, rng):
    """n sets: medians for all directions, sky and line of sight, clean and with the shift left in"""
    u = np.stack(orbits(36 * n, rng)[:3], 1) * rng.choice([-1, 1], (36 * n, 1)) * 10**gamma
    clean = u + rng.standard_normal(u.shape) * np.tile(np.c_[ESKY, ESKY, NOISE], (n, 1))
    left = clean - np.c_[np.zeros((36 * n, 2)), np.tile(SHIFT, n)]
    sky = fit(clean, n, 1)                                                             # the shift does not touch the sky
    return np.array([[fit(o, n, 3), sky, fit(o, n, 2)] for o in (clean, left)])


if __name__ == '__main__':
    N, batch = int(sys.argv[1]) if len(sys.argv) > 1 else 2000, 1000
    rng = np.random.default_rng(12)
    for gamma in (0., .036):
        r = np.concatenate([sets(min(batch, N - i), gamma, rng) for i in range(0, N, batch)], 2)
        print(f'true Gamma {gamma}, {N} sets')
        for j, lab in ((0, 'all directions'), (2, 'line of sight only')):
            a, b = r[0, j], r[1, j]
            d = (b - a).mean()
            print(f'   {lab:18s} clean {a.mean():+.3f}, shift left in 21 pairs {b.mean():+.3f}: up by {d:.3f} +- {(b - a).std() / N**.5:.3f} in Gamma, gravity by {100 * (10**(2 * d) - 1):.0f} %; '
                  f'scatter of one set {b.std():.3f}')
        gap = r[:, 2] - r[:, 1]
        print(f'   line of sight minus sky of 0.17 or more: in {100 * np.mean(gap[0] >= .17):.1f} % of the clean sets, in {100 * np.mean(gap[1] >= .17):.1f} % with the shift left in '
              f'(mean {gap[0].mean():+.3f} and {gap[1].mean():+.3f}, scatter {gap[0].std():.3f} and {gap[1].std():.3f})', flush=True)
