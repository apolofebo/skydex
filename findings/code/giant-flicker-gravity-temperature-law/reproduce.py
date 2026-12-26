"""Flicker law for red giants: s * sqrt(g) * Teff^4 = constant.
Fits the constant and every rival on Kepler giants, then scores them on giants that were not used.
Usage: python3 reproduce.py [folder with full_dr20.csv and full_dr17.csv]   (default: the attached random subsets)
Columns: scatter = 1085.736 sqrt(phot_g_n_obs)/phot_g_mean_flux_over_error (mmag), floor = same number for constant stars of equal G."""
import sys, os, json
import numpy as np, pandas as pd
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__))
FULL = sys.argv[1] if len(sys.argv) > 1 else None
rng = np.random.default_rng(20261224)

def load(name, lo=1.0, hi=12.0):
    t = pd.read_csv(name); t = t[(t.numax > lo) & (t.numax < hi) & (t.teff > 3500) & (t.teff < 5000) & t.feh.notna()].copy()
    v = np.maximum(t.scatter**2 - t.floor**2, (0.3 * t.floor)**2)      # undetected flicker is set to 0.3 of the noise
    t["y"] = 0.5 * np.log10(v); t["x"] = t.logg - 1.5; t["t"] = np.log10(t.teff / 4400); t["n"] = np.log10(t.numax)
    t["m"] = np.log10(t.mass) if "mass" in t else np.nan
    return t.reset_index(drop=True)

MODELS = {  # name: (function, start); published powers are kept, the free constants p are refitted on the Kepler stars
 "LAW  g^-1/2 T^-4":                        (lambda p, d: p[0] - .5*d.x - 4*d.t, [.4]),
 "same, both powers free":                  (lambda p, d: p[0] - p[1]*d.x - p[2]*d.t, [.4, .5, 4]),
 # two published relations with a temperature term, added 2026-12-25 after the test samples had been opened:
 # Corsaro+2013 (arXiv:1212.1156) Eq. 7, all 1,640 stars: numax^-s T^(3.5 s - r), s = 0.524, r = 5.51, for oscillation amplitudes
 "Corsaro+2013  numax^-0.524 T^-3.68":      (lambda p, d: p[0] - .524*d.n + (3.5*.524 - 5.51)*d.t, [.9]),
 # the same relation fitted by Corsaro et al. to their 1,111 giants alone (Table 4): s = 0.548, r = 9.67
 "Corsaro+2013 giants  numax^-0.548 T^-7.75": (lambda p, d: p[0] - .548*d.n + (3.5*.548 - 9.67)*d.t, [.9]),
 # Tayar+2019 (arXiv:1812.04010) Eq. 2, Table 3, giants: e^(-0.624 log g) T^-5.056 e^(-0.132 [M/H]), for 8-hour flicker
 "Tayar+2019  g^-0.271 T^-5.056 [M/H]":     (lambda p, d: p[0] - .624*np.log10(np.e)*d.x - 5.056*d.t - .132*np.log10(np.e)*d.feh, [.4]),
 "Tayar+2019 form, powers refitted":        (lambda p, d: p[0] - p[1]*d.x - p[2]*d.t + p[3]*d.feh, [.4, .5, 4, 0]),
 "g^-1/2":                                  (lambda p, d: p[0] - .5*d.x, [.4]),
 "Kallinger+2014  (g^2 M)^-1/4":            (lambda p, d: p[0] - .5*d.x - .25*d.m, [.4]),
 # Kallinger+2014 (arXiv:1408.0817) give this amplitude for light of all wavelengths, (Teff/5934)^0.8 times the one in the Kepler band.
 # The first version used the line above as if it held in one band. The next two are in the Kepler band, added 2026-12-25; Table 2 has T^0.05 for all light:
 "Kallinger+2014  g^-0.556 M^-0.24 T^-0.75": (lambda p, d: p[0] - .556*d.x - .24*d.m + (.05 - .8)*d.t, [.4]),
 "Kallinger+2014  (g^2 M)^-1/4 T^-0.8":    (lambda p, d: p[0] - .5*d.x - .25*d.m - .8*d.t, [.4]),
 "Kallinger+2014  numax^-0.613 M^-0.26":   (lambda p, d: p[0] - .613*d.n - .26*d.m, [.9]),
 "Kallinger+2014  numax^-0.609":            (lambda p, d: p[0] - .609*d.n, [.9]),
 "Corsaro+2017 form  numax, [Fe/H]":        (lambda p, d: p[0] - p[1]*d.n + p[2]*d.feh, [.9, .7, .1]),
 "Corsaro+2017 form  numax, M, [Fe/H]":     (lambda p, d: p[0] - p[1]*d.n + p[2]*d.feh + p[3]*d.m, [.9, .7, .1, 0]),
 "numax, free power":                       (lambda p, d: p[0] - p[1]*d.n, [.9, .7]),
 "temperature only":                        (lambda p, d: p[0] - p[1]*d.t, [.4, 10]),
 "2nd-degree polynomial":                   (lambda p, d: p[0]+p[1]*d.x+p[2]*d.t*10+p[3]*d.feh+p[4]*d.x**2+p[5]*d.t**2*100+p[6]*d.feh**2+p[7]*d.x*d.t*10+p[8]*d.x*d.feh+p[9]*d.t*d.feh*10, [.4,-.5,-.4]+[0]*7)}
