"""Measures the main beat, the side beat and their mirror waves in every light curve of this folder (needs numpy).
python3 measure.py factors | seasons | halves | steady | earlier | tests | tess | sums      each part writes its own table"""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); year = lambda t: 2000 + (np.asarray(t) - 51544.5) / 365.25; season = lambda t: np.floor(year(t) + .42).astype(int)      # season 2019 = August 2018 to July 2019
MAIN, SIDE = 1 / .34424, 1 / .35232; MIRROR, FAR = 2 * MAIN - SIDE, 2 * SIDE - MAIN      # beats per day; mirror and far: side places of an equidistant group of four
OPEN = .0020; REF = 59215.                                                               # both beats are free within this distance; date for the timing, 1 January 2021
GREEN = {'zr': 1 / .72, ' V': 1 / .84}                                                    # height of a wave in green light over that in red ZTF and in V light, from "factors"
rng = np.random.default_rng(834); label = lambda s: f'{s - 1}/{s % 100:02d}'

def load(name, scale=True, star=None, survey=None):
    R = [r for r in csv.DictReader(open(os.path.join(HERE, name + '.csv'))) if star is None or (r['gaia_dr3'] == star and r['survey'] == survey)]
    t, m, e = (np.array([float(r[k]) for r in R]) for k in ('time', 'mag', 'err')); b = np.array([r['series'] for r in R]); s = np.array([next((v for q, v in GREEN.items() if q in u), 1.) for u in b]) if scale else np.ones(len(b)); return t, m, e, b, s
def part(d, k):
    """one season: series of at least five points, each against its own median, scaled to green light"""
    t, m, e, b, s = (x[k] for x in d); u, c = np.unique(b, return_counts=True); g = np.isin(b, u[c >= 5]); t, m, e, b, s = (x[g] for x in (t, m, e, b, s)); m = m.copy()
    for u in np.unique(b): m[b == u] -= np.median(m[b == u])
    return t, m * s, e * s, b

class Fit:
    """waves F with H harmonics each and one zero point per series (drift: a cubic instead); frequencies free within open_"""
    def __init__(s, t, m, e, b, F=(MAIN, SIDE, MIRROR, FAR), H=(2, 1, 1, 1), open_=(OPEN, OPEN, 0, 0), floor=.03, drift=0):
        s.t, s.m, s.w = t, m, 1 / np.hypot(e, floor); s.t0 = t.mean(); s.x = t - s.t0; s.F0 = np.array(F); s.H = H; s.dF = np.array(open_[:len(F)], float); u, s.b = np.unique(b, return_inverse=True)
        s.O = np.hstack([(s.b == i)[:, None] * ((t - t[s.b == i].mean()) / 7)[:, None] ** p for i in range(len(u)) for p in range(drift + 1)]); s.k = s.O.shape[1]; s.night = np.unique(np.floor(t), return_inverse=True)[1]; s.nights = s.night.max() + 1; s.go(m)
    def cols(s, F): return np.hstack([s.O] + [np.stack([g(2 * np.pi * j * f * s.x) for j in range(1, h + 1) for g in (np.cos, np.sin)], 1) for f, h in zip(F, s.H)])
    def go(s, m, rounds=15):
        F = s.F0.copy(); W = s.w[:, None]
        for _ in range(rounds if s.dF.any() else 0):                         # Gauss-Newton: derivative of every beat with frequency as extra columns
            X = s.cols(F); c = np.linalg.lstsq(X * W, m * s.w, rcond=None)[0]; D = []; k = s.k
            for h, f, d in zip(s.H, F, s.dF):
                if d: D.append(sum(2 * np.pi * j * s.x * (-c[k + 2 * j - 2] * np.sin(2 * np.pi * j * f * s.x) + c[k + 2 * j - 1] * np.cos(2 * np.pi * j * f * s.x)) for j in range(1, h + 1)))
                k += 2 * h
            z = np.zeros(len(F)); z[s.dF > 0] = np.linalg.lstsq(np.hstack([X, np.stack(D, 1)]) * W, m * s.w, rcond=None)[0][-len(D):]; new = np.clip(F + z, s.F0 - s.dF, s.F0 + s.dF); done = abs(new - F).max() < 1e-7; F = new
            if done: break
        X = s.cols(F); c = np.linalg.lstsq(X * W, m * s.w, rcond=None)[0]; s.F, s.X, s.c, s.res = F, X, c, m - X @ c; k = s.k; A, P = [], []
        for f, h in zip(F, s.H): A.append(2 * np.hypot(c[k], c[k + 1])); P.append((np.arctan2(-c[k + 1], c[k]) / 2 / np.pi + f * (REF - s.t0)) % 1); k += 2 * h
        s.A, s.P = np.array(A), np.array(P); return s
    def noise(s): return s.res0 * np.sqrt(len(s.m) / (len(s.m) - s.X.shape[1] - (s.dF > 0).sum())) * rng.choice([-1, 1], s.nights)[s.night]      # leftovers with a random sign per night
    def errors(s, sims=200):
        """artificial stars with the fitted waves on the same dates"""
        s.res0 = s.res.copy(); mod = s.m - s.res; Z = [(lambda q: (q.A, q.F))(s.go(mod + s.noise())) for _ in range(sims)]; s.go(s.m); return np.std([z[0] for z in Z], 0), np.std([z[1] for z in Z], 0)

