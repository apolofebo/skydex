#!/usr/bin/env python3
"""Are the 161 "unbound" Gaia DR4 stars of Fu et al. (2026, arXiv:2612.25759) really escaping?

Needs numpy, scipy and galpy. Run from anywhere: python3 reproduce.py   (about one minute)
Inputs next to this file:
  published_161.csv  the authors' own table (from the source files of arXiv:2612.25759)
  parent_1/2.csv     Gaia DR4 stars with |v_los| > 300 km/s in the Galactic frame, or nominal speed > 430 km/s,
                     that pass our quality cuts (see README.md for the query)
  sigma.csv          parallax error against G magnitude for ordinary DR4 stars with velocities
Outputs: results.json, stars_161.csv
"""
import csv, json, os, warnings
import numpy as np
from scipy import stats
from scipy.interpolate import RegularGridInterpolator
warnings.filterwarnings("ignore")
from galpy.orbit import Orbit
from galpy.potential import MWPotential2014, evaluatePotentials
from galpy.potential.mwpotentials import McMillan17

HERE = os.path.dirname(os.path.abspath(__file__))
K = 4.740470463                                   # km/s per (mas/yr kpc)
R0, Z0 = 8.178, 0.0208                            # kpc
VSUN = np.array([11.1, 248.5, 8.0])               # km/s; Sun at x = -R0, moving towards +y
RNG = np.random.default_rng(20261224)


# ---------- geometry ----------
def galactic(ra, dec, pmra, pmdec):
    a, d = np.radians(ra), np.radians(dec)
    ag, dg, ln = np.radians(192.85948), np.radians(27.12825), np.radians(122.93192)
    sb = np.sin(dg) * np.sin(d) + np.cos(dg) * np.cos(d) * np.cos(a - ag)
    b = np.arcsin(sb)
    l = ln - np.arctan2(np.cos(d) * np.sin(a - ag), np.sin(d) * np.cos(dg) - np.cos(d) * np.sin(dg) * np.cos(a - ag))
    c1 = np.sin(dg) * np.cos(d) - np.cos(dg) * np.sin(d) * np.cos(a - ag)
    c2 = np.cos(dg) * np.sin(a - ag)
    c = np.hypot(c1, c2)
    return l, b, (c1 * pmra + c2 * pmdec) / c, (-c2 * pmra + c1 * pmdec) / c


class Sky:
    """Fixed observables of a set of stars; position and velocity follow from an assumed distance."""
    def __init__(s, ra, dec, pmra, pmdec, rv):
        l, b, ml, mb = galactic(ra, dec, pmra, pmdec)
        s.r = np.array([np.cos(b) * np.cos(l), np.cos(b) * np.sin(l), np.sin(b)])
        p = np.array([-np.sin(l), np.cos(l), 0 * l])
        q = np.array([-np.sin(b) * np.cos(l), -np.sin(b) * np.sin(l), np.cos(b)])
        s.t = K * (ml * p + mb * q)
        s.v0 = rv * s.r + VSUN[:, None]
        s.los = (s.v0 * s.r).sum(0)               # line-of-sight speed, Galactic frame: no distance in it

    def at(s, d):
        x = d * s.r + np.array([-R0, 0, Z0])[:, None]
        return x, s.v0 + d * s.t


def speed(v):
    return np.sqrt((v ** 2).sum(0))


def radial(x, v):
    return (x * v).sum(0) / speed(x)


# ---------- escape speed ----------
def table(pot, ro, vo):
    R = np.concatenate([[1e-3], np.geomspace(.05, 400, 70)])
    z = np.concatenate([[0], np.geomspace(.05, 400, 60)])
    inf = evaluatePotentials(pot, 1e6, 0, use_physical=False)
    T = [[vo * np.sqrt(2 * (inf - evaluatePotentials(pot, a / ro, b / ro, use_physical=False))) for b in z] for a in R]
    f = RegularGridInterpolator((np.log(R + .05), np.log(z + .05)), np.array(T), bounds_error=False, fill_value=None)
    return lambda x: f((np.log(np.hypot(x[0], x[1]) + .05), np.log(np.abs(x[2]) + .05)))