def weights(d):
    b = np.digitize(d.n, np.arange(0, 1.2, .2)); w = 1/np.bincount(b)[b]; return np.minimum(w/w.mean(), 4)
def fit(f, p0, d, w): return least_squares(lambda p: np.sqrt(w)*(f(p, d) - d.y).values, p0, loss="soft_l1", f_scale=.12).x
def rms(r): return float(np.sqrt(np.mean(np.clip(r, -.4, .4)**2)))     # single departures capped at 0.4 dex
def uncapped(r): return float(np.sqrt(np.mean(np.asarray(r)**2)))
def robust(r): return float(1.4826*np.median(np.abs(r - np.median(r))))   # typical scatter, blind to the tails

K = load(f"{HERE}/kepler.csv"); K = K[K.m.notna()].reset_index(drop=True); w = weights(K); P = {}
print(f"training: {len(K)} Kepler giants"); 
for k, (f, p0) in MODELS.items(): P[k] = fit(f, p0, K, w)
boot = []; bfree = []
for _ in range(300):
    i = rng.integers(0, len(K), len(K)); d = K.iloc[i]
    boot.append(fit(*MODELS["LAW  g^-1/2 T^-4"], d, w[i])[0]); bfree.append(fit(*MODELS["same, both powers free"], d, w[i]))
c = P["LAW  g^-1/2 T^-4"][0]; free = P["same, both powers free"]
print(f"flicker at log g 1.5, 4400 K: {10**c:.3f} mmag, error {10**c*np.log(10)*np.std(boot):.3f}")
print("free powers: gravity -%.3f +- %.3f, temperature -%.2f +- %.2f" % (free[1], np.std(bfree, 0)[1], free[2], np.std(bfree, 0)[2]))
res = {"K_mmag": 10**c, "K_err": 10**c*np.log(10)*np.std(boot), "free": free.tolist(), "free_err": np.std(bfree, 0).tolist(), "n_train": len(K), "constants": {k: v.tolist() for k, v in P.items()}, "scores": {}}
sets = {"Kepler (training)": K, "K2": load(f"{HERE}/k2.csv"),
        "SDSS DR20, new stars": load(f"{FULL}/full_dr20.csv" if FULL else f"{HERE}/sdss_dr20_part.csv"),
        "APOGEE DR17": load(f"{FULL}/full_dr17.csv" if FULL else f"{HERE}/apogee_dr17_part.csv")}
for name, d in sets.items():
    R = {}
    if d.m.notna().any(): d = d[d.m.notna()].reset_index(drop=True)      # rivals that need a mass are scored on the same stars
    print(f"\n{name}: {len(d)} giants     median  rms capped at 0.4   relative to the law   rms uncapped  robust scatter  beyond 0.4")
    L = np.clip(d.y - MODELS["LAW  g^-1/2 T^-4"][0](P["LAW  g^-1/2 T^-4"], d), -.4, .4)**2
    idx = rng.integers(0, len(d), (400, len(d))) if len(d) < 60000 else None
    for k, (f, p0) in MODELS.items():
        r = d.y - f(P[k], d)
        if r.isna().all(): continue
        q = np.clip(r, -.4, .4)**2; ratio = np.sqrt(q.values[idx].mean(1)/L.values[idx].mean(1))
        R[k] = dict(k=len(p0), median=float(r.median()), rms=rms(r), rel=float(np.sqrt(q.mean()/L.mean())), rel_err=float(ratio.std()), rms_uncapped=uncapped(r), robust=robust(r), beyond=float((r.abs() > .4).mean()))
        print(f"  {k:40s} {r.median():+.3f}   {rms(r):.4f}   {R[k]['rel']:.3f} +- {R[k]['rel_err']:.3f}   {R[k]['rms_uncapped']:.4f}   {R[k]['robust']:.4f}   {100*R[k]['beyond']:.1f}%")
    res["scores"][name] = dict(n=len(d), models=R)
print("\nControls (SDSS DR20)"); d = sets["SDSS DR20, new stars"]; law = MODELS["LAW  g^-1/2 T^-4"][0]; ctl = {}
def rep(n, v): ctl[n] = v; print(f"  {n:46s} {v:.4f}")
rep("law", rms(d.y - law([c], d))); rep("one value for every star", rms(d.y - d.y.median()))
for col in "x", "t":
    e = d.copy(); e[col] = rng.permutation(e[col].values); rep(f"{'gravity' if col=='x' else 'temperature'} shuffled between stars", rms(e.y - law([c], e) - (e.y - law([c], e)).median()))
