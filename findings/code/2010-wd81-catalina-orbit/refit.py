#!/usr/bin/env python3
"""2010 WD81: orbit with and without the eight Catalina (G96) positions, and H_V from Pan-STARRS1.

usage: python3 refit.py [path/to/de440s.bsp]
Needs numpy, scipy, astropy, skyfield, rebound and JPL's de440s.bsp. Writes results.json beside this script.
"""
import csv, json, sys
from pathlib import Path
import numpy as np
import rebound
from astropy.time import Time
from scipy.optimize import least_squares
from skyfield.api import load, wgs84
from skyfield.jpllib import SpiceKernel

HERE = Path(__file__).resolve().parent
eph = SpiceKernel(sys.argv[1] if len(sys.argv) > 1 else "de440s.bsp")
ts = load.timescale(builtin=True)
T0, T1 = 2460000.5, 2461200.5                 # element epochs (TDB): Han et al. table; MPC and JPL
GM, C = 0.01720209895 ** 2, 173.1446326846693
eps = np.radians(84381.448 / 3600)
R = np.array([[1, 0, 0], [0, np.cos(eps), np.sin(eps)], [0, -np.sin(eps), np.cos(eps)]])
BODIES = ["sun", "mercury", "venus", "earth barycenter", "mars barycenter", "jupiter barycenter",
          "saturn barycenter", "uranus barycenter", "neptune barycenter"]
MASS = [1, 1/6023600, 1/408523.7, 1/328900.56, 1/3098708, 1/1047.3486, 1/3497.898, 1/22902.98, 1/19412.24]
SITES = {"F51": (20.7072, -156.2560, 3055), "950": (28.7603, -17.8816, 2340), "204": (45.868, 8.771, 1230),
         "G96": (32.443, -110.789, 2791)}

def observation(stn, obstime, ra, dec, er, ed, pos=None):
    t = ts.from_astropy(Time(obstime.rstrip("Z"), scale="utc"))
    if pos:
        o = eph["earth"].at(t).position.au + np.array(pos, float) / 149597870.7
    else:
        lat, lon, h = SITES[stn]
        o = (eph["earth"] + wgs84.latlon(lat, lon, h)).at(t).position.au
    return dict(stn=stn, date=obstime[:10], t=float(t.tdb), o=o, ra=float(ra), dec=float(dec), er=float(er), ed=float(ed))

published, mags = [], []
for r in csv.DictReader(open(HERE / "mpc_published_2026-12-24.csv")):
    published.append(observation(r["stn"], r["obstime"], r["ra"], r["dec"], r["rmsra"], r["rmsdec"],
                                 [r["pos1"], r["pos2"], r["pos3"]] if r["pos1"] else None))
    mags.append((r["band"], r["mag"]))
catalina = []
for line in open(HERE / "2010WD81_CSS_G96_MPC.psv"):
    c = [x.strip() for x in line.split("|")]
    if c[0] == "2010 WD81":
        catalina.append(observation(c[2], c[3], c[4], c[5], c[6], c[7]))

INIT = []
for b in BODIES:
    p = eph[b].at(ts.tdb_jd(T0)); INIT.append((p.position.au, p.velocity.au_per_d))

def positions(par, times):
    """Barycentric equatorial positions (and full simulation states) at TDB times."""
    out = {}
    for group in (sorted(t for t in times if t >= T0), sorted((t for t in times if t < T0), reverse=True)):
        sim = rebound.Simulation(); sim.G = GM
        for m, (p, v) in zip(MASS, INIT): sim.add(m=m, x=p[0], y=p[1], z=p[2], vx=v[0], vy=v[1], vz=v[2])
        sim.N_active = len(BODIES)
        sim.add(m=0, x=par[0], y=par[1], z=par[2], vx=par[3] / 1e3, vy=par[4] / 1e3, vz=par[5] / 1e3)
        for t in group:
            if t < T0: sim.dt = -abs(sim.dt)
            sim.integrate(t - T0)
            q, s = sim.particles[len(BODIES)], sim.particles[0]
            out[t] = (np.array(q.xyz), np.array(q.vxyz), np.array(s.xyz), np.array(s.vxyz))
    return out

