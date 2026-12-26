"""Gravity from wide star pairs, one direction at a time. Reproduces the numbers of the entry.

  python3 analyze.py             the 36 published pairs, the starlight shift, the fresh sample, the simple check (about 6 minutes on 2 cores)
  python3 analyze.py --exact     also the results of the 36 pairs from an integral without random orbits (exact.py)
  python3 analyze.py --variants  also the planned variants of the fresh sample
  python3 simulate.py            simulated pairs (scatter, false alarms)
  python3 simulate_shift.py      simulated pairs with the starlight shift left in
  python3 simulate_fresh.py      simulated skies of the fresh sample (errors, chance of missing a boost)

Gamma = log10 sqrt(G/G_Newton): 0 is Newton, 0.102 the published claim (gravity 1.6 times Newton).
MOND comparison: the QUMOND curve of Chae et al. 2026, Fig. 1 (mixture.TQ). A = 0 is Newton, A = 1 is that curve.
Velocities are in units of the circular speed. x: along the separation, y: across it, z: line of sight.
"""
import os
import sys
import numpy as np
import pandas as pd
import exact
from engine import orbits, summary, draw, fineL, skyL, losL
from mixture import Ltab, const, amp, TQ
from starlight import CORRECTED, predicted

HERE = os.path.dirname(os.path.abspath(__file__))
GAM = np.round(np.arange(-.4, .5601, .02), 3)
read = lambda f: pd.read_csv(os.path.join(HERE, f))
C = read('pairs36.csv')
C36 = C[C.clean36 == 1].reset_index(drop=True)
LEFT_IN = ~C36.rv_source.isin(CORRECTED).values             # 21 pairs whose published velocities still hold the starlight shift


def columns(t, tag):
    return (np.nan_to_num(t[[f'{tag}_{c}' for c in ('x', 'y', 'z', 'depth')]].values),
            t[[f'{tag}_e{c}' for c in ('x', 'y', 'z', 'depth')]].fillna(1e3).values)


def text(mid, lo, hi):
    return '%6.3f -%.3f +%.3f = %.2f (%.2f to %.2f) x Newton' % (mid, mid - lo, hi - mid, *(10**(2 * v) for v in (mid, lo, hi)))


def gamma(L, keep):
    s = summary(L, gam=GAM, sel=np.where(keep)[0])
    return text(s['med'], s['lo'], s['hi'])


def published_pairs(check=False):
    n = C36.pair.values
    groups = {'all 36': n > 0, 'without 59': n != 59, 'planned 31 (no DR4 companion sign)': C36.dr4_flag.isna().values, 'without 3 and 59': (n != 59) & (n != 3)}
    names = {'pub': 'as published', 'dr4sky': 'Gaia DR4 sky motions', 'dr4all': 'Gaia DR4 for all velocities', 'shift': 'only the APOGEE pairs changed (last row of the entry before 2026-12-25, superseded)',
             'star': 'starlight shift removed from all pairs'}
    for slope, tags in ((0., names), (-.6, ('dr4sky', 'star'))):
        many = draw(4_000_000, 100, slope)
        print('\nPairs per factor of orbit size:', 'even, as in the study' if slope == 0 else 'thinning out as size^-0.6, as observed')
        for tag in tags:
            o, e = columns(C36, tag)
            print(names[tag])
            for f, mode, lab in ((fineL, 3, 'all directions'), (skyL, 1, 'sky only'), (losL, 2, 'line of sight only')):
                L = f(many, o, e, GAM)
                X = np.log(np.maximum(exact.table36(o, e, GAM, mode, slope), 1e-300)) if check else None
                for g, k in groups.items():
                    print(f'   {lab:19s}{g:36s}', gamma(L, k) + (f'   | without random orbits {text(*exact.middle(GAM, X[k].sum(0)))}' if check else ''), flush=True)
    print('\nQUMOND average for the 36, at the accelerations of the published table: 0.036 = 1.18 x Newton')


