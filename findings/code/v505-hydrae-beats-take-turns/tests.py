"""Could it be something else?  Makes tests.csv.   python3 tests.py [outdir]   (numpy, about two minutes)"""
import os, sys
import numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as q
from measure import MEAN, fit, gain, part, year, wave, shuffled, rows
OUT = sys.argv[1] if len(sys.argv) > 1 else q.H; rng = np.random.default_rng(7); T = []
def note(test, data, value, chance): T.append((test, data, value, chance)); print(*T[-1], sep=' | ', flush=True)
Z = q.load('ztf'); TESS = {s: q.load_tess(s) for s in (8, 34, 61, 88)}; SEAS = [(a, a + 1) for a in (2018.5, 2019.5, 2020.5, 2021.5, 2022.5, 2023.5, 2024.5)]
ztf = [q.clip(part(Z, a, b)) for a, b in SEAS]; dev = lambda d: d['m'] - fit(d, q.periods(d))[2]

# 1. blind: strongest single wave between 2.3 and 3.3 beats per day, nothing assumed
def blind(d): f = np.arange(2.3, 3.3, .1 / np.ptp(d['t'])); g = gain(d, f)[0]; return 1 / f[g.argmax()]
for n, a, b in (('catalina', 2005, 2008.6), ('catalina', 2008.6, 2014), ('panstarrs', 2010, 2014.5), ('gaia_dr4', 2014, 2017.2)): note('blind period', f'{n} {a}-{b}', f'{blind(part(q.load(n), a, b)):.5f}', '')
for (a, b), d in zip(SEAS, ztf): note('blind period', f'ztf {a}-{b}', f'{blind(d):.5f}', '')
for s, d in TESS.items():                                                                          # two strongest waves of TESS, periods free
    f = np.arange(2.5, 3.1, .002); best = max(((g := gain(d, f[f > u + .035], [u]))[0].max() + gain(d, [u])[0][0], u, f[f > u + .035][g[0].argmax()]) for u in f[f < 3.0]); note('two strongest waves, blind', f'tess {s}', f'{1 / best[2]:.4f} and {1 / best[1]:.4f}', '')

# 2. artificial stars whose beats never change: how often does the observed change of ratio appear?
def steady(sets, pair, first, last, scale, n=300):
    hit = 0; A = [fit(d, MEAN)[0] for d in sets]; mean = np.mean([a / a[1] for a in A] if scale else A, 0); see = [np.log(A[i][pair[0]] / A[i][pair[1]]) for i in (first, last)]
    for _ in range(n):
        R = []
        for i in (first, last):
            d = sets[i]; h = mean * (A[i][1] if scale else 1) / 2; p = rng.uniform(0, 2 * np.pi, 3); r = fit(d, MEAN)[2]; m = sum(x * np.cos(2 * np.pi * f * (d['t'] - d['t'].mean()) + u) for x, f, u in zip(h, MEAN, p)); b = fit(d, MEAN, m + shuffled(d, r))[0]; R.append(np.log(b[pair[0]] / b[pair[1]]))
        hit += abs(R[1] - R[0]) >= abs(see[1] - see[0])
    return f'{np.exp(see[0]):.2f} to {np.exp(see[1]):.2f}', f'{hit} of {n}'
tess = list(TESS.values())
for name, sets, sc in (('ztf', ztf, False), ('tess', tess, True)):
    note('steady star, 0.362 over 0.368', name + (' 2018/19 to 2022/23' if name == 'ztf' else ' 2019 to 2023'), *steady(sets, (0, 1), 0, 4 if name == 'ztf' else 2, sc)); note('steady star, 0.346 over 0.368', name + (' 2022/23 to 2024/25' if name == 'ztf' else ' 2023 to 2025'), *steady(sets, (2, 1), 4 if name == 'ztf' else 2, 6 if name == 'ztf' else 3, sc))
note('steady star, 0.362 over 0.368', 'tess 2019 to 2021', *steady(tess, (0, 1), 0, 1, True))

# 3. a star with the unsteady 0.362-day beat alone, on ZTF's dates: does it fake the others?
cells = []
for a, b in SEAS: d = part(Z, a, b); cells += [{k: v[u] for k, v in d.items()} for u in np.array_split(np.arange(len(d['t'])), max(1, round(len(d['t']) / 38)))]
C0 = np.array([fit(d, MEAN)[1][0] for d in cells]); tm = np.array([d['t'].mean() for d in cells]); z = np.array([(c[0] - 1j * c[1]) * np.exp(-2j * np.pi * MEAN[0] * t) for c, t in zip(C0, tm)])
hi = np.zeros((7, 2)); lead = 0
for _ in range(100):
    for i, d in enumerate(ztf):
        env = np.interp(d['t'], tm, z.real) + 1j * np.interp(d['t'], tm, z.imag); m = (env * np.exp(2j * np.pi * MEAN[0] * d['t'])).real + shuffled(d, d['m'] - dev(d)); A = [gain(d, np.linspace(MEAN[j] - .006, MEAN[j] + .006, 13), [MEAN[0]], m)[1].max() for j in (1, 2)]; hi[i] = np.maximum(hi[i], A)
note('0.362-day beat alone (unsteady), largest false 0.368', 'ztf, 7 seasons, 100 trials', f'{hi[:, 0].max():.3f}', ''); note('0.362-day beat alone (unsteady), largest false 0.346', 'ztf, 7 seasons, 100 trials', f'{hi[:, 1].max():.3f}', '')