def predict(par, obs):
    te = [o["t"] - 0.33 for o in obs]
    for _ in range(2):
        p = positions(par, sorted(set(te)))
        d = [p[t][0] - o["o"] for t, o in zip(te, obs)]
        te = [o["t"] - np.linalg.norm(v) / C for o, v in zip(obs, d)]
    return np.array([[np.degrees(np.arctan2(v[1], v[0])) % 360, np.degrees(np.arcsin(v[2] / np.linalg.norm(v)))] for v in d])

def omc(par, obs):
    m = predict(par, obs); a = np.array([[o["ra"], o["dec"]] for o in obs])
    r = (a - m) * 3600; r[:, 0] *= np.cos(np.radians(a[:, 1])); return r

def sigma(obs): return np.array([[o["er"], o["ed"]] for o in obs])
STEP = np.array([1e-3, 1e-3, 1e-3, 1e-4, 1e-4, 1e-4])
def jac(f, par): return np.array([(f(par + s * u) - f(par - s * u)) / (2 * s) for s, u in zip(STEP, np.eye(6))]).T

def kepler(p, v, mu):
    p, v = R @ p, R @ v
    r = np.linalg.norm(p); h = np.cross(p, v); n = np.array([-h[1], h[0], 0]); ev = np.cross(v, h) / mu - p / r
    e = np.linalg.norm(ev); a = 1 / (2 / r - v @ v / mu); E = np.arctan2(p @ v / np.sqrt(mu * a), 1 - r / a)
    w = np.arctan2(np.cross(n, ev) @ h / np.linalg.norm(h), n @ ev)
    return np.array([a, e, np.degrees(np.arccos(h[2] / np.linalg.norm(h))), np.degrees(np.arctan2(h[0], -h[1])) % 360,
                     np.degrees(w) % 360, np.degrees(E - e * np.sin(E)) % 360, a * (1 - e)])

def bary(par): return kepler(par[:3], par[3:] / 1e3, GM * sum(MASS))
def helio(par):
    p, v, s, sv = positions(par, [T1])[T1]; return kepler(p - s, v - sv, GM)

NAMES = ["a", "e", "i", "node", "peri", "M", "q"]
def fit(obs, x0):
    f = lambda x: (omc(x, obs) / sigma(obs)).ravel()
    s = least_squares(f, x0, jac=lambda x: jac(f, x), x_scale="jac")
    J = jac(f, s.x); chi = 2 * s.cost / (len(s.fun) - 6); cov = np.linalg.inv(J.T @ J) * max(1, chi)
    res = dict(n=len(obs), chi2_dof=round(chi, 3))
    for lab, g in (("barycentric_JD2460000.5", bary), ("heliocentric_JD2461200.5", helio)):
        G = jac(g, s.x); err = np.sqrt(np.diag(G @ cov @ G.T))
        res[lab] = {k: [round(float(a), 6), round(float(b), 6)] for k, a, b in zip(NAMES, g(s.x), err)}
    return s.x, cov, res

def start():
    a, e, i, O, w, M = 62.638, 0.45096, *np.radians([16.40042, 332.2534, 215.815, 307.620])
    E = M
    for _ in range(60): E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    n = np.sqrt(GM * sum(MASS) / a ** 3); k = np.sqrt(1 - e * e)
    P = np.array([a * (np.cos(E) - e), a * k * np.sin(E), 0]); V = np.array([-np.sin(E), k * np.cos(E), 0]) * a * n / (1 - e * np.cos(E))
    rz = lambda t: np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])
    Q = R.T @ rz(O) @ np.array([[1, 0, 0], [0, np.cos(i), -np.sin(i)], [0, np.sin(i), np.cos(i)]]) @ rz(w)
    return np.concatenate([Q @ P, Q @ V * 1e3])

x0, out = start(), {}
old = [o for o in published if o["stn"] != "204"]
fits = {}
for name, obs in (("published", published), ("published_plus_catalina", published + catalina),
                  ("without_204", old), ("without_204_plus_catalina", old + catalina)):
    fits[name] = fit(obs, x0); out[name] = fits[name][2]
    print(name, json.dumps(out[name], indent=1))