def fitted(d, clip=4.5, **k): f = Fit(*d, **k); z = abs(f.res * f.w); q = z < clip * 1.4826 * np.median(z); return Fit(*[x[q] for x in d], **k)
def spectrum(f, G, y=None, F=None):
    """drop of the squared scatter and full height for one wave at each frequency of G, next to what is already in f (F: columns to keep)"""
    Q = np.linalg.qr((f.O if F is None else F) * f.w[:, None])[0]; r = (f.m if y is None else y) * f.w; r = r - Q @ (Q.T @ r); v = r @ r; o, a = [], []
    for g in G: X = np.c_[np.cos(2 * np.pi * g * f.x), np.sin(2 * np.pi * g * f.x)] * f.w[:, None]; X = X - Q @ (Q.T @ X); c = np.linalg.lstsq(X, r, rcond=1e-3)[0]; o.append(1 - ((r - X @ c) ** 2).sum() / v); a.append(2 * np.hypot(*c))
    return np.array(o), np.array(a)
def places(lo, hi, n, gap=.02):
    """frequencies away from every combination of the waves and from its daily echoes"""
    B = np.array([i * MAIN + j * (MAIN - SIDE) + q * 1.00274 for i in range(-1, 4) for j in range(-3, 4) for q in range(-6, 7)]); o = []
    while len(o) < n:
        f = rng.uniform(lo, hi)
        if abs(B - f).min() > gap: o.append(f)
    return np.array(o)