for f in .9, 1.1:
    v = np.maximum(d.scatter**2-(f*d.floor)**2, (.3*d.floor)**2); r = .5*np.log10(v)-law([c], d); ctl[f"floor x{f}"] = [float(r.median()), rms(r)]; print(f"  noise floor times {f}: median {r.median():+.3f}, rms {rms(r):.4f}")
res["controls"] = ctl
print("\nMedian offset by property"); 
def by(d, v, edges, lab):
    r = d.y - law([c], d); q = r.groupby(pd.cut(v, edges)).agg(["median", "count"]); res.setdefault("trends", {})[lab] = [[float(i.left), float(i.right), float(a), int(b)] for i, (a, b) in zip(q.index, q.values) if b >= 15]; print(lab, [(str(i), round(float(a), 3), int(b)) for i, (a, b) in zip(q.index, q.values) if b >= 15])
by(K, K.mass, [.5, .8, 1, 1.2, 1.5, 2, 3, 5], "mass, Kepler"); by(d, d.feh, [-2.6, -1.5, -1, -.7, -.4, -.1, .2, .6], "[Fe/H], DR20"); by(sets["APOGEE DR17"], sets["APOGEE DR17"].feh, [-2.6, -1.5, -1, -.7, -.4, -.1, .2, .6], "[Fe/H], DR17")
mt = least_squares(lambda p: np.sqrt(w)*(p[0]-p[1]*K.x-p[2]*K.t+p[3]*K.m-K.y).values, [.4, .5, 4, 0], loss="soft_l1", f_scale=.12).x; res["mass_power"] = float(mt[3]); print("mass power when added to the free fit: %.3f" % mt[3])
print("\nBelow 1 uHz the flicker takes off (median log ratio to the law)")
e = [.2, .3, .45, .7, 1, 1.5, 2.2, 3.5, 6, 12]
A = {"Kepler seismology": load(f"{HERE}/kepler.csv", .2)}; C = load(f"{HERE}/clouds.csv", .2)
for g in "LMC", "SMC": A[g] = C[C.galaxy == g]
for n, x in A.items(): by(x, x.numax, e, n+" vs numax")

print("\nRound 3: two-constant version with a take-off, fitted and scored from 0.2 to 12 uHz (not the headline law)")
WIDE = {
 "two constants  g^-1/2 T^-4 [1+(g1/g)^2]": (lambda p, d: p[0] - .5*d.x - 4*d.t + np.log10(1 + 10**(2*(p[1] - d.x))), [.38, -1.1]),
 "one-constant law":                        (lambda p, d: p[0] - .5*d.x - 4*d.t, [.4]),
 "gravity, free power":                     (lambda p, d: p[0] - p[1]*d.x, [.5, .8]),
 "gravity and temperature, free powers":    (lambda p, d: p[0] - p[1]*d.x - p[2]*d.t, [.4, .7, 4]),
 "gravity and [Fe/H] (Corsaro+2017 form)":  (lambda p, d: p[0] - p[1]*d.x + p[2]*d.feh, [.5, .8, .1]),
 "Kallinger+2014 slope in gravity":         (lambda p, d: p[0] - .609*d.x, [.5]),
 "temperature only":                        MODELS["temperature only"],
 "cubic in gravity":                        (lambda p, d: p[0] + p[1]*d.x + p[2]*d.x**2 + p[3]*d.x**3, [.5, -.7, 0, 0]),
 "2nd-degree polynomial":                   MODELS["2nd-degree polynomial"]}
W = load(f"{HERE}/kepler.csv", .2); b = np.digitize(W.n, np.arange(-.7, 1.2, .2)); ww = 1/np.bincount(b)[b]; ww = np.minimum(ww/ww.mean(), 5)
wide = {"SDSS DR20, new stars": load(f"{FULL}/full_dr20.csv" if FULL else f"{HERE}/sdss_dr20_part.csv", .2), "LMC (gravity from distance)": C[C.galaxy == "LMC"], "SMC (gravity from distance)": C[C.galaxy == "SMC"]}
print(f"  {'':42s}" + "".join(f"{n[:22]:>26s}" for n in wide)); res["round3"] = {}
for k, (f, p0) in WIDE.items():
    p = least_squares(lambda q: np.sqrt(ww)*(f(q, W) - W.y).values, p0, loss="soft_l1", f_scale=.12).x; v = {}
    for n, d in wide.items(): e = d.y - f(p, d); v[n] = [float(e.median()), rms(e), len(d)]
    res["round3"][k] = dict(constants=p.tolist(), scores=v); print(f"  {k:42s}" + "".join(f"{a:+16.3f} {q:9.4f}" for a, q, _ in v.values()))
def clean(o): return {k: clean(v) for k, v in o.items()} if isinstance(o, dict) else [clean(v) for v in o] if isinstance(o, list) else round(o, 5) if isinstance(o, float) else o
if FULL: json.dump(clean(res), open(f"{HERE}/results.json", "w"), indent=1)