pre = fits["published"]                                     # Catalina against an orbit that does not use it
r = omc(pre[0], catalina); f = lambda x: omc(x, catalina).ravel()
P = jac(f, pre[0]); S = P @ pre[1] @ P.T + np.diag(sigma(catalina).ravel() ** 2)
chi = float(r.ravel() @ np.linalg.solve(S, r.ravel()))
out["catalina_vs_published_orbit"] = dict(chi2=round(chi, 1), n=16, rms_arcsec=round(float(np.sqrt(np.mean(r ** 2))), 3),
    mean_east_north=[round(float(v), 3) for v in r.mean(0)], rows=[[o["date"], round(float(a), 2), round(float(b), 2)] for o, (a, b) in zip(catalina, r)])
new = [o for o in published if o["stn"] == "204"]            # 2026 Dec positions, held out of both fits
out["held_out_2026_Dec"] = {}
for k in ("without_204", "without_204_plus_catalina"):
    x, cov, _ = fits[k]; D = jac(lambda y: omc(y, new[1:]).ravel(), x)
    out["held_out_2026_Dec"][k] = dict(omc_arcsec=np.round(omc(x, new), 2).tolist(),
        predicted_sigma=np.round(np.sqrt(np.diag(D @ cov @ D.T)), 2).tolist())
rp = omc(fits["published_plus_catalina"][0], published + catalina)
out["residuals_combined"] = [[o["stn"], o["date"], round(float(a), 2), round(float(b), 2)] for o, (a, b) in zip(published + catalina, rp)]
for d in ("2026-12-24", "2030-12-15"):
    o = [observation("G96", d + "T08:00:00Z", 0, 0, 1, 1)]
    q = {}
    for k in ("published", "published_plus_catalina"):
        x, cov, _ = fits[k]; m = predict(x, o)[0]
        D = jac(lambda y: (predict(y, o)[0] - m) * 3600 * np.array([np.cos(np.radians(m[1])), 1]), x)
        q[k] = dict(ra=round(float(m[0]), 6), dec=round(float(m[1]), 6), sigma_arcsec=[round(float(v), 2) for v in np.sqrt(np.linalg.eigvalsh(D @ cov @ D.T))[::-1]])
    out["ephemeris_" + d] = q

# H_V: stacked PS1 magnitudes (g 22.04, r 21.48; V 21.75, this work) placed on the PS1 geometry; each catalogued r as a check
x = fits["published_plus_catalina"][0]
def geometry(o):
    p, _, s, _ = positions(x, [o["t"] - 0.33])[o["t"] - 0.33]; d, h = p - o["o"], p - s
    D, rh = np.linalg.norm(d), np.linalg.norm(h); return rh, D, np.degrees(np.arccos(d @ h / D / rh))
def H_of(mag, o, slope):
    rh, D, al = geometry(o); return mag - 5 * np.log10(rh * D) - slope * al
ps1 = [(b, float(m), o) for (b, m), o in zip(mags, published) if o["stn"] == "F51"]
V_minus = {"Pg": 21.75 - 22.04, "Pr": 21.75 - 21.48, "Pi": 21.75 - 21.16, "Pz": 21.75 - 21.05}
hv = {}
for slope in (0.0, 0.14):
    v = [H_of(m + V_minus[b], o, slope) for b, m, o in ps1]
    hv[f"slope_{slope}"] = dict(stack=round(float(np.mean([H_of(21.75, o, slope) for _, _, o in ps1])), 3),
        catalogue_detections=round(float(np.mean(v)), 3), scatter=round(float(np.std(v, ddof=1)), 3), n=len(v))
    for b in "gri": hv[f"slope_{slope}"]["P" + b] = round(float(np.mean([H_of(m + V_minus[bb], o, slope) for bb, m, o in ps1 if bb == "P" + b])), 3)
hv["geometry_mean_r_delta_phase"] = [round(float(v), 3) for v in np.mean([geometry(o) for _, _, o in ps1], axis=0)]
out["H_V"] = hv
out["diameter_km"] = {f"H{H}_p{p}": round(1329 / np.sqrt(p) * 10 ** (-H / 5)) for H in (3.6, 3.9) for p in (0.04, 0.08, 0.25)}
for k in list(out)[4:]: print(k, json.dumps(out[k]))
(HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