def ingredients():
    """The superseded row changed two things in the 7 APOGEE pairs: the size of the shift and the velocity errors. Which one does what?"""
    many, k = draw(4_000_000, 100), C36.pair.values != 59
    print('\nonly the 7 APOGEE pairs changed, without 59, all directions')
    for lab, z, ez in (('nothing changed', 'dr4sky', 'dr4sky'), ('shift at 0.21 of its size, published errors', 'shift', 'dr4sky'), ('published shift, enlarged errors', 'dr4sky', 'shift'), ('both', 'shift', 'shift')):
        o, e = columns(C36, 'dr4sky')
        o[:, 2], e[:, 2] = C36[z + '_z'], C36[ez + '_ez']
        print(f'   {lab:45s}', gamma(fineL(many, o, e, GAM), k), flush=True)
    print('only the 21 pairs changed that the study left uncorrected, without 59, all directions')
    for slope, lab in ((0., 'even orbit sizes'), (-.6, 'orbits thinning out as size^-0.6')):
        o, e = columns(C36, 'dr4sky')
        o[LEFT_IN, 2] = C36.star_z[LEFT_IN]
        print(f'   {lab:45s}', gamma(fineL(draw(4_000_000, 100, slope), o, e, GAM), k), flush=True)


def starlight_in_36():
    """Orbits seen at random must split evenly between a fainter star that recedes faster and one that recedes more slowly."""
    vc, x = C36.vc_kms.values, C36.starlight_kms.values
    assert np.allclose(predicted(C36)[LEFT_IN], x[LEFT_IN], atol=1e-4)
    y = -C36.dr4sky_z.values * vc                           # star B minus star A, positive = B recedes faster
    print(f'\nstarlight shift in the 36 pairs: the fainter star recedes faster in {(y > 0).sum()} of 36, in {(y > 0)[LEFT_IN].sum()} of the {LEFT_IN.sum()} pairs the study left uncorrected, '
          f'in {(y - x > 0)[LEFT_IN].sum()} of them once the shift is removed; mean excess {y[LEFT_IN].mean():.3f} +- {y[LEFT_IN].std() / LEFT_IN.sum()**.5:.3f} km/s, predicted {x[LEFT_IN].mean():.3f}')
    extra = np.maximum((C36.pub_ez * vc)**2 - C36.raw_dv_err_kms**2, 0)     # what the study added to the errors for the shift
    print(f'   error the study added for it: {extra[LEFT_IN].mean()**.5:.2f} km/s (rms); shift by its own formula: {(x[LEFT_IN]**2).mean()**.5:.2f} km/s (rms)')
    rng = np.random.default_rng(1)
    for lab, v, err2 in (('published velocities', y, C36.raw_dv_err_kms**2 + .04**2), ("Gaia DR4's own velocities", -C36.dr4all_z.values * vc, (C36.dr4all_ez * vc)**2 - extra)):
        w = 1 / (err2 + (.443 * vc)**2)                     # 0.443: rms Newtonian speed along one direction, in circular speeds
        a, b = (w * x * v).values[LEFT_IN], (w * x * x).values[LEFT_IN]
        size = a.sum() / b.sum()
        chance = np.mean((rng.choice([-1, 1], (400_000, len(a))) @ a) / b.sum() >= size)
        one = (a.sum() - a) / (b.sum() - b)
        print(f'   size of the shift in the 21 pairs, {lab}: {size:.2f} +- {b.sum()**-.5:.2f} of the predicted one; random signs do this in {100 * chance:.2f} %; leaving out any one pair {one.min():.2f} to {one.max():.2f}')


def others_left_in():
    """The study's table holds 22 more uncorrected pairs that failed its own quality cuts. Do they show the shift?"""
    d = C[(C.clean36 == 0) & ~C.rv_source.isin(CORRECTED)]
    print(f'   the other {len(d)} uncorrected pairs of the table, outside the 36: the fainter star recedes faster in {(d.raw_dv_kms < 0).sum()}; {d.dr4_flag.notna().sum()} of them have companion signs in Gaia DR4')


