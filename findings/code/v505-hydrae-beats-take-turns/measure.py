"""Makes swings.csv, months.csv and tests.csv from the light curves in this folder.   python3 measure.py [outdir]   (numpy, a few minutes)"""
import csv, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else H; rng = np.random.default_rng(505)
BEATS = ('0.362', '0.368', '0.346'); MEAN = np.array([1 / .3616, 1 / .3679, 1 / .3458]); OPEN = ((.3605, .3632), (.3670, .3688), (.3448, .3468))
SCALE = {'zr': 1.43, 'r': 1.39, 'i': 1.78, 'z': 2.13, 'y': 2.2}; JITTER = {'ztf': .03, 'gaia_dr4': .02, 'catalina': .035, 'panstarrs': .03}
year = lambda t: 2000 + (t - 51544.5) / 365.25
rows = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
def save(name, head, R):
    with open(os.path.join(OUT, name), 'w', newline='') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(R)
def load(n):
    R = rows(n + '.csv'); t, m, e = (np.array([float(r[k]) for r in R]) for k in ('time', 'mag', 'err')); s = np.array([r['series'] for r in R]); k = np.array([next((v for q, v in SCALE.items() if x == q or (q == 'zr' and x.startswith(q))), 1.) for x in s])
    for x in set(s): m[s == x] -= np.median(m[s == x])
    g = (abs(m) < .8) & (e < .25) & np.array([(s == x).sum() >= 15 or n == 'panstarrs' for x in s]); return dict(t=t[g], m=(m * k)[g], w=1 / np.hypot(e * k, JITTER[n] * k)[g], s=s[g])
def load_tess(sec): R = [r for r in rows('tess.csv') if r['sector'] == str(sec)]; t, m = (np.array([float(r[k]) for r in R]) for k in ('time', 'flux')); return dict(t=t, m=m, w=np.ones(len(t)), s=np.full(len(t), 'T'))
part = lambda d, a, b: (lambda q: {k: v[q] for k, v in d.items()})((year(d['t']) >= a) & (year(d['t']) < b))
def wave(t, F, t0): return np.array([g(2 * np.pi * f * (t - t0)) for f in F for g in (np.cos, np.sin)]).reshape(2 * len(F), len(t)).T
zero = lambda d: np.array([d['s'] == x for x in np.unique(d['s'])], float).T
def formal(d, F, chi):
    X = np.c_[zero(d), wave(d['t'], F, d['t'].mean())] * d['w'][:, None]; V = np.diag(np.linalg.inv(X.T @ X)); n = X.shape[1] - 2 * len(F); return 2 * np.sqrt(np.maximum(1, chi / max(1, len(X) - X.shape[1])) * (V[n::2] + V[n + 1::2]) / 2)
def fit(d, F, m=None):
    """all waves together, one zero point per series: full heights, cos/sin pairs, leftovers, chi-square"""
    Z = zero(d); n = Z.shape[1]; X = np.c_[Z, wave(d['t'], F, d['t'].mean())]; y = d['m'] if m is None else m; c = np.linalg.lstsq(X * d['w'][:, None], y * d['w'], rcond=None)[0]; r = y - X @ c; a = c[n:].reshape(-1, 2); return 2 * np.hypot(*a.T), a, r, ((r * d['w']) ** 2).sum()
def gain(d, grid, F=(), m=None):
    """drop in chi-square and full height for one more wave at each frequency of the grid"""
    w = d['w'][:, None]; X = np.c_[zero(d), wave(d['t'], F, d['t'].mean())] * w; Q = np.linalg.qr(X)[0]; y = (d['m'] if m is None else m) * d['w']; y = y - Q @ (Q.T @ y); G, A = [], []
    for f in grid: h = wave(d['t'], [f], d['t'].mean()) * w; h = h - Q @ (Q.T @ h); b = h.T @ y; c = np.linalg.solve(h.T @ h + 1e-9 * np.eye(2), b); G.append(b @ c); A.append(2 * np.hypot(*c))
    return np.array(G), np.array(A)
def periods(d, m=None, use=(0, 1, 2), rounds=2):
    T = np.ptp(d['t']); F = {j: MEAN[j] for j in use}; grid = {j: np.arange(1 / OPEN[j][1], 1 / OPEN[j][0], .2 / T) for j in use}
    for _ in range(rounds):
        for j in use:
            g = gain(d, grid[j], [F[i] for i in use if i != j], m)[0]; k = int(g.argmax()); F[j] = grid[j][k]
            if 0 < k < len(g) - 1: u, v, x = g[k - 1:k + 2]; F[j] += (grid[j][1] - grid[j][0]) * (u - x) / (2 * (u - 2 * v + x))   # top of the parabola
    return [F[j] for j in use]
