#!/usr/bin/env python3
"""Is the distant Kuiper belt tilted ("Planet Y")?  Re-test with every known object.

Reads catalog.csv (barycentric ecliptic J2000 orbits) and prints every measured tilt of the entry.
Needs numpy and scipy only:  python3 tilt_test.py [--quick]

Statistic: the likelihood of Siraj, Chyba and Tremaine (2025, MNRAS 543 L27), the orbit pole J given the sky
position r, f ~ exp(g m.J) / I0(g sin(m,r)), maximised over the mean pole m and the concentration g.
Objects that may be in resonance with Neptune count by weight:  L = (1-p) f(J|m) + p f(J|invariable plane),
p = share of 91 clones that SBDynT calls resonant.
Chance levels: the mirror test. Where an object was found, its orbit has a twin with the same inclination that
sinks where the real one climbs. For a belt symmetric about a plane both are equally likely to be found, wherever
surveys looked, so real orbits and twins are swapped at random and the fit is repeated. If the fit uses the places
of a later date, as the 2025 paper does, the twins are first carried to that date on their own mirrored paths.
"""
import collections, csv, os, sys
import multiprocessing as mp
os.environ.setdefault("OMP_NUM_THREADS", "1")      # one core per test, several tests at a time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.special import i0e

D = np.pi / 180
MU = 39.529897781574  # GM of the Sun and planets, au^3 per Julian year^2 (moves objects along their orbits)
MAY2025, TODAY = 2460809.5, 2461399.5      # the paper's date, 14 May 2025, and 25 December 2026
G = np.geomspace(1.5, 60, 14)


def unit(v):
    return v / np.sqrt((v * v).sum(-1, keepdims=True))


def pole(node, inc):
    node, inc = np.asarray(node) * D, np.asarray(inc) * D
    return np.stack([np.sin(inc) * np.sin(node), -np.sin(inc) * np.cos(node), np.cos(inc)], -1)


FLAT = pole(107.58, 1.579)    # invariable plane of the known planets (Souami and Souchay 2012)
CLAIM = pole(120.0, 15.0)     # the published plane as printed, "about 15 and about 120 degrees"
FIGURE = pole(117.0, 13.0)    # the published plane as drawn in the paper's figure 2
LEAN = pole(233.6, 5.4)       # best plane of the first main test, fixed in ADDENDUM-2.md before group D was measured
X = unit(CLAIM - (CLAIM @ FLAT) * FLAT)    # tilts are measured from FLAT, towards the published plane (X) and across (Y)
Y = np.cross(FLAT, X)


def read(path):
    num = "a_au e i_deg node_deg peri_deg M_deg epoch_jd found_jd pole_err_deg share_inside resonant_share arc_days condition_code".split()
    return [{k: (float(v) if k in num and v != "" else v) for k, v in r.items()} for r in csv.DictReader(open(path))]


def place(r, jd):
    """unit vector from the barycentre to the object at a date (two-body motion)"""
    a, e = r["a_au"], r["e"]
    M = r["M_deg"] * D + np.sqrt(MU / a**3) * (jd - r["epoch_jd"]) / 365.25
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = M + 0.85 * e * np.sign(np.sin(M))
    for _ in range(80):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    x, y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
    O, i, w = r["node_deg"] * D, r["i_deg"] * D, r["peri_deg"] * D
    P = np.array([np.cos(O) * np.cos(w) - np.sin(O) * np.sin(w) * np.cos(i),
                  np.sin(O) * np.cos(w) + np.cos(O) * np.sin(w) * np.cos(i), np.sin(w) * np.sin(i)])
    Q = np.array([-np.cos(O) * np.sin(w) - np.sin(O) * np.cos(w) * np.cos(i),
                  -np.sin(O) * np.sin(w) + np.cos(O) * np.cos(w) * np.cos(i), np.cos(w) * np.sin(i)])
    return unit(x * P + y * Q)


def arrays(rows, when=None, weights=True):
    """orbit poles, places used by the fit (when=None: where found), places where found, resonant shares"""
    J = np.array([pole(r["node_deg"], r["i_deg"]) for r in rows])
    R = np.array([place(r, r["found_jd"]) for r in rows])
    P = R if when is None else np.array([place(r, when) for r in rows])
    return J, P, R, np.array([r["resonant_share"] for r in rows], float) if weights else None