def gap():
    """Line of sight minus sky for the 36 pairs, against the scatter of simulated Newtonian sets (simulate_shift.py)."""
    o, e = columns(C36, 'dr4sky')
    (sky, a, b), (los, c, d) = (exact.middle(GAM, np.log(np.maximum(exact.table36(o, e, GAM, m), 1e-300)).sum(0)) for m in (1, 2))
    fit = np.hypot(b - sky, los - c)
    print(f'\nline of sight minus sky, Gaia DR4 sky motions: {los - sky:.3f} in Gamma, {(los - sky) / .069:.1f} sigma with the scatter of simulated sets (0.069), {(los - sky) / fit:.1f} with the errors of the fit ({fit:.3f})')


def size_of_the_shift():
    """Does the result hang on the exact size of the shift? And does starlight.py agree with the study where the study made the correction itself?"""
    x, keep = (C36.starlight_kms / C36.vc_kms).fillna(0).values, C36.pair.values != 59
    print('\nstarlight shift removed, without 59, all directions, if the 21 pairs get another share of the predicted shift (no random orbits)')
    for share in (0., .5, .8, 1., 1.2):
        o, e = columns(C36, 'star')
        o[LEFT_IN, 2] += (share - 1) * x[LEFT_IN]
        print(f'   {share:.1f} of it', text(*exact.middle(GAM, np.log(np.maximum(exact.table36(o, e, GAM), 1e-300))[keep].sum(0))))
    k = ~LEFT_IN & C36.starlight_kms.notna().values
    own, ours = (C36.pub_z * C36.vc_kms - C36.raw_dv_kms)[k], C36.starlight_kms[k]
    print(f'   {k.sum()} pairs corrected by the study: mean correction {own.mean():.3f} km/s there, {ours.mean():.3f} by starlight.py, rms difference {((own - ours)**2).mean()**.5:.3f}')


def pair3():
    p = C36[C36.pair == 3].iloc[0]
    vc, sky = p.vc_kms, np.hypot(p.dr4sky_x, p.dr4sky_y) * p.vc_kms
    study = (p.dr4sky_z - p.shift_z) * vc / (1 - .21)       # the study's own starlight correction
    raw = p.dr4sky_z * vc - study
    print(f'\nTYC 259-236-1 and TYC 259-906-1: correction {study:.2f} of {p.dr4sky_z * vc:.2f} km/s along the line of sight; speed over the Newtonian limit of {2**.5 * vc:.2f} km/s')
    for lab, z, e in (('no correction', raw, np.nan), ('as published', p.dr4sky_z * vc, p.dr4sky_ez * vc), ('0.21 of it, realistic errors', p.shift_z * vc, p.shift_ez * vc)):
        v = np.hypot(sky, z)
        print(f'   {lab:29s} {v / vc / 2**.5:.2f}' + (f'  ({(v - 2**.5 * vc) / (e * z / v):.1f} sigma above it, line-of-sight error {e:.3f} km/s)' if e == e else ''))


def starlight_shift():
    """Is the published correction (gravitational redshift plus optical convective blueshift) present in APOGEE velocities? 1 yes, 0 no."""
    Y = read('shift_pairs.csv')
    y, x, s = Y.dv_kms.values, (Y.redshift + Y.convection).values, np.hypot(Y.err_kms, .45 * Y.vc_kms).values

    def fit(i):
        b = 0.
        for _ in range(60):
            r = (y[i] - b * x[i]) / s[i]
            w = 1 / s[i]**2 / (1 + (r / 2)**2)
            b = (w * x[i] * y[i]).sum() / (w * x[i]**2).sum()
        return b
    rng = np.random.default_rng(1)
    boot = np.std([fit(rng.integers(len(y), size=len(y))) for _ in range(500)])
    print(f'\nstarlight shift in {len(y)} other pairs with APOGEE (infrared) velocities: {fit(np.arange(len(y))):.2f} +- {boot:.2f} of the published size')