def seasons():
    O = []
    for name in ('asassn', 'ztf'):
        d = load(name); S = season(d[0])
        for s in np.unique(S):
            if (S == s).sum() < 50: continue
            f = fitted(part(d, S == s)); E, EF = f.errors(); T = np.ptp(f.t); G = np.arange(1., 5., .1 / T); o, _ = spectrum(f, G); k = (G > 2.5) & (G < 3.334)
            D = (f.t, f.m, 1 / f.w, f.b.astype(str)); a = Fit(*D, F=(MAIN, SIDE), H=(2, 1), floor=0); c = Fit(*D, open_=(0, 0, 0, 0), floor=0)
            weak = int(f.A[1] < f.A[0]); i = f.k + (4 if weak else 0); w = 2 if weak else 4; mod = f.m - f.res - f.X[:, i:i + w] @ f.c[i:i + w]; f.res0 = f.res.copy(); N = [f.go(mod + f.noise()).A[weak] for _ in range(200)]; f.go(f.m)
            keep = np.r_[0:f.k + 6]; X = f.X[:, keep]; free = np.arange(MAIN + .03, MAIN + .11, .1 / T); u, _ = spectrum(f, free, F=X); _, v = spectrum(f, [MIRROR], F=X); _, R = spectrum(f, places(2.4, 3.5, 200), F=X)
            O.append(dict(survey=name, season=label(s), start=round(year(f.t.min()), 2), end=round(year(f.t.max()), 2), mean_year=round(year(f.t0), 2), points=len(f.t), nights=f.nights, main=f.A[0], main_err=E[0], side=f.A[1], side_err=E[1], mirror=f.A[2], mirror_err=E[2], far=f.A[3], far_err=E[3], chance95_of_weaker=np.percentile(N, 95), main_without_mirrors=a.A[0], side_without_mirrors=a.A[1],
                          main_period=round(1 / f.F[0], 5), main_period_err=round(EF[0] / f.F[0] ** 2, 5), side_period=round(1 / f.F[1], 5), side_period_err=round(EF[1] / f.F[1] ** 2, 5), main_phase=round(c.P[0], 3), side_phase=round(c.P[1], 3), strongest_period=round(1 / G[k][int(o[k].argmax())], 5), strongest_period_wide=round(1 / G[int(o.argmax())], 5), third_wave_period=round(1 / free[int(u.argmax())], 4), places_above_mirror=int((R >= v[0]).sum()), scatter_left=round(f.res.std(), 3))); show(O[-1])
    write('seasons.csv', O)

def halves():
    """every season of the change cut in two: if the main beat only slipped in phase within a season, it would lead again in the halves"""
    O = []
    for name in ('asassn', 'ztf'):
        d = load(name); S = season(d[0])
        for s in range(2018, 2023):
            t = d[0][S == s]
            if len(t) < 50: continue
            mid = (t.min() + t.max()) / 2
            for h, k in (('first', (S == s) & (d[0] < mid)), ('second', (S == s) & (d[0] >= mid))):
                q = part(d, k)
                if len(q[0]) < 40: continue
                f = fitted(q, H=(1, 1, 1), F=(MAIN, SIDE, MIRROR), open_=(OPEN, OPEN, 0)); E, _ = f.errors(); O.append(dict(survey=name, season=label(s), half=h, start=round(year(f.t.min()), 2), end=round(year(f.t.max()), 2), points=len(f.t), nights=f.nights, main=f.A[0], main_err=E[0], side=f.A[1], side_err=E[1], mirror=f.A[2], mirror_err=E[2])); show(O[-1])
    write('halves.csv', O)

def factors():
    """how much lower is the same wave in red ZTF light and in V light? one factor for all waves and seasons together"""
    O = []
    for name, tag, S_ in (('ztf', 'zr', range(2019, 2026)), ('asassn', ' V', (2018, 2019))):
        d = load(name, False); S = season(d[0]); L = [fitted(part(d, S == s)) for s in S_]; names = [np.unique(part(d, S == s)[3]) for s in S_]; G = np.arange(.45, 1.15, .01); red = [np.array([tag in n[i] for i in f.b]) for f, n in zip(L, names)]
        def best(M):
            o = np.zeros(len(G))
            for f, r, m in zip(L, red, M):
                for i, g in enumerate(G): X = f.X.copy(); X[r, f.k:] *= g; o[i] += (((m - X @ np.linalg.lstsq(X * f.w[:, None], m * f.w, rcond=None)[0]) * f.w) ** 2).sum()
            return G[int(o.argmin())]
        g = best([f.m for f in L]); B = []
        for f, r in zip(L, red): X = f.X.copy(); X[r, f.k:] *= g; f.mod = X @ np.linalg.lstsq(X * f.w[:, None], f.m * f.w, rcond=None)[0]; f.res0 = f.m - f.mod
        for _ in range(40): B.append(best([f.mod + f.noise() for f in L]))
        O.append(dict(survey=name, light='red / green (ZTF)' if tag == 'zr' else 'V / green (ASAS-SN)', seasons=f'{label(S_[0])} to {label(S_[-1])}', ratio=round(g, 2), ratio_err=round(np.std(B), 3), used=round(1 / GREEN[tag], 2))); show(O[-1])
    write('factors.csv', O)

