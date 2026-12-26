"""Fits both beats together in the tables of this folder (needs numpy).
python3 measure.py scale | seasons | mirror | blind | arrival | limits | sampling | comparison | tess      each part writes its own table"""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); year = lambda t: 2000 + (np.asarray(t) - 51544.5) / 365.25
USUAL, VISITOR = (1 / .3131, 1 / .3118), (1 / .3222, 1 / .3202)                 # search ranges, beats per day
SCALE = {'zg': 1.0, 'zr': 1.43, '_c': 1.08, '_o': 1.52, 'G': 1.25, 'g': 1.0, 'r': 1.40, 'i': 1.75, 'z': 1.90, 'y': 1.95}   # swings to green light (ZTF g); ZTF and ATLAS: see scale.csv
SEASONS = [(2015.5, 2016.1), (2016.1, 2017.1)] + [(y + .1, y + 1.1) for y in range(2017, 2027)]
rng = np.random.default_rng(11)

def load(name, star=None):
    if '+' in name: return [np.concatenate(z) for z in zip(*map(load, name.split('+')))]
    R = [r for r in csv.DictReader(open(os.path.join(HERE, name + '.csv'))) if star is None or r['star'] == star]
    t, m, e = (np.array([float(r[k]) for r in R]) for k in ('time', 'mag', 'err')); b = np.array([r['series'] for r in R])
    for u in np.unique(b): m[b == u] -= np.median(m[b == u])
    s = np.array([next((v for q, v in SCALE.items() if len(q) > 1 and q in u), SCALE.get(u, 1.0)) for u in b]); k = abs(m) < .8
    return t[k], (m * s)[k], (e * s)[k], b[k]
def cut(d, a, b): k = (year(d[0]) >= a) & (year(d[0]) < b); return [x[k] for x in d]
def wave(x, f): return np.stack([np.cos(2 * np.pi * f * x), np.sin(2 * np.pi * f * x)], 1)