def logf(J, P, m, g):
    x = g * np.sqrt(np.clip(1 - (P @ m.T) ** 2, 0, None))
    return g * (J @ m.T) - np.log(i0e(x)) - x


def mix(a, b, p):
    p, t = np.clip(p, 0, 1 - 1e-12)[:, None], np.maximum(a, b)
    return t + np.log((1 - p) * np.exp(a - t) + p * np.exp(b - t))


def loglik(J, P, p, m, g):
    return logf(J, P, m, g) if p is None else mix(logf(J, P, m, g), logf(J, P, FLAT[None], g), p)


def grid(step=2.0, top=50.0):
    v = []
    for k in range(int(top / step) + 1):
        th = k * step * D
        n = max(1, int(round(2 * np.pi * np.sin(th) / (step * D))))
        f = np.arange(n) * 2 * np.pi / n + 0.37 * k
        v.append(np.stack([np.sin(th) * np.cos(f), np.sin(th) * np.sin(f), np.full(n, np.cos(th))], -1))
    return np.concatenate(v)


def best(J, P, p):
    M = grid(3.0)
    L = np.array([loglik(J, P, p, M, g).sum(0) for g in G])
    k = np.unravel_index(L.argmax(), L.shape)
    m = M[k[1]]
    r = minimize(lambda x: -loglik(J, P, p, unit(np.array([[x[0], x[1], 1.0]])), np.exp(x[2])).sum(),
                 [m[0] / m[2], m[1] / m[2], np.log(G[k[0]])], method="Nelder-Mead",
                 options=dict(xatol=1e-5, fatol=1e-6, maxiter=2000))
    return unit(np.array([r.x[0], r.x[1], 1.0])), np.exp(r.x[2]), -r.fun


def at(J, P, p, m0):
    return -minimize_scalar(lambda x: -loglik(J, P, p, m0[None], np.exp(x)).sum(), bounds=(0, 5), method="bounded").fun


def twin(J, P, R, m0):
    """the orbit mirrored where it was found: same speed along the plane m0, opposite speed across it"""
    t = unit(np.cross(m0, R))
    n = np.cross(R, t)
    return J - 2 * (J * t).sum(1)[:, None] * t, P - 2 * (P * n).sum(1)[:, None] * n


def swaps(S, m0, n, seed=1):
    """ln(likelihood ratio) of the best plane against m0 for the real orbits (first) and n swapped sets, and the best planes"""
    J, P, R, p = S
    M, N, rng = np.vstack([m0[None], grid()]), len(J), np.random.default_rng(seed)
    pairs = [(J, P), twin(J, P, R, m0)] + ([] if p is None or m0 is FLAT else [twin(J, P, R, FLAT)])
    T = [[loglik(a, b, p, M, g).astype("f4") for g in G] for a, b in pairs]
    ratio, planes = np.empty(n + 1), np.empty(n + 1, int)
    for b in range(0, n + 1, 2000):
        k = min(2000, n + 1 - b)
        keep = rng.random((k, N)) < 0.5
        keep[0] |= b == 0
        w = [keep, ~keep]
        if len(T) == 3:                    # resonant ones are symmetric about the flat plane, whatever m0 is
            lock = rng.random((k, N)) < p
            w = [keep, ~keep & ~lock, ~keep & lock]
        w, L = [x.astype("f4") for x in w], np.full((k, len(M)), -np.inf, "f4")
        for j in range(len(G)):
            np.maximum(L, sum(x @ t[j] for x, t in zip(w, T)), out=L)
        planes[b:b + k] = L.argmax(1)
        ratio[b:b + k] = L.max(1) - L[:, 0]
    return ratio, M[planes]


def chance(S, m0, n, seed=1):
    r = swaps(S, m0, n, seed)[0]
    return (r >= r[0] - 1e-3).sum() / (n + 1)