def steady():
    O = []
    for star in ('711411618337084800', '711411480898127104'):
        for name in ('asassn', 'ztf'):
            d = load('steady_light', True, star, name); S = season(d[0])
            for s in np.unique(S):
                if (S == s).sum() < 50: continue
                f = fitted(part(d, S == s), open_=(0, 0, 0, 0)); O.append(dict(gaia_dr3=star, survey=name, season=label(s), points=len(f.t), at_main_period=round(f.A[0], 4), at_side_period=round(f.A[1], 4)))
    write('steady_stars.csv', O); print({n: max(max(o['at_main_period'], o['at_side_period']) for o in O if o['survey'] == n) for n in ('asassn', 'ztf')})

def tests(sims=200):
    """artificial stars on the real dates, weak mirror wave included: what does the fit report when nothing changes?"""
    O = []; C = {'main leads': (.25, .10, .035, 0), 'side leads': (.09, .23, .035, 0), 'main alone': (.30, 0, 0, 0), 'side alone': (0, .25, 0, 0)}
    for name in ('asassn', 'ztf'):
        d = load(name); S = season(d[0])
        for s in np.unique(S):
            if (S == s).sum() < 50: continue
            f = fitted(part(d, S == s)); f.res0 = f.res.copy(); r = {n: np.array([f.go(sum(a / 2 * np.cos(2 * np.pi * (q * f.x + rng.uniform())) for q, a in zip((MAIN, SIDE, MIRROR, FAR), A) if a) + f.noise()).A for _ in range(sims)]) for n, A in C.items()}
            O.append(dict(survey=name, season=label(s), trials_each=sims, steady_main_leads_read_wrong=int((r['main leads'][:, 1] > r['main leads'][:, 0]).sum()), steady_side_leads_read_wrong=int((r['side leads'][:, 0] > r['side leads'][:, 1]).sum()), side_seen_when_only_main_planted_max=round(r['main alone'][:, 1].max(), 3), main_seen_when_only_side_planted_max=round(r['side alone'][:, 0].max(), 3))); show(O[-1])
    write('tests.csv', O)

def earlier():
    """Catalina, 2005 to 2013, the first full winter of ASAS-SN, and Gaia DR4, 2014 to 2020; Catalina (no filter) and Gaia (G) as measured"""
    O = []
    for name, L in (('catalina', [('2005/06 and 2006/07', 2005.5, 2007.6)] + [(label(s), s - .42, s + .58) for s in range(2006, 2014)]), ('asassn', [('2012/13', 2012.58, 2013.58)]), ('gaia_dr4', [('2014 to 2017', 2014.5, 2017.), ('2018 to 2019', 2018., 2020.1)])):
        d = load(name); y = year(d[0])
        for lab, a, z in L:
            q = part(d, (y >= a) & (y < z)); f = fitted(q, F=(MAIN, SIDE, MIRROR), H=(2, 1, 1) if len(q[0]) > 100 else (1, 1, 1), open_=(.0007 if name == 'catalina' else 0, 0, 0), floor=.02); E, _ = f.errors(); T = np.ptp(f.t); G = np.arange(2.75, 3.03, .1 / T); o, _ = spectrum(f, G); g = Fit(f.t, f.m, 1 / f.w, f.b.astype(str), F=(MAIN, SIDE), H=f.H[:2], open_=(f.dF[0], 0), floor=0)
            f.res0 = f.res.copy(); w = lambda a, q: a / 2 * np.cos(2 * np.pi * (q * f.x + rng.uniform())); Z = np.array([f.go(w(.09, MAIN) + w(.23, SIDE) + w(.035, MIRROR) + f.noise()).A for _ in range(200)]); seen = int((Z[:, 1] > Z[:, 0]).sum()); f.go(f.m)       # would a lead as in 2018/19 have been recognised on these dates?
            O.append(dict(survey=name, years=lab, start=round(year(f.t.min()), 1), end=round(year(f.t.max()), 1), points=len(f.t), nights=f.nights, main=f.A[0], main_err=E[0], side=f.A[1], side_err=E[1], mirror=f.A[2], mirror_err=E[2], main_without_mirror=g.A[0], side_without_mirror=g.A[1], strongest_period=round(1 / G[int(o.argmax())], 4), scatter=round(q[1].std(), 3), full_range=round(np.ptp(np.percentile(q[1], [5, 95])), 3), scatter_left=round(f.res.std(), 3), planted_side_lead_recognised_of_200=seen)); show(O[-1])
    write('earlier.csv', O)