class Fit:
    """zero point per series; beats at u and v (open), with the overtones and the sum wave tied to them when rich"""
    def __init__(s, t, m, e, b, rich=True, mirror=False):
        s.t0 = t.mean(); s.x = t - s.t0; s.m = m; s.w = 1 / np.hypot(e, .025); q, i = np.unique(b, return_inverse=True); s.O = np.eye(len(q))[i]; s.k = len(q); s.T = max(np.ptp(t), 60); s.night = np.unique(np.floor(t), return_inverse=True)[1]; s.nights = int(s.night.max() + 1); s.rich = rich; s.mirror = mirror
    def X(s, F): u, v = F; return np.hstack([s.O, wave(s.x, u), wave(s.x, v)] + ([wave(s.x, 2 * u), wave(s.x, 2 * v), wave(s.x, u + v)] if s.rich else []) + ([wave(s.x, 2 * u - v), wave(s.x, 2 * v - u)] if s.mirror else []))
    def lin(s, X): W = X * s.w[:, None]; c = np.linalg.lstsq(W, s.m * s.w, rcond=None)[0]; r = s.m * s.w - W @ c; return r @ r, c
    def run(s, R=(USUAL, VISITOR), step=.15, start=None):
        G = [np.arange(a, b + 1e-9, step / s.T) for a, b in R]; best = None
        for first in (0, 1):
            F = list(start) if start else [g[len(g) // 2] for g in G]; last = 1e99
            for _ in range(6):
                for i in ((first, 1 - first)):
                    o = [s.lin(s.X([f if j == i else F[j] for j in (0, 1)]))[0] for f in G[i]]; F[i] = G[i][int(np.argmin(o))]
                if last - min(o) < 1e-3 * min(o): break
                last = min(o)
            if best is None or min(o) < best[0]: best = min(o), list(F)
            if start: break
        s.F = best[1]; s.M = s.X(s.F); s.chi, s.c = s.lin(s.M); s.res = s.m - s.M @ s.c; return s
    def swing(s, c=None): c = s.c if c is None else c; return np.array([2 * np.hypot(c[s.k + 2 * j], c[s.k + 2 * j + 1]) for j in range((s.M.shape[1] - s.k) // 2)])
    def noise(s): return s.res * np.sqrt(len(s.m) / max(5, len(s.m) - s.M.shape[1] - 2)) * rng.choice([-1, 1], s.nights)[s.night]     # leftovers, sign drawn night by night

def fitted(d, rich=None, R=(USUAL, VISITOR), mirror=False):
    rich = len(d[0]) >= 100 if rich is None else rich; f = Fit(*d, rich, mirror).run(R); k = abs(f.res) < 5 * 1.4826 * np.median(abs(f.res)); return Fit(*[x[k] for x in d], rich, mirror).run(R)

def planted(f, sims):
    """errors: artificial stars with the fitted beats on the same dates; chance: the same without the weaker beat"""
    S, F0, m0, M, c = [], f.F, f.m, f.M, f.c; A = f.swing(); weak = int(np.argmin(A[:2])); c1 = c.copy(); drop = [f.k + 2 * weak, f.k + 2 * weak + 1] + ([f.k + 6 + 0, f.k + 6 + 1] if f.rich and weak == 1 else []) + ([f.k + 4, f.k + 5] if f.rich and weak == 0 else []) + ([f.k + 8, f.k + 9] if f.rich else []); c1[drop] = 0; N = []; res, chi = f.res, f.chi
    for _ in range(sims):
        f.m = M @ c + Fit.noise(f); g = Fit.__new__(Fit); g.__dict__.update(f.__dict__); g.run(start=F0); S.append(list(g.swing()[:2]) + g.F + list(g.swing()[-2:]))
        f.m = M @ c1 + Fit.noise(f); g.m = f.m; g.run(); N.append(g.swing()[weak])
    f.m = m0; f.F, f.M, f.c, f.res, f.chi = F0, M, c, res, chi; S = np.array(S); return S.std(0), np.percentile(N, 95), np.mean(np.array(N) >= A[weak]), S

def row(name, a, b, f, sims):
    E, ch, p, S = planted(f, sims); A = f.swing(); g = .15 / f.T / np.sqrt(12); E[2:4] = np.hypot(E[2:4], g); return dict(telescope=name, start=a, end=b, mean_year=round(float(year(f.t0)), 2), points=len(f.m), nights=f.nights, usual_period=round(1 / f.F[0], 6), usual_period_err=round(E[2] / f.F[0] ** 2, 6), usual=round(A[0], 4), usual_err=round(E[0], 4), visitor_period=round(1 / f.F[1], 6), visitor_period_err=round(E[3] / f.F[1] ** 2, 6), visitor=round(A[1], 4), visitor_err=round(E[1], 4), weaker_by_chance95=round(ch, 3), weaker_chance=round(p, 3), rms=round(f.res.std(), 3))

def seasons(sims=200):
    O = []
    for name in ('ztf', 'atlas'):
        d = load(name)
        for a, b in SEASONS:
            q = cut(d, a, b)
            if len(q[0]) < 60: continue
            O.append(row(name, a, b, fitted(q), sims)); print(O[-1], flush=True)
    O.append(row('panstarrs', 2009, 2014, fitted(load('panstarrs')), sims)); print(O[-1]); d = load('gaia_dr4')
    for a, b in ((2014.5, 2016.0), (2016.0, 2017.95), (2018.1, 2020.1)): O.append(row('gaia_dr4', a, b, fitted(cut(d, a, b)), sims)); print(O[-1], flush=True)
    write('seasons.csv', O)

def scale():
    """swing of the usual beat per colour in 2021 to 2025, when it ruled: factors to ZTF green"""
    O = []; z, a = load('ztf'), load('atlas')
    for y in (2021, 2022, 2023, 2024, 2025):
        ref = None
        for d, c in ((z, 'zg'), (z, 'zr'), (a, '_c'), (a, '_o')):
            q = cut(d, y + .1, y + 1.1); k = np.array([c in u for u in q[3]]); s = SCALE[c]; q = [q[0][k], q[1][k] / s, q[2][k] / s, q[3][k]]
            f = fitted(q, False); A = f.swing()[0]; E = f.res.std() * 2 * np.sqrt(2 / len(f.m)); ref = (A, E) if c == 'zg' else ref
            O.append(dict(year=y, colour=c, points=len(f.m), usual_unscaled=round(A, 3), err=round(E, 3), factor=round(ref[0] / A, 3), factor_err=round(ref[0] / A * np.hypot(ref[1] / ref[0], E / A), 3))); print(O[-1])
    for c in ('zr', '_c', '_o'):
        q = [(r['factor'], 1 / r['factor_err'] ** 2) for r in O if r['colour'] == c]; F = np.array(q); print(c, 'mean', round(np.average(F[:, 0], weights=F[:, 1]), 3), 'spread', round(F[:, 0].std(ddof=1), 3))
    write('scale.csv', O)

def mirror(sims=100):
    """the same fits with two more waves at the mirrored distances, 2u-v (0.3042 d) and 2v-u (0.3304 d): does the order of the beats survive?"""
    O = []; J = [(n, a, b) for n in ('ztf', 'atlas') for a, b in SEASONS if len(cut(load(n), a, b)[0]) >= 60] + [('panstarrs', 2009, 2014)] + [('gaia_dr4', a, b) for a, b in ((2014.5, 2016.0), (2016.0, 2017.95), (2018.1, 2020.1))]
    for n, a, b in J:
        q = cut(load(n), a, b); f0 = fitted(q); f = fitted(q, mirror=True); A0, A = f0.swing(), f.swing(); E, ch, p, S = planted(f, sims); D = S[:, 1] - S[:, 0]
        O.append(dict(telescope=n, start=a, end=b, points=len(f.m), usual_plain=round(A0[0], 3), visitor_plain=round(A0[1], 3), usual=round(A[0], 3), usual_err=round(E[0], 3), visitor=round(A[1], 3), visitor_err=round(E[1], 3), lead=round(A[1] - A[0], 3), lead_err=round(D.std(), 3), at_03042=round(A[-2], 3), at_03042_err=round(E[4], 3), at_03304=round(A[-1], 3), at_03304_err=round(E[5], 3))); print(*O[-1].values(), flush=True)
    write('mirror.csv', O)

def blind():
    """strongest single wave between 1.5 and 6 beats per day, no period assumed"""
    O = []
    for n in ('ztf', 'atlas'):
        d = load(n)
        for a, b in SEASONS:
            q = cut(d, a, b)
            if len(q[0]) < 60: continue
            f = Fit(*q, False); F = np.arange(1.5, 6, .1 / f.T); W = f.O * f.w[:, None]; Q = np.linalg.qr(W)[0]; y = f.m * f.w; y = y - Q @ (Q.T @ y); c = []
            for u in F: B = wave(f.x, u) * f.w[:, None]; B = B - Q @ (Q.T @ B); g = np.linalg.solve(B.T @ B, B.T @ y); c.append(g @ (B.T @ y))
            c = np.array(c); i = int(np.argmax(c)); O.append(dict(telescope=n, start=a, end=b, points=len(q[0]), strongest_period=round(1 / F[i], 5), share_explained=round(c[i] / (y @ y), 3))); print(*O[-1].values(), flush=True)
    write('blind.csv', O)

def arrival(places=60):
    """does the visitor stand out before 2018? chi-square with it beside the usual beat, against 60 other frequency ranges of the same width"""
    O = []; hw = (VISITOR[1] - VISITOR[0]) / 2
    for n, a, b in (('panstarrs', 2009, 2014), ('gaia_dr4', 2014.5, 2015.3), ('gaia_dr4', 2015.1, 2016.0), ('gaia_dr4', 2014.5, 2016.0), ('atlas', 2015.5, 2016.0), ('gaia_dr4+atlas', 2015.1, 2016.0), ('gaia_dr4+atlas', 2016.1, 2016.5), ('gaia_dr4+atlas', 2016.5, 2017.1), ('atlas', 2016.1, 2017.1), ('gaia_dr4+atlas', 2016.1, 2017.1), ('atlas', 2017.1, 2018.1)):
        q = cut(load(n), a, b)
        if len(q[0]) < 15: continue
        f = Fit(*q, False); G = np.arange(*USUAL, .3 / f.T); K = lambda u: np.hstack([f.O, wave(f.x, u)] + ([wave(f.x, 2 * u)] if len(q[0]) > 25 else []))
        gain = lambda lo, hi: min((f.lin(np.hstack([K(u), wave(f.x, v)]))[0], u, v) for u in G for v in np.arange(lo, hi, .25 / f.T))
        one = min(f.lin(K(u))[0] for u in G); two, u, v = gain(*VISITOR); c = f.lin(np.hstack([K(u), wave(f.x, v)]))[1]; ref = []
        while len(ref) < places:
            z = rng.uniform(1.5, 5.5)
            if min(abs(z - j * 1.0027379 - k * g) for j in range(-3, 4) for k in (1, -1) for g in (3.2, 3.1138, 6.4)) > .03: ref.append(gain(z - hw, z + hw)[0])
        O.append(dict(telescope=n, start=a, end=b, points=len(f.m), nights=f.nights, chi2_usual_alone=round(one, 1), chi2_with_visitor=round(two, 1), usual=round(2 * np.hypot(*c[f.k:f.k + 2]), 3), visitor=round(2 * np.hypot(*c[-2:]), 3), visitor_period=round(1 / v, 5), other_ranges_better=int(sum(r <= two for r in ref)), other_ranges=places, best_other_chi2=round(min(ref), 1))); print(*O[-1].values(), flush=True)
    write('arrival.csv', O)

def sampling(sims=300):
    """can the observing dates fake a lead or a tie? artificial stars on the dates of 2018, leftovers as noise"""
    O = []
    for n in ('ztf', 'atlas'):
        f = fitted(cut(load(n), 2018.1, 2019.1))
        for lab, U, V in (('usual beat alone, as strong as in 2025', .47, 0), ('both, as in 2025', .47, .08), ('both equal', .27, .27), ('visitor alone', 0, .34)):
            A = []
            for _ in range(sims):
                f.m = U / 2 * np.cos(2 * np.pi * (rng.uniform(1 / .31255, 1 / .31243) * f.x + rng.uniform())) + V / 2 * np.cos(2 * np.pi * (rng.uniform(1 / .32127, 1 / .32111) * f.x + rng.uniform())) + f.noise(); g = Fit.__new__(Fit); g.__dict__.update(f.__dict__); A.append(g.run(step=.25).swing()[:2])
            A = np.array(A); D = A[:, 1] - A[:, 0]; O.append(dict(telescope=n, planted=lab, usual_in=U, visitor_in=V, trials=sims, usual_out=round(A[:, 0].mean(), 3), usual_sd=round(A[:, 0].std(), 3), visitor_out=round(A[:, 1].mean(), 3), visitor_sd=round(A[:, 1].std(), 3), largest_lead_of_visitor=round(D.max(), 3), lead_of_0p10_or_more=int((D >= .10).sum()))); print(*O[-1].values(), flush=True)
    write('sampling.csv', O)

def comparison():
    """two steady stars of the same brightness, measured in the same way at both periods"""
    O = []
    for star in 'AB':
        d = load('atlas_comparison', star)
        for a, b in SEASONS:
            q = cut(d, a, b)
            if len(q[0]) < 60: continue
            f = fitted(q, False); A = f.swing(); O.append(dict(star=star, start=a, end=b, points=len(f.m), at_usual=round(A[0], 3), at_visitor=round(A[1], 3), rms=round(f.res.std(), 3)))
        print(star, 'largest', max(max(r['at_usual'], r['at_visitor']) for r in O if r['star'] == star), flush=True)
    write('comparison.csv', O)

def tess(sims=300):
    """beats in each TESS sector (electrons per second, slow drifts out), mirrored waves included; errors from leftovers moved in half-day blocks; chance: one more wave at 300 other places"""
    R = list(csv.DictReader(open(os.path.join(HERE, 'tess.csv')))); O = []
    for sec in ('54', '81'):
        t = np.array([float(r['time']) for r in R if r['sector'] == sec]); y = np.array([float(r['flat']) for r in R if r['sector'] == sec]); f = Fit(t, y, np.full(len(t), 1e-9), np.array(['T'] * len(t)), True, True); f.w[:] = 1; f.T = np.ptp(t); G = np.arange(1.5, 6, .1 / f.T); free = []; K = f.O
        for _ in range(2):
            c = [f.lin(np.hstack([K, wave(f.x, g)]))[0] if all(abs(g - h) > .5 / f.T for h in free) else 1e99 for g in G]; free.append(float(G[int(np.argmin(c))])); K = np.hstack([K, wave(f.x, free[-1])])
        f.run(step=.05); A = f.swing(); m0, F0, M, c = f.m, f.F, f.M, f.c; B = np.unique(np.floor(t * 2), return_inverse=True)[1]; blocks = [np.where(B == k)[0] for k in range(B.max() + 1)]; S = []
        for _ in range(sims): f.m = M @ c + np.concatenate([f.res[blocks[k]] for k in rng.permutation(len(blocks))]); S.append(f.swing(f.lin(M)[1]))
        f.m = m0; E = np.std(S, 0); N = []
        while len(N) < 300:
            g = rng.uniform(1.5, 8)
            if min(abs(g - h) for h in (F0[0], F0[1], 2 * F0[0], 2 * F0[1], F0[0] + F0[1], 2 * F0[0] - F0[1], 2 * F0[1] - F0[0])) > 1.2 / f.T: N.append(2 * np.hypot(*f.lin(np.hstack([M, wave(f.x, g)]))[1][-2:]))
        O.append(dict(sector=sec, mean_year=round(float(year(t.mean())), 2), points=len(t), days=round(f.T, 1), strongest_free=round(1 / free[0], 4), second_free=round(1 / free[1], 4), usual_period=round(1 / F0[0], 4), usual=round(A[0], 2), usual_err=round(E[0], 2), visitor_period=round(1 / F0[1], 4), visitor=round(A[1], 2), visitor_err=round(E[1], 2), ratio=round(A[1] / A[0], 3), ratio_err=round(float(np.std([s[1] / s[0] for s in S])), 3), usual_half=round(A[2], 2), sum_wave=round(A[4], 2), sum_err=round(E[4], 2), at_03042=round(A[5], 2), at_03042_err=round(E[5], 2), at_03304=round(A[6], 2), at_03304_err=round(E[6], 2), chance95=round(np.percentile(N, 95), 2), chance_max=round(max(N), 2))); print(O[-1], flush=True)
    write('tess_waves.csv', O)

def limits(sims=200):
    """Pan-STARRS, 2009 to 2013: how strong could a steady visitor be and still look as weak as seen? planted with random phase and period, periods open in the fit"""
    f = fitted(load('panstarrs')); A = f.swing(); f0 = f.F; keep = f.k + 2; mod = f.M[:, :keep] @ f.c[:keep]; O = []
    for V in (.05, .1, .15, .2, .25, .3, .35, .4):
        k = 0
        for _ in range(sims):
            f.m = mod + V / 2 * np.cos(2 * np.pi * (rng.uniform(1 / .3215, 1 / .3208) * f.x + rng.uniform())) + f.noise(); g = Fit.__new__(Fit); g.__dict__.update(f.__dict__); k += g.run(step=.3).swing()[1] <= A[1]
        O.append(dict(telescope='panstarrs', start=2009, end=2014, seen=round(A[1], 3), planted=V, trials=sims, looks_as_weak_as_seen=int(k))); print(*O[-1].values(), flush=True)
    write('limits.csv', O)

def write(n, O):
    with open(os.path.join(HERE, n), 'w', newline='') as f: w = csv.DictWriter(f, list(O[0])); w.writeheader(); w.writerows(O)

if __name__ == '__main__': globals()[sys.argv[1]]()