VESC = {"MWPotential2014": table(MWPotential2014, 8., 220.), "McMillan17": table(McMillan17, 8.21, 233.1)}
LIGHT = VESC["MWPotential2014"]                   # the potential used in the paper


def read(name):
    with open(os.path.join(HERE, name)) as f:
        rows = list(csv.DictReader(f))
    return {k: np.array([r[k] for r in rows]) for k in rows[0]}


def num(t, k):
    return t[k].astype(float)


# ---------- 1. the published stars ----------
def published():
    t = read("published_161.csv")
    s = Sky(*[num(t, k) for k in ("ra", "dec", "pmra", "pmdec", "radial_velocity")])
    px = num(t, "parallax_corrected")
    sig = np.hypot(1.2 * num(t, "parallax_error"), .01)          # the paper's error model
    x, v = s.at(1 / px)
    V, vr, u = speed(v), radial(x, v), np.abs(s.los) / speed(v)
    n = len(px)
    inward = np.zeros(n)
    for _ in range(2000):
        p = px + sig * RNG.normal(size=n)
        p = np.where(p < .01, px, p)
        inward += radial(*s.at(1 / p)) < 0
    inward /= 2000
    grid = np.linspace(0, 6, 601)
    need = {}
    for nm, ve in VESC.items():
        out = np.full(n, np.nan)
        for g in grid[::-1]:
            X, W = s.at(1 / (px + g * sig))
            out = np.where(speed(W) < ve(X), g, out)
        need[nm] = out                                           # smallest shift that makes the star bound
    out = dict(stars=n, median_speed_difference_from_paper=round(float(np.median(V - num(t, "vGC50"))), 1),
               inward=int((vr < 0).sum()), outward=int((vr > 0).sum()),
               inward_95pct_sure=int((inward > .95).sum()), outward_95pct_sure=int((inward < .05).sum()),
               los_share_above_0p5=int((u > .5).sum()), los_share_above_0p7=int((u > .7).sum()),
               max_los_speed=round(float(np.abs(s.los).max()), 0),
               shift_to_bound_sigma={k: dict(median=round(float(np.median(a)), 2), max=round(float(a.max()), 2),
                                             above_1=int((a > 1).sum()), above_2=int((a > 2).sum()),
                                             already_bound=int((a == 0).sum())) for k, a in need.items()})
    with open(os.path.join(HERE, "stars_161.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow("source_id speed_kms escape_speed_mw14 radial_speed_kms p_inward los_speed_kms los_share sigma_to_bound_mw14 sigma_to_bound_mcm17 r_kpc".split())
        for i in np.argsort(-V):
            w.writerow([t["source_id"][i], f"{V[i]:.0f}", f"{LIGHT(x)[i]:.0f}", f"{vr[i]:.0f}", f"{inward[i]:.3f}", f"{s.los[i]:.0f}",
                        f"{u[i]:.3f}", f"{need['MWPotential2014'][i]:.2f}", f"{need['McMillan17'][i]:.2f}", f"{speed(x)[i]:.2f}"])
    return out, speed(x), u


# ---------- 2. stars that really escape ----------
def escapers(kind, r_obs, n=20000, tmax=60., scale=2.6, kick=(350, 900)):
    """Launch at a steady rate for tmax Myr, keep the unbound ones, look at them from the Sun today."""
    if kind == "galactic centre":
        x = RNG.normal(size=(3, n)); x *= .05 / speed(x)
        v = RNG.uniform(850, 1200, n) * x / speed(x)
    else:
        R, f = RNG.gamma(2, scale, n), RNG.uniform(0, 2 * np.pi, n)
        x = np.array([R * np.cos(f), R * np.sin(f), RNG.normal(0, .1, n)])
        k = RNG.normal(size=(3, n)); k /= speed(k)
        v = k * RNG.uniform(*kick, n) + 220 * np.array([np.sin(f), -np.cos(f), 0 * f])
    ok = speed(v) > LIGHT(x)
    x, v = x[:, ok], v[:, ok]
    R = np.hypot(x[0], x[1])
    o = Orbit(np.array([R / 8, (x[0] * v[0] + x[1] * v[1]) / R / 220, (x[0] * v[1] - x[1] * v[0]) / R / 220,
                        x[2] / 8, v[2] / 220, np.arctan2(x[1], x[0])]).T)
    T = np.linspace(0, tmax, 241) / (8 / 220 * 977.8)
    o.integrate(T, MWPotential2014, method="dop853_c", progressbar=False)
    i, j = np.arange(len(R)), RNG.integers(0, 241, len(R))
    pick = lambda g, s: np.asarray(g(T))[i, j] * s
    x = np.array([pick(o.x, 8), pick(o.y, 8), pick(o.z, 8)])
    v = np.array([pick(o.vx, 220), pick(o.vy, 220), pick(o.vz, 220)])
    h = x - np.array([-R0, 0, Z0])[:, None]
    d, r = speed(h), speed(x)
    share, vr = np.abs((h * v).sum(0) / d) / speed(v), radial(x, v)
    edges = np.arange(0, 17, 2)                                  # weight to the published stars' distances from the centre
    m = (d > 3) & (d < 13) & (r < 16)
    b = (r[m] / 2).astype(int)
    w = (np.histogram(r_obs, edges)[0] / np.maximum(np.histogram(r[m], edges)[0], 1))[b]
    w = w / w.sum()
    return dict(simulated=int(m.sum()), inward=round(float(w[vr[m] < 0].sum()), 3), los_share_above_0p5=round(float(w[share[m] > .5].sum()), 3))


# ---------- 3. bound stars with ordinary distance errors ----------
RB, GB = np.array([0, 3, 5, 7, 9, 12, 16, 25, 1e4]), np.array([0, 13, 14, 14.7, 30])


def cell(r, g):
    return (np.searchsorted(RB, r) - 1) * 4 + np.searchsorted(GB, g) - 1


def bound_model(sg, H, s1, s2, k, infl, n=3000000):
    """Giants of a stellar halo, none faster than escape: f = Gaussian x (1 - v^2/vesc^2)^k."""
    r = np.exp(RNG.uniform(np.log(.8), np.log(60), n))
    w = r ** .3 * np.where(r > 25, (r / 25) ** -1.5, 1)          # density r^-2.7, sampled in log r
    u = RNG.normal(size=(3, n)); u /= speed(u)
    x = r * u * np.array([[1], [1], [.7]])
    M = RNG.uniform(-2.7, 5, n)                                  # luminosity function of a giant branch with a clump
    w *= 10 ** (.32 * M) * np.where(M > 3, 2.5, 1) * (1 + 3 * np.exp(-.5 * ((M - .5) / .15) ** 2))
    h = x - np.array([-R0, 0, Z0])[:, None]
    d = speed(h); lh = h / d; sb = np.abs(lh[2])
    G = M + 5 * np.log10(d * 100) + .12 / np.maximum(sb, .12) * np.minimum(1, d / 2)
    ok = (G > 9) & (G < 16) & (sb > np.sin(np.radians(5))) & (RNG.random(n) < np.interp(G, [14.9, 15.6], [1, 0]))
    x, w, G, d, lh = x[:, ok], w[ok], G[ok], d[ok], lh[:, ok]
    m = len(d); rh = x / speed(x)
    ph = np.array([-rh[1], rh[0], 0 * rh[0]]); ph /= speed(ph)
    th = np.cross(ph.T, rh.T).T
    S = np.where(RNG.random(m)[None] < .5, np.array(s1)[:, None], np.array(s2)[:, None])
    ve = LIGHT(x); v = np.zeros((3, m)); todo = np.arange(m)
    while len(todo):
        g = RNG.normal(size=(3, len(todo))) * S[:, todo]
        v[:, todo] = g[0] * rh[:, todo] + g[1] * th[:, todo] + g[2] * ph[:, todo]
        todo = todo[speed(v[:, todo]) >= ve[todo]]
    w = w * (1 - (speed(v) / ve) ** 2) ** k
    e = sg[1][np.clip(np.searchsorted(sg[0], G) + RNG.integers(-20, 21, m), 0, len(sg[0]) - 1)]
    px = 1 / d + RNG.normal(size=m) * np.hypot(infl * e, .01)    # what Gaia would measure
    good = px > 5 * e
    x, w, G, d, lh, v, px, los = x[:, good], w[good], G[good], d[good], lh[:, good], v[:, good], px[good], (v * lh).sum(0)[good]
    hel = v - VSUN[:, None]; hr = (hel * lh).sum(0); D = 1 / px
    X = np.array([-R0, 0, Z0])[:, None] + D * lh
    W = VSUN[:, None] + hr * lh + (hel - hr * lh) * D / d        # speed inferred with the wrong distance
    b = cell(speed(X), G); f = np.abs(los) > 300
    have = np.bincount(b[f], w[f], minlength=32)
    full = np.bincount(b[f], minlength=32) >= 20               # skip cells the model hardly fills
    w = w * np.where(full, H / np.maximum(have, 1e-99), 0)[b]    # match the real |v_los| > 300 stars
    un = speed(W) > LIGHT(X); s = lambda q: float(w[q].sum())
    N = s(un)
    return dict(tail=[round(s(np.abs(los) > a)) for a in (300, 350, 400, 450)], false_escapers=round(N),
                inward=round(s(un & (radial(X, W) < 0)) / N, 2), los_share_above_0p5=round(s(un & (np.abs(los) / speed(W) > .5)) / N, 3),
                true_over_used_distance=round(float(np.average((d / D)[un], weights=w[un])), 2),
                true_speed=round(float(np.average(speed(v)[un], weights=w[un]))), effective_sample=round(N ** 2 / float((w[un] ** 2).sum())))


def main():
    res = {}
    res["published"], r_obs, _ = published()
    n = res["published"]["stars"]
    res["escapers"] = {"galactic centre": escapers("galactic centre", r_obs), "disc": escapers("disc", r_obs),
                       "disc, compact": escapers("disc", r_obs, scale=1.5), "disc, wide": escapers("disc", r_obs, scale=4.),
                       "disc, slow kicks": escapers("disc", r_obs, kick=(300, 600)), "disc, last 30 Myr": escapers("disc", r_obs, tmax=30.)}
    lo = min([.5] + [e["los_share_above_0p5"] for e in res["escapers"].values()])   # .5 = any random direction
    k = res["published"]["los_share_above_0p5"]
    top = stats.chi2.ppf(.95, 2 * (k + 1)) / 2                   # Poisson 95% limit, treating every such star as genuine
    res["limit"] = dict(lowest_expected_share=lo, max_genuine_95pct=int(np.floor(top / lo)), of=n)

    a, b = read("parent_1.csv"), read("parent_2.csv")
    p = {c: np.concatenate([a[c], b[c]]) for c in a}
    s = Sky(*[num(p, c) for c in ("ra", "dec", "pmra", "pmdec", "radial_velocity")])
    px, G = num(p, "parallax_corrected"), num(p, "g")
    x, v = s.at(1 / px); V, vr, u = speed(v), radial(x, v), np.abs(s.los) / speed(v)
    un, fast = V > LIGHT(x), np.abs(s.los) > 300
    c = (px > 20 * num(p, "parallax_error")) & (V > 430) & ~un   # fast stars with good distances: the control
    res["same_rules_on_dr4"] = dict(tail=[int((np.abs(s.los) > a).sum()) for a in (300, 350, 400, 450)], escapers=int(un.sum()),
                                    inward=round(float((vr[un] < 0).mean()), 2), los_share_above_0p5=round(float((u[un] > .5).mean()), 3))
    res["control_good_distances"] = dict(stars=int(c.sum()), inward=round(float((vr[c] < 0).mean()), 2), los_share_above_0p5=round(float((u[c] > .5).mean()), 3))
    H = np.bincount(cell(speed(x)[fast], G[fast]), minlength=32).astype(float)
    t = read("sigma.csv"); sg = (num(t, "g"), num(t, "parallax_error"))
    A, B = ((175, 80, 80), (130, 130, 130)), ((200, 90, 90), (150, 150, 150))
    res["bound_model"] = {f"{nm}, k={k}, errors x{i}": bound_model(sg, H, *q, k, i)
                          for nm, q in (("cooler halo", A), ("hotter halo", B)) for k in (2, 3) for i in (1.0, 1.1)}
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