def along(S, free=False):
    """tilt towards the published plane, whatever the tilt across it: best, 68 percent range, 95 percent upper limit.
    free: the possibly resonant part gets its own plane and its own spread instead of the flat plane"""
    J, P, _, p = S
    T, U = np.arange(-20, 20.05, 0.5 if free else 0.1), np.arange(-20, 20.1, 1.0)

    def plane(t, u):
        return unit(FLAT + np.tan(t * D) * X + np.multiply.outer(np.tan(np.atleast_1d(u) * D), Y))
    if not free:
        L = np.array([max(loglik(J, P, p, plane(t, U), g).sum(0).max() for g in np.geomspace(3, 40, 20)) for t in T])
    else:
        def f(x, t):
            if max(abs(x[0]), abs(x[2]), abs(x[3])) > 45 or max(x[1], x[4]) > 5:
                return 1e9
            return -mix(logf(J, P, plane(t, x[0]), np.exp(x[1])), logf(J, P, plane(x[2], x[3]), np.exp(x[4])), p).sum()

        def fit(t, starts):
            return min((minimize(f, s, (t,), method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-4, maxiter=4000, maxfev=4000)) for s in starts), key=lambda r: r.fun)
        L, x = np.empty(len(T)), {}
        for order in (range(len(T)), range(len(T) - 1, -1, -1)):         # once upwards, once downwards, keep the better fit
            s = [np.array([0, 2.3, 0, 0, 2.3]), np.array([3, 2.5, -5, 3, 2.0])]
            for k in order:
                r = fit(T[k], s + ([x[k].x] if k in x else []))
                x[k] = r if k not in x or r.fun < x[k].fun else x[k]
                L[k], s = -x[k].fun, [x[k].x]
    d = 2 * (L.max() - L)
    return T[d.argmin()], T[d < 1].min(), T[d < 1].max(), T[d < 2.71].max()


def angles(m):
    return np.degrees(np.arccos(m[2])), np.degrees(np.arctan2(m[0], -m[1])) % 360


HEAD = ("%-58s   N weight  tilt (    i, node) | flat belt  chance | published   chance | towards the published plane (68%%), 95%% limit" % "")


def line(name, rows, n, **k):
    S = arrays(rows, **k)
    J, P, _, p = S
    m, _, L = best(J, P, p)
    return "%-58s %3d %6.1f  %4.1f (%5.1f, %4.0f) | %9.2f  %.4f | %9.2f  %.5f | %+5.1f (%+5.1f to %+5.1f), below %+5.1f" % (
        (name, len(rows), len(rows) if p is None else (1 - p).sum(), np.degrees(np.arccos(np.clip(m @ FLAT, -1, 1)))) + angles(m)
        + (2 * (L - at(J, P, p, FLAT)), chance(S, FLAT, n), 2 * (L - at(J, P, p, CLAIM)), chance(S, CLAIM, n)) + along(S))


def other_plane(name, rows, m0, n):
    S = arrays(rows)
    return "%s: 2 dlnL %.2f, chance %.5f" % (name, 2 * (best(*S[:2], S[3])[2] - at(*S[:2], S[3], m0)), chance(S, m0, n))


def limit(name, rows, **k):
    return "%s: %+.1f (%+.1f to %+.1f), below %.1f" % ((name,) + along(arrays(rows, k.pop("when", None), k.pop("weights", True)), **k))


def false_tilt(name, rows, n, **k):
    """what the fit finds when the belt is flat: twins swapped about the flat plane, same dates, places and inclinations"""
    S = arrays(rows, **k)
    r, m = swaps(S, FLAT, n)
    x, y = np.degrees(np.arctan2(m @ X, m @ FLAT)), np.degrees(np.arctan2(m @ Y, m @ FLAT))
    return ("%s: flat belts look tilted by %+.1f +- %.1f towards the published plane, %+.1f +- %.1f across; beyond 2.74 sigma in %.3f; as strong as the real one in %.3f"
            % (name, x[1:].mean(), x[1:].std(), y[1:].mean(), y[1:].std(), (2 * r[1:] >= 2.74 ** 2).mean(), (r[1:] >= r[0] - 1e-3).mean()))


def moved(rows):
    a = np.array([np.degrees(np.arccos(np.clip(place(r, r["found_jd"]) @ place(r, MAY2025), -1, 1))) for r in rows])
    y = np.array([(MAY2025 - r["found_jd"]) / 365.25 for r in rows])
    P = np.array([place(r, r["found_jd"]) for r in rows])
    lat, lon = np.degrees(np.arcsin(P @ FLAT)), np.arctan2(P[:, 1], P[:, 0])
    c = np.linalg.lstsq(np.stack([np.ones(len(P)), np.cos(lon), np.sin(lon)], 1), lat, rcond=None)[0]
    return ("the 46 between discovery and May 2025: %.0f years (median), %.0f degrees on the sky (median), up to %.0f\n"
            "the 46 were found lopsidedly: distance from the plane %+.0f degrees, plus %.0f degrees north towards longitude %.0f and as much south on the other side"
            % (np.median(y), np.median(a), a.max(), c[0], np.hypot(c[1], c[2]), np.degrees(np.arctan2(c[2], c[1])) % 360))


