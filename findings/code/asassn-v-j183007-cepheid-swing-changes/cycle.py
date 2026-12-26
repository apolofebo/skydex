"""Searches each telescope's light by itself for a cycle in the swing, compares simple explanations and tries artificial steady stars. Needs numpy; about a minute on one core.
Usage: python3 cycle.py   (writes cycles.csv and trials.csv)
Models: steady = one wave; two beats = two waves of free period and size; cycle = one wave whose swing and timing change with one free cycle (the beat and one side wave on either side at the same distance); shaped cycle = two side waves on either side."""
import csv, os, numpy as np
from measure import H, SETS, TAU, T0, columns, fit, year, light
rng = np.random.default_rng(5230); BEATS = np.arange(5.2285, 5.23301, .0005); LONG = 1 / np.linspace(1 / 6000, 1 / 120, 300)
def ready(t, y, c):
    g = np.ones(len(t), bool)
    for _ in range(3): _, s, _, _ = fit(t[g], y[g], c[g], side(5.2305, 1410, 1)); r = y - columns(t, c, side(5.2305, 1410, 1))[0] @ s; g = abs(r) < 4 * 1.4826 * np.median(abs(r[g]))
    return t[g], y[g], c[g]
side = lambda p, m, k: [1 / p + j / m for j in range(-k, k + 1)]
def basis(t, c, fr): return np.linalg.qr(columns(t, c, fr)[0])[0]
def left(Q, Y): return (Y ** 2).sum(0) - ((Q.T @ Y) ** 2).sum(0)          # what a model leaves, for many light curves at once
def shuffled(r, N, block=15):
    """noise in blocks of 15 nights, so that slow noise stays"""
    n = len(r); B = [np.arange(i, min(n, i + block)) for i in range(0, n, block)]; return np.array([r[np.concatenate([B[j] for j in rng.permutation(len(B))])] for _ in range(N)]).T
def search(t, c, Y, cycles, beats=BEATS, k=1):
    best = np.full(Y.shape[1], np.inf); at = np.zeros(Y.shape[1]); bt = np.zeros(Y.shape[1]); curve = []
    for m in cycles:
        z = np.full(Y.shape[1], np.inf)
        for p in beats: v = left(basis(t, c, side(p, m, k)), Y); up = v < best; best[up] = v[up]; at[up] = m; bt[up] = p; z = np.minimum(z, v)
        curve.append(z[0])
    return best, at, bt, np.array(curve)
if __name__ == '__main__':
    A = SETS; ASN = light('asassn.csv', 'camera'); OUT, TR = [], []
    for name, S in (('ASAS-3', A['ASAS-3 V']), ('Gaia', A['Gaia G']), ('ASAS-SN', ASN)):
        t, y, c = ready(*S); o = np.argsort(t); t, y, c = t[o], y[o], c[o]; y = y - np.array([np.median(y[c == x]) for x in c]); n, Y = len(t), y[:, None]
        steady = min(left(basis(t, c, [1 / p]), Y)[0] for p in BEATS); b, m, p, curve = search(t, c, Y, LONG); fine = np.arange(m[0] - 120, m[0] + 121, 5); b, m, p, _ = search(t, c, Y, fine); b5, m5, p5, _ = search(t, c, Y, np.arange(m[0] - 80, m[0] + 81, 5), k=2)
        two = min((left(basis(t, c, [1 / q, 1 / q + s / d]), Y)[0], q, s * d) for q in np.arange(5.228, 5.2335, .0005) for d in range(700, 3001, 25) for s in (1, -1))
        unit = b5[0] / (n - len(set(c)) - 12); far = abs(1 / LONG - 1 / m[0]) > 1.5 / np.ptp(t); second = curve[far].min()
        _, s, X, k = fit(t, y, c, side(p[0], m[0], 1)); model = X @ s; r = (y - model) * np.sqrt(n / (n - X.shape[1])); N = 200; err = search(t, c, model[:, None] + shuffled(r, N), np.arange(m[0] - 200, m[0] + 201, 10), [p[0]])[1].std()
        _, s1, X1, _ = fit(t, y, c, [1 / p[0]]); N = 1000; Z = (X1 @ s1)[:, None] + shuffled(r, N); st = np.min([left(basis(t, c, [1 / q]), Z) for q in BEATS[::2]], 0); g = st / search(t, c, Z, LONG[::2], BEATS[::4])[0] - 1; g0 = steady / b[0] - 1; dof = n - X.shape[1]
        OUT.append((name, n, f'{p[0]:.4f}', f'{m[0]:.0f}', f'{err:.0f}', f'{m5[0]:.0f}', f'{steady / unit:.0f}', f'{two[0] / unit:.0f}', f'{abs(two[2])}', f'{b[0] / unit:.0f}', f'{b5[0] / unit:.0f}', f'{second / unit:.0f}')); TR += [(name, i, f'{v * dof:.1f}') for i, v in enumerate(g)]
        print(*OUT[-1], '| gain %.0f, artificial stars: highest %.0f, median %.0f of %d' % (g0 * dof, g.max() * dof, np.median(g) * dof, N), flush=True); TR.append((name, 'star', f'{g0 * dof:.1f}'))
    for name, S in (('comparison star, ASAS-3', A['comparison star, ASAS-3 V']), ('comparison star, ASAS-SN', light('asassn_comparison.csv', 'camera'))):
        t, y, c = ready(*S); Y = (y - np.array([np.median(y[c == x]) for x in c]))[:, None]; st = min(left(basis(t, c, [1 / p]), Y)[0] for p in BEATS); b = search(t, c, Y, LONG)[0][0]; g = (st / b - 1) * (len(t) - len(set(c)) - 6); TR.append((name, 'star', f'{g:.1f}')); print(name, 'gain %.0f' % g)
    csv.writer(open(os.path.join(H, 'cycles.csv'), 'w', newline='')).writerows([('telescope', 'points', 'beat_d', 'cycle_d', 'error_d', 'cycle_d_shaped', 'left_steady', 'left_two_beats', 'their_beating_d', 'left_cycle', 'left_shaped_cycle', 'left_next_best_cycle')] + OUT)
    csv.writer(open(os.path.join(H, 'trials.csv'), 'w', newline='')).writerows([('telescope', 'artificial_star', 'gain_from_a_cycle')] + TR)