def tess():
    """TESS, January 2022, a cubic per orbit; and the fundamental beat a double-mode star would have"""
    d = load('tess'); f = fitted(part(d, d[0] > 0), H=(3, 2, 1, 1), open_=(.004, .004, 0, 0), floor=.005, drift=3); E, _ = f.errors(); q = Fit(f.t, f.m, 1 / f.w, f.b.astype(str), F=(MAIN, SIDE), H=(3, 2), open_=(.004, .004), floor=0, drift=3); f.res0 = f.res.copy(); mod = f.m - f.res; R = [(lambda a: a[1] / a[0])(f.go(mod + f.noise()).A) for _ in range(200)]; f.go(f.m)
    G = np.arange(1 / .470, 1 / .455, .1 / np.ptp(f.t)); O = [dict(start=round(year(f.t.min()), 2), end=round(year(f.t.max()), 2), points=len(f.t), main=f.A[0], main_err=E[0], side=f.A[1], side_err=E[1], mirror=f.A[2], mirror_err=E[2], far=f.A[3], far_err=E[3], side_over_main=round(f.A[1] / f.A[0], 3), ratio_err=round(np.std(R), 3), main_without_mirrors=q.A[0], side_without_mirrors=q.A[1], highest_wave_455_to_470=spectrum(f, G, F=f.X)[1].max())]; show(O[0])
    write('tess_fit.csv', O)

def sums():
    """sum wave of the two beats in linear light, where two separate stars in one pixel give none"""
    O = []
    for name in ('asassn', 'ztf', 'tess'):
        d = load(name); S = season(d[0])
        for s in ((2020, 2021, 2022) if name != 'tess' else (2022,)):
            q = part(d, S == s); m = q[1] if name == 'tess' else 1.0857 * (1 - 10 ** (-.4 * q[1])); f = fitted((q[0], m, q[2], q[3]), F=(MAIN, SIDE, MIRROR), H=(3, 2, 1), open_=(OPEN, OPEN, 0), floor=.005 if name == 'tess' else .02, drift=3 if name == 'tess' else 0)
            v = spectrum(f, [f.F[0] + f.F[1]], F=f.X)[1][0]; R = spectrum(f, places(5.2, 6.5, 300, .03 if name != 'tess' else .07), F=f.X)[1]; O.append(dict(survey=name, season=label(s), points=len(f.t), sum_wave=round(v, 4), places=300, places_above=int((R >= v).sum()), elsewhere95=round(np.percentile(R, 95), 4))); show(O[-1])
    write('sum_wave.csv', O)

def show(r): print(' '.join(f'{v:.3f}' if isinstance(v, float) else str(v) for v in r.values()), flush=True)
def write(n, O):
    with open(os.path.join(HERE, n), 'w', newline='') as f: w = csv.DictWriter(f, list(O[0]), lineterminator='\n'); w.writeheader(); w.writerows([{k: round(float(v), 5 if "period" in k or "phase" in k else 4) if isinstance(v, float) else v for k, v in r.items()} for r in O])

if __name__ == '__main__': {'factors': factors, 'seasons': seasons, 'halves': halves, 'steady': steady, 'earlier': earlier, 'tests': tests, 'tess': tess, 'sums': sums}[sys.argv[1]]()