def two_planes(name, A, B, n, **k):
    """do two groups share one plane?  swaps about the flat plane"""
    s, M, out = [arrays(A, weights=False, **k), arrays(B, **k)], np.vstack([FLAT[None], grid()]), []
    rng = np.random.default_rng(3)
    for J, P, R, p in s:
        K, Q = twin(J, P, R, FLAT)
        w = (rng.random((n + 1, len(J))) < 0.5).astype("f4")
        w[0] = 1
        out.append(np.max([w @ loglik(J, P, p, M, g).astype("f4") + (1 - w) @ loglik(K, Q, p, M, g).astype("f4") for g in G], 0))
    t = out[0].max(1) + out[1].max(1) - (out[0] + out[1]).max(1)
    return "%s: 2 dlnL for two planes instead of one %.2f, chance %.3f" % (name, 2 * t[0], (t >= t[0] - 1e-3).mean())


def fixed_plane(name, rows, m1, n=20000, seed=4):
    """ADDENDUM-2: do other objects prefer the plane m1 to the flat belt?  one-sided mirror test"""
    J, P, R, p = arrays(rows)
    K, M, g = twin(J, P, R, FLAT)[0], np.stack([FLAT, m1]), np.geomspace(1.5, 60, 40)
    a, b = [loglik(J, P, p, M, x) for x in g], [loglik(K, P, p, M, x) for x in g]

    def stat(k):
        z = np.array([k @ x + (1 - k) @ y for x, y in zip(a, b)]).max(0)
        return z[:, 1] - z[:, 0]
    t0 = stat(np.ones((1, len(J))))[0]
    t = stat((np.random.default_rng(seed).random((n, len(J))) < 0.5) * 1.0)
    return "%s: %d objects, 2 ln(likelihood ratio) %+.2f, chance %.3f" % (name, len(J), 2 * t0, (t >= t0 - 1e-9).mean())


def rule(name, rows, A, truth, n, seed=5):
    """the decision rule of PLAN.md applied to drawn belts: real places and resonant shares, mean plane as given"""
    J, P, _, p = arrays(rows)
    M, g, rng, res = np.vstack([FLAT[None], CLAIM[None], grid(2.5, 40)]), np.geomspace(3, 40, 10), np.random.default_rng(seed), []
    a = arrays(A, MAY2025, False)
    L = np.max([logf(*a[:2], M, x).sum(0) for x in G], 0)
    near, spread = 2 * (best(*a[:2], None)[2] - L) < 4, best(J, P, p)[1]        # the paper's 2 sigma region
    for _ in range(n):
        m = np.where((rng.random(len(J)) < p)[:, None], FLAT, truth)
        north = m - (m * P).sum(1)[:, None] * P
        s = np.sqrt((north ** 2).sum(1))
        u, f = north / s[:, None], rng.vonmises(0, spread * s)
        L = np.max([loglik(np.cos(f)[:, None] * u + np.sin(f)[:, None] * np.cross(P, u), P, p, M, x).sum(0) for x in g], 0)
        flat, claim = np.exp(L[:2] - L.max())           # chance levels for two free angles
        res.append("not confirmed" if claim < 0.0027 and flat > 0.05 else "confirmed" if flat < 0.01 and near[L.argmax()] else "undecided")
    return "%s: " % name + ", ".join("%s %.0f%%" % (k, 100 * res.count(k) / n) for k in ("not confirmed", "confirmed", "undecided"))


def older_method(name, rows, weights, seed=8, n=300):
    """plane of symmetry of the motions on the sky (Brown and Pan 2004, Volk and Malhotra 2017), errors by resampling"""
    J, P, _, p = arrays(rows)
    w, v, M, rng = 1 - p if weights else np.ones(len(J)), np.cross(J, P), grid(1.0, 40.0), np.random.default_rng(seed)

    def f(k):
        return M[(w[k, None] * np.abs(v[k] @ M.T)).sum(0).argmin()]
    m, b = f(np.arange(len(J))), np.array([f(rng.integers(0, len(J), len(J))) for _ in range(n)])
    c = np.linalg.inv(np.cov(b[:, :2].T))
    return "%s: tilt %.1f deg, chance if flat %.3f, chance if tilted as published %.2g" % (
        (name, np.degrees(np.arccos(m @ FLAT))) + tuple(np.exp(-(m - x)[:2] @ c @ (m - x)[:2] / 2) for x in (FLAT, CLAIM)))