# 4. two beats at once, or one whose strength and phase drift?  ZTF 2020/21 (192 images)
d = ztf[2]; two = fit(d, q.periods(d)[:2])[3]; x = 2 * (d['t'] - d['t'].min()) / np.ptp(d['t']) - 1; one = np.inf
for f in np.arange(2.70, 2.78, .002):
    c, s = np.cos(2 * np.pi * f * (d['t'] - d['t'].mean())), np.sin(2 * np.pi * f * (d['t'] - d['t'].mean())); P = np.polynomial.legendre.legvander(x, 8); X = np.c_[q.zero(d), P * c[:, None], P * s[:, None]] * d['w'][:, None]; y = d['m'] * d['w']; one = min(one, ((y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2).sum())
note('chi-square: two steady waves (6 numbers) or one drifting wave (19 numbers)', 'ztf 2020/21, 192 images', f'{two:.0f}', f'{one:.0f}')

# 5. waves at combinations of the beats, against other places
B, C, D = MEAN
def place(d, f, F, lo, hi, avoid):
    g = [v for v in np.arange(lo, hi, .012) if all(abs(v - u) > avoid for u in list(F) + [f])]; a = gain(d, [f], F)[1][0]; o = gain(d, g, F)[1]; return a, int((o > a).sum()), len(g), np.max(o)
for s, d in TESS.items():
    for name, f in (('0.362 + 0.368', B + C), ('0.368 + 0.346', C + D), ('0.362 + 0.346', B + D)): a, k, n, top = place(d, f, MEAN, 4.2, 8.4, .1); note('sum wave ' + name, f'tess {s}', f'{a:.2f}', f'{k} of {n} other places stronger, highest {top:.2f}')
    a, k, n, top = place(d, 2 * B - C, list(MEAN) + [B + C, C + D, B + D], 1.2, 8.4, .1); note('opposite of 0.368 about 0.362', f'tess {s}', f'{a:.2f}', f'{k} of {n} other places stronger, highest {top:.2f}')
for (a0, b0), d in zip(SEAS, ztf):
    F = q.periods(d); a, k, n, top = place(d, F[0] + F[1], F, 4.2, 8.4, .02); note('sum wave 0.362 + 0.368', f'ztf {a0}-{b0}', f'{a:.3f}', f'{k} of {n} other places stronger, highest {top:.3f}')
for lab, a0, b0 in (('2018/19 to 2020/21', 2018.5, 2021.5), ('2021/22 to 2024/25', 2021.5, 2025.5)):       # opposite side wave, seasons added up (chi-square)
    S = [d for (a, b), d in zip(SEAS, ztf) if a >= a0 and b <= b0]; F = [q.periods(d) for d in S]
    for name, sh in (('opposite of 0.368 about 0.362', lambda f: 2 * f[0] - f[1]), ('opposite of 0.346 about 0.362', lambda f: 2 * f[0] - f[2]), ('opposite of 0.346 about 0.368', lambda f: 2 * f[1] - f[2])):
        see = sum(gain(d, [sh(f)], f)[0][0] for d, f in zip(S, F)); mag = np.mean([gain(d, [sh(f)], f)[1][0] for d, f in zip(S, F)]); u = [v for v in np.arange(2.45, 3.1, .004) if all(abs(v - w) > .012 for w in list(MEAN) + [sh(MEAN)])]; o = sum(gain(d, u, f)[0] for d, f in zip(S, F)); note(name, f'ztf {lab}', f'{mag:.3f}', f'{int((o > see).sum())} of {len(u)} other places stronger')

# 6. TESS cannot measure the periods well: does the order depend on the ones assumed?
for s, d in TESS.items():
    R = np.array([fit(d, [1 / a, 1 / b, 1 / c])[0] for a in (.3614, .3616, .3619, .3622) for b in (.3677, .3679) for c in (.3456, .3458)]); note('0.362 over 0.368, periods varied', f'tess {s}', f'{(R[:, 0] / R[:, 1]).min():.2f} to {(R[:, 0] / R[:, 1]).max():.2f}', ''); note('0.346 over 0.368, periods varied', f'tess {s}', f'{(R[:, 2] / R[:, 1]).min():.2f} to {(R[:, 2] / R[:, 1]).max():.2f}', '')
for s, d in TESS.items(): u, v = (fit(d, F)[0] for F in (list(MEAN), list(MEAN) + [2 * B - C])); note('0.362 over 0.368, side wave fitted too', f'tess {s}', f'{v[0] / v[1]:.2f}', f'{u[0] / u[1]:.2f} without'); note('0.346 over 0.368, side wave fitted too', f'tess {s}', f'{v[2] / v[1]:.2f}', f'{u[2] / u[1]:.2f} without')
d = ztf[0]; F = q.periods(d); u, v = (fit(d, f)[0] for f in (F, F + [2 * F[0] - F[1]])); note('0.362 over 0.368, side wave fitted too', 'ztf 2018/19', f'{v[0] / v[1]:.2f}', f'{u[0] / u[1]:.2f} without')
d = part(Z, 2025.5, 2026); A, _, r, chi = fit(d, MEAN); e = q.formal(d, MEAN, chi); note('three beats in autumn 2025', f'ztf, {len(r)} images', ' '.join(f'{x:.2f}' for x in A), 'errors ' + ' '.join(f'{x:.2f}' for x in e))
q.OUT = OUT; q.save('tests.csv', ('test', 'data', 'value', 'comparison'), T)