def fresh_sample(variants=False):
    F = read('fresh_pairs.csv')
    o, s, vc, low = F[['vx', 'vy', 'vz']].values, F[['ex', 'ey', 'ez']].values, F.vc_kms.values, (F.group == 'low').values

    def table(alpha=1., slope=0.):
        orb = orbits(600_000, np.random.default_rng(8), alpha, slope)
        return {k: Ltab(o, s, vc, orb, m) for k, m in (('all directions', 3), ('sky only', 1), ('line of sight only', 2))}

    def report(name, T, keep):
        print(name, int((low & keep).sum()), 'low,', int((~low & keep).sum()), 'control |', ' | '.join('%s: low %.3f +- %.3f, control %.3f +- %.3f' % (k, *const(t[low & keep])[:2], *const(t[~low & keep])[:2]) for k, t in T.items()))
    print()
    T = table()
    every = np.ones(len(F), bool)
    report('fresh pairs', T, every)
    print('   MOND strength A = %.2f +- %.2f (error of the fit; scatter of simulated skies: simulate_fresh.py)' % amp(T['all directions'], F.log_gN.values))
    v, rng = np.hypot(F.vx, F.vy).values / vc, np.random.default_rng(5)
    rms = lambda q: np.sqrt((q[q < 1.6]**2).mean() / 2)
    pick = lambda q: q[rng.integers(len(q), size=len(q))]
    print(f'   plain sky speeds, no orbit fit: rms per axis below 1.6 circular speeds {rms(v[low]):.3f} low, {rms(v[~low]):.3f} control, ratio {rms(v[low]) / rms(v[~low]):.2f} +- '
          f'{np.std([rms(pick(v[low])) / rms(pick(v[~low])) for _ in range(2000)]):.2f}; above the Newtonian limit {100 * np.mean(v[low] > 2**.5):.1f} % and {100 * np.mean(v[~low] > 2**.5):.1f} %')
    if variants:
        for name, k in {'s < 20 kau': F.sep_au < 20000, 'd < 150 pc': F.distance_pc < 150, 'RUWE < 1.1': (F.ruwe_A < 1.1) & (F.ruwe_B < 1.1), 'near-equal pairs': (F.MG_B - F.MG_A).abs() < .7,
                        'APOGEE': F.velocity_source.str.startswith('AP'), 'Gaia velocities': F.velocity_source == 'G'}.items():
            report(name, T, k.values)
        for name, a in (('flat eccentricity', (0., 0.)), ('eccentricity slope 1.3', (1.3, 0.)), ('separation slope -0.6', (1., -.6))):
            report(name, table(*a), every)


def simple_check():
    """No orbit likelihood: mean square speed along the line of sight over that across the sky, against Newtonian draws."""
    u = np.stack(orbits(1_000_000, np.random.default_rng(1))[:3], 1)
    rng = np.random.default_rng(2)

    def ratio(m, e):
        return (m[:, 2]**2 - e[:, 2]**2).mean() / ((m[:, :2]**2 - e[:, :2]**2).sum(1).mean() / 2)

    def show(name, o, e):
        r = ratio(o, e)
        sim = np.array([ratio(u[rng.integers(len(u), size=len(o))] + rng.standard_normal(e.shape) * e, e) for _ in range(4000)])
        print(f'   {name:42s} n={len(o):3d} line of sight / sky {r:.2f}, Newton {np.median(sim):.2f}, chance of this or more {np.mean(sim >= r):.4f}')
    print('\nsimple check, mean square speeds')
    n = C36.pair.values
    for tag, name, k in (('pub', 'published', n > 0), ('dr4sky', 'DR4 sky motions', n > 0), ('dr4sky', 'DR4 sky motions, without 59', n != 59), ('star', 'starlight shift removed', n > 0),
                         ('star', 'starlight shift removed, without 59', n != 59)):
        o, e = columns(C36[k], tag)
        show(name, o[:, :3], e[:, :3])
    F = read('fresh_pairs.csv')
    o, e = F[['vx', 'vy', 'vz']].values / F.vc_kms.values[:, None], F[['ex', 'ey', 'ez']].values / F.vc_kms.values[:, None]
    fine = (np.hypot(o[:, 0], o[:, 1]) < 1.6) & (np.abs(o[:, 2]) < 1.6 + 3 * e[:, 2])
    for g in ('low', 'control'):
        k = fine & (F.group == g).values
        show('fresh pairs, ' + g, o[k], e[k])


if __name__ == '__main__':
    published_pairs('--exact' in sys.argv)
    ingredients()
    starlight_in_36()
    others_left_in()
    gap()
    size_of_the_shift()
    pair3()
    starlight_shift()
    fresh_sample('--variants' in sys.argv)
    simple_check()