def climbing(name, rows):
    """who moves north and who moves south, against the longitude at discovery counted from the published node"""
    J, P, _, _ = arrays(rows)
    up = (J * np.cross(FLAT, P)).sum(1) < 0
    x = (np.degrees(np.arctan2(P[:, 1], P[:, 0])) - 120) % 360
    c = np.cos(np.radians(x))
    k = np.abs(c) > 0.5
    b = [(q, up[s].sum(), s.sum()) for q in range(0, 360, 60) for s in [np.abs((x - q + 180) % 360 - 180) < 30]]
    return ("%s: %d of %d objects near the published nodes move the way the tilt wants; climbing by longitude from the node: %s"
            % (name, (up == (c > 0))[k].sum(), k.sum(), ", ".join("%d: %d/%d" % z for z in b)))


def random_picks(name, pool, when, k=46, n=1000, seed=8):
    """how often do k objects picked at random show a tilt as strong as the published pick?"""
    J, P, _, _ = arrays(pool, when, False)
    a, rng, M = np.array([r["group"] == "A" for r in pool]), np.random.default_rng(seed), np.vstack([FLAT[None], grid(2.5, 45)])
    L = np.array([logf(J, P, M, g) for g in np.geomspace(2.5, 40, 10)])

    def s(i):
        z = L[:, i].sum(1).max(0)
        return 2 * (z.max() - z[0])
    d = s(np.flatnonzero(a))
    return "random picks of 46, %s: published pick 2 dlnL %.2f, matched or beaten by a share of %.3f" % (
        name, d, np.mean([s(rng.choice(len(pool), k, replace=False)) >= d for _ in range(n)]))


def job(j):
    return j[0](*j[1], **j[2])