def shuffled(d, r): b = np.floor(d['t']).astype(int); u, i = np.unique(b, return_inverse=True); return r * rng.choice([-1, 1], len(u))[i]            # leftovers change sign night by night (TESS: day by day)
def clip(d):
    for _ in range(3): F = periods(d); r = fit(d, F)[2]; k = abs(r) < 4.5 * 1.4826 * np.median(abs(r)); d = {q: v[k] for q, v in d.items()}
    return d
def season(d, fixed=False, n=200):
    d = d if fixed else clip(d); F = list(MEAN) if fixed else periods(d); A, a, r, chi = fit(d, F); model = d['m'] - r; r = r * np.sqrt(len(r) / (len(r) - 10)); B, P = [], []
    for _ in range(n): m = model + shuffled(d, r); f = F if fixed else periods(d, m, rounds=1); B.append(fit(d, f, m)[0]); P.append(1 / np.array(f))
    B, P = np.array(B), np.array(P); E = np.maximum(B.std(0), formal(d, F, chi)); chance = []
    for j in range(3):                                                                              # the same star without beat j: how strong does it seem?
        o = [i for i in range(3) if i != j]; base = model - wave(d['t'], [F[j]], d['t'].mean()) @ a[j]; C = []
        for _ in range(n // 2): m = base + shuffled(d, r); C.append(fit(d, list(MEAN), m)[0][j] if fixed else gain(d, np.arange(1 / OPEN[j][1], 1 / OPEN[j][0], .25 / np.ptp(d['t'])), [F[i] for i in o], m)[1].max())
        chance.append(np.percentile(C, 95))
    return d, F, A, B, P, E, chance, r, model

if __name__ == '__main__':
    D = {n: load(n) for n in JITTER}; S = []
    LIST = [('catalina', 2005, 2008.6), ('catalina', 2008.6, 2014), ('gaia_dr4', 2014, 2017.2), ('gaia_dr4', 2017.2, 2020.5)] + [('ztf', a, b) for a, b in ((2018.5, 2019.5), (2019.5, 2020.5), (2020.5, 2021.5), (2021.5, 2022.5), (2022.5, 2023.5), (2023.5, 2024.5), (2024.5, 2025.5))] + [('tess', s, None) for s in (8, 34, 61, 88)]
    for n, a, b in LIST:
        d, F, A, B, P, E, ch, r, model = season(load_tess(a) if n == 'tess' else part(D[n], a, b), n == 'tess'); y = year(d['t'])
        S.append([n if n != 'tess' else f'tess sector {a}', f'{y.min():.2f}', f'{y.max():.2f}', f'{y.mean():.3f}', len(y), len(np.unique(np.floor(d['t'])))] + sum([[f'{1 / F[j]:.6f}', f'{P[:, j].std():.6f}', f'{A[j]:.3f}', f'{E[j]:.3f}', f'{ch[j]:.3f}'] for j in range(3)], []) + [f'{(B[:, 0] > B[:, 1]).mean():.3f}', f'{(B[:, 2] > B[:, 1]).mean():.3f}']); print(*S[-1], flush=True)
    save('swings.csv', ['telescope', 'start', 'end', 'mean_year', 'points', 'nights'] + [f'{b}_{k}' for b in BEATS for k in ('period', 'period_err', 'swing', 'err', 'chance95')] + ['trials_0.362_above_0.368', 'trials_0.346_above_0.368'], S)
    z = part(D['ztf'], 2018.5, 2025.5); cut = np.r_[0, np.where(np.diff(z['t']) > 50)[0] + 1, len(z['t'])]; M = []
    for i, j in zip(cut[:-1], cut[1:]):
        if j - i < 30: continue
        for u in np.array_split(np.arange(i, j), max(1, round((j - i) / 38))):
            d = {k: v[u] for k, v in z.items()}; r = fit(d, MEAN)[2]; k = abs(r) < 4.5 * 1.4826 * np.median(abs(r)); d = {q: v[k] for q, v in d.items()}; A, a, r, chi = fit(d, MEAN); m = d['m'] - r; r = r * np.sqrt(len(r) / (len(r) - 8)); B = np.array([fit(d, MEAN, m + shuffled(d, r))[0] for _ in range(300)]).std(0); B = np.maximum(B, formal(d, MEAN, chi)); y = year(d['t'])
            M.append([f'{y.min():.5f}', f'{y.max():.5f}', f'{y.mean():.2f}', len(y)] + sum([[f'{x:.3f}', f'{e:.3f}'] for x, e in zip(A, B)], []))
    save('months.csv', ['start', 'end', 'mean_year', 'points'] + [f'{b}_{k}' for b in BEATS for k in ('swing', 'err')], M); [print(*q) for q in M]