def main():
    here, n, T = os.path.dirname(os.path.abspath(__file__)), 2000 if "--quick" in sys.argv else 20000, []

    def add(f, *a, **k):
        T.append((f, a, k))

    def pick(rows, pole_err=1, inside=0.9):
        return [r for r in rows if r["pole_err_deg"] < pole_err and r["share_inside"] >= inside]
    everyone = read(os.path.join(here, "catalog.csv"))
    A, B, C, X_, N = [[r for r in everyone if r["group"] == g] for g in "ABCDN"]
    allB, allC, B, C, X_ = B, C, pick(B), pick(C), pick(X_)
    out, S = B + C, A + B + C
    less = [r for r in allB + allC if r not in out]
    strict = [r for r in S if r["resonant_share"] == 0]
    may, later, plain = dict(when=MAY2025, weights=False), dict(when=MAY2025), dict(weights=False)
    add(str, "80 to 400 au, kept in 2025: %d | known then, left out: %d | entered later: %d | archive objects: %d | control at 50 to 80 au: %d"
        % (len(A), len(B), len(C), len(X_), len(N)))
    add(str, "chance = share of mirror-swapped belts that differ as much from a flat belt (or from the published plane); sigma in the paper = square root of 2 dlnL")
    add(str, "\n" + HEAD)
    add(line, "the published 46, places of May 2025 (the paper's way)", A, n, **may)
    add(line, "the published 46, where they were found", A, n, **plain)
    add(str, "MAIN TEST")
    add(line, "all others (left out + entered later)", out, 5 * n)       # more swaps only sharpen the number
    add(str, "SECONDARY")
    for name, rows, k in (("left out in 2025", B, {}), ("entered later", C, {}), ("everything", S, {}),
                          ("everything, not sorted, places of May 2025", S, may), ("everything, places of May 2025", S, later),
                          ("everything, places of 25 December 2026", S, dict(when=TODAY)),
                          ("all others, places of May 2025", out, later), ("all others, not sorted", out, plain),
                          ("all others, 80 to 200 au", [r for r in out if r["a_au"] < 200], {}), ("all others, 200 to 400 au", [r for r in out if r["a_au"] > 200], {}),
                          ("everything, 80 to 200 au", [r for r in S if r["a_au"] < 200], {}), ("everything, 200 to 400 au", [r for r in S if r["a_au"] > 200], {}),
                          ("control: 50 to 80 au, not sorted", N, plain), ("group D", X_, {}), ("all others and group D", out + X_, {}),
                          ("all others, less certain orbits, group D", out + less + X_, {}), ("everything, less certain orbits, group D", S + less + X_, {})):
        add(line, name, rows, n, **k)
    add(str, "THE PAPER'S RULE TODAY (no resonant clone among 91): %d of the 46 and %d others" % (sum(r["group"] == "A" for r in strict), sum(r["group"] != "A" for r in strict)))
    add(line, "places of May 2025", strict, n, **may)
    add(line, "where they were found", strict, n, **plain)
    add(str, "THE PAPER'S WAY, known in May 2025: the 46 and the left-out objects with at most k of 91 clones resonant")
    for k in (0, 3, 9, 18, 27, 45, 91):
        add(line, "k = %d" % k, A + [r for r in B if round(r["resonant_share"] * 91) <= k], n // 4, **may)
    for title, pool in (("ALL OTHERS", out), ("LEFT OUT IN 2025", B)):
        add(str, title + ", at most k of 91 clones resonant, no weights")
        for k in (0, 3, 9, 18, 27, 45, 91):
            add(line, "k = %d" % k, [r for r in pool if round(r["resonant_share"] * 91) <= k], n // 4, **plain)
    add(str, "ALL OTHERS, other limits on the orbits")
    for a, b in ((0.5, 0.9), (0.5, 0.95), (1, 0.5), (1, 0.95), (3, 0.9), (3, 0.5)):
        add(line, "pole error below %g deg, %g%% of clones inside" % (a, 100 * b), pick(allB + allC, a, b), n // 4)
    add(line, "JPL orbits only", [r for r in out if r["orbit_from"] == "JPL"], n // 4)
    add(line, "JPL orbit code 6 or better (the paper's limit)", [r for r in out if r["condition_code"] != "" and r["condition_code"] <= 6], n // 4)
    add(line, "observed for over a year", [r for r in out if r["arc_days"] > 365], n // 4)
    add(str, "ALL OTHERS, without the finds of one observatory")
    for code, k in collections.Counter(r["station"] for r in out).most_common():
        if code and k > 6:
            add(line, "without %s (%d objects)" % (code, k), [r for r in out if r["station"] != code], n // 4)

    add(str, "\nThe place of a later date makes a flat belt look tilted")
    add(moved, A)
    for name, rows, k in (("the 46, places of May 2025", A, may), ("the 46, where found", A, plain), ("the paper's rule today, places of May 2025", strict, may),
                          ("the paper's rule today, where found", strict, plain), ("everything, places of May 2025", S, later)):
        add(false_tilt, name, rows, n, **k)
    add(str, "\nHow large can a tilt towards the published plane (13.5 degrees) be?  Best value (68%), 95% limit")
    for name, rows, k in (("all others", out, {}), ("everything", S, {})):
        add(limit, name + ", resonant part flat", rows, **k)
        add(limit, name + ", resonant part with its own plane", rows, free=True, **k)
        for c in (9, 18):
            add(limit, "%s, at most %d of 91 clones resonant" % (name, c), [r for r in rows if r["group"] == "A" or round(r["resonant_share"] * 91) <= c], weights=False)
    add(other_plane, "all others against the plane drawn in the paper's figure 2 (i 13.0, node 117)", out, FIGURE, n)
    add(two_planes, "do the 46 and the others share one plane?  places of May 2025", A, out, n, when=MAY2025)
    add(two_planes, "do the 46 and the others share one plane?  where found", A, out, n)
    add(str, "\nWhat the rule of PLAN.md says about drawn belts (real places, real resonant shares)")
    add(rule, "belt flat", out, A, FLAT, n // 20)
    add(rule, "belt tilted as published", out, A, CLAIM, n // 20)
    add(str, "\nIs the weak lean the other way real?  Fixed plane (i 5.4, node 233.6) against a flat belt")
    add(fixed_plane, "group D", X_, LEAN)
    add(fixed_plane, "less certain orbits", less, LEAN)
    add(fixed_plane, "both", X_ + less, LEAN)
    add(str, "\nOlder method (motions on the sky)")
    for name, rows, w in (("the published 46", A, False), ("all others", out, True), ("everything", S, True)):
        add(older_method, name, rows, w)
    add(str, "")
    add(climbing, "the published 46", A)
    add(climbing, "all others", out)
    add(random_picks, "known in May 2025", A + B, MAY2025)
    add(random_picks, "everything", S, None)
    with mp.Pool() as pool:
        for text in pool.imap(job, T):
            print(text, flush=True)


if __name__ == "__main__":
    main()
