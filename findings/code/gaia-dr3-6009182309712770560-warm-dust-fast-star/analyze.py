"""Recomputes the numbers quoted in this finding. Offline, needs only NumPy, runs in under a minute.
Run from anywhere: python analyze.py"""
import csv
import json
import math
from datetime import date, timedelta
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
P = json.loads((HERE / "target.json").read_text(encoding="utf-8"))
ZERO = {1: 309.54, 2: 171.787, 3: 31.674, 4: 8.363}    # Jy, WISE zero points
LAM = {1: 3.353, 2: 4.603, 3: 11.561, 4: 22.088}


def rows(name):
    with open(HERE / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mad(x):
    x = np.asarray(x)[np.isfinite(x)]
    return 1.4826 * np.median(abs(x - np.median(x)))


def bb(lam, t):
    """Blackbody F_nu, arbitrary units."""
    return 1 / (lam**3 * np.expm1(14387.77 / lam / t))


def flux(band, m):
    return 1e3 * ZERO[band] * 10 ** (-0.4 * m)


def mag(band, mjy):
    return -2.5 * np.log10(max(mjy, 1e-4) / 1e3 / ZERO[band])


# 1. AllWISE (2010) against the 200 stars most similar in colour and absolute magnitude.
#    W1 already contains dust light, so the bare star comes from Gaia G.
W1, W2, W3, W4 = (P[k] for k in ("w1", "w2", "w3", "w4"))
c = np.array([[float(r[k]) for k in ("g", "w1", "w2", "w3")] for r in rows("comparison_stars.csv")])
cg, c12, c13 = c[:, 0] - c[:, 1], c[:, 1] - c[:, 2], c[:, 1] - c[:, 3]
print(f"colours: W1-W2 {W1 - W2:.3f} against {np.median(c12[:200]):.3f}, W1-W3 {W1 - W3:.2f} against {np.median(c13[:200]):.2f}; "
      f"of {len(c)} similar stars {int((c12 >= W1 - W2).sum())} are as red in W1-W2 and {int((c13 >= W1 - W3).sum())} in W1-W3")
n12, n13 = np.median(c12[:200]), np.median(c13[:200])
B0 = P["g"] - np.median(cg[:200])                        # bare star in W1
BARE = (B0, B0 - n12, B0 - n13, B0 - n13)
print(f"  bare star from G: W1 {B0:.2f} (scatter of similar stars {mad(cg[:200]):.2f} mag); brightness against the bare star "
      + ", ".join(f"W{b} {'below ' if P[f'e_w{b}'] is None else ''}{10 ** (0.4 * (o - m)):.1f}" for b, m, o in zip((1, 2, 3, 4), (W1, W2, W3, W4), BARE)) + " times")

# 2. SPHEREx DR1: stellar spectrum from the running median of the control stars, one constant and one slope term.
#    Hot dust shines from about 2 um on, so only wavelengths below 1.7 um define the star.
S = {}
for r in rows("spherex_photometry.csv"):
    S.setdefault(r["star"], []).append([float(r[k]) for k in ("wavelength_um", "flux_mjy", "error_mjy")])
S = {n: np.array(v).T for n, v in S.items()}
GRID = np.r_[np.arange(0.76, 2.4, 0.03), np.arange(2.4, 5.02, 0.06)]


def design(l):
    return np.c_[np.ones(l.size), l**-1.7]


def star_model(name, cut=1.7):
    ctrl = [(S[n][0], np.log(S[n][1] / bb(S[n][0], P["teff"]))) for n in S if n not in (name, "target")]
    tmpl = np.zeros(GRID.size)

    def fit(l, r):
        y = r - np.interp(l, GRID, tmpl)
        w = l < cut
        for _ in range(6):
            p = np.linalg.lstsq(design(l)[w], y[w], rcond=None)[0]
            z = y - design(l) @ p
            w = (l < cut) & (abs(z) < 3 * mad(z[w]) + 3 * abs(np.median(z[w])))
        return p

    l_all = np.concatenate([l for l, _ in ctrl])
    near = [abs(np.log(l_all / g)) < 0.025 for g in GRID]
    for _ in range(8):
        z = np.concatenate([r - design(l) @ fit(l, r) for l, r in ctrl])
        t = np.array([np.median(z[k]) if k.sum() > 4 else np.nan for k in near])
        ok = np.isfinite(t)
        tmpl = np.interp(GRID, GRID[ok], t[ok])
    l, f, _ = S[name]
    p = fit(l, np.log(f / bb(l, P["teff"])))
    return l, f, bb(l, P["teff"]) * np.exp(np.interp(l, GRID, tmpl) + design(l) @ p)


BANDS = [(0.8, 1.2), (1.2, 1.7), (1.7, 2.35), (2.4, 3.0), (3.0, 3.5), (3.5, 3.82), (3.82, 4.1), (4.1, 4.42), (4.42, 4.7), (4.7, 5.01)]
cen = np.array([(a + b) / 2 for a, b in BANDS])
out = {}
for n in S:
    l, f, m = star_model(n)
    x, line = f / m - 1, []
    for a, b in BANDS:
        y = x[(l >= a) & (l < b)]
        if y.size < 2:
            line.append((np.nan, np.nan))
            continue
        y = y[abs(y - np.median(y)) < 3.5 * max(mad(y), 0.01)]
        line.append((y.mean(), max(y.std(ddof=1) if y.size > 1 else 0.05, 0.01) / y.size**0.5))
    out[n] = np.array(line)
ctrl = np.array([out[n][:, 0] for n in out if n != "target"])
sd = np.array([max(mad(x), 0.01) for x in ctrl.T])      # robust against single corrupted exposures
t, err = out["target"][:, 0], np.hypot(out["target"][:, 1], sd)

#    Light of neighbouring stars in the aperture: SPHEREx divided by 2MASS (0.1-0.3 um wide windows around J, H and K)
WIN = {"j": (1.17, 1.30, 1594.0), "h": (1.58, 1.75, 1024.0), "k": (2.05, 2.25, 666.7)}
ratio = {}
for r in rows("stars_2mass.csv"):
    l, f, _ = S[r["star"]]
    ratio[r["star"]] = [np.median(f[k]) / (1e3 * z0 * 10 ** (-0.4 * float(r[b]))) if (k := (l >= a) & (l < e)).any() else np.nan for b, (a, e, z0) in WIN.items()]
rc = np.array([v for n, v in ratio.items() if n != "target"])
dil = np.nanmean(ratio["target"][:2])                    # J and H only, because K may already contain dust light
print(f"SPHEREx flux over 2MASS flux in J, H, K: target {', '.join(f'{v:.2f}' for v in ratio['target'])}; {len(rc)} controls median "
      f"{', '.join(f'{v:.2f}' for v in np.nanmedian(rc, axis=0))}, scatter {', '.join(f'{mad(x):.2f}' for x in rc.T)}")
print(f"  the aperture holds {dil:.2f} times the light of the star alone (mean of J and H), so the excess relative to the star is {dil:.2f} times the measured one")
tag = lambda m: (date(1858, 11, 17) + timedelta(days=float(m))).isoformat()
print(f"SPHEREx {' to '.join(tag(m) for m in P['spherex_dates'][4:].split('-'))} (beyond 3.8 um {' to '.join(tag(m) for m in P['spherex_dates_long'][4:].split('-'))}): {len(ctrl)} controls, {S['target'].shape[1]} target measurements")
for j in range(len(BANDS)):
    print(f"  {cen[j]:.2f} um: excess {100 * t[j]:+5.1f} +- {100 * err[j]:.1f} %, corrected for neighbours {100 * dil * t[j]:+.0f} %, "
          f"controls {100 * np.nanmin(ctrl[:, j]):+.1f} to {100 * np.nanmax(ctrl[:, j]):+.1f} %")
mean_c = np.array([np.nanmean(x) for x in ctrl[:, 6:] if np.isfinite(x).any()])
leer = [f"{a}-{b}" for (a, b), v in zip(BANDS, t) if not np.isfinite(v)]
if leer:
    print(f"  (fewer than two usable target measurements at {', '.join(leer)} um)")
print(f"mean excess 3.8-5 um: target {100 * np.nanmean(t[6:]):.0f} % as measured, {100 * dil * np.nanmean(t[6:]):.0f} % of the star's own light; "
      f"{mean_c.size} controls scatter {100 * mad(mean_c):.1f} %, highest {100 * mean_c.max():.1f} %")

# 3. NEOWISE 2014-2024: visit means relative to the median of 25 control stars in the same sky tile
R = rows("neowise_visits.csv")
stars = list(dict.fromkeys(r["star"] for r in R))
nv = 1 + max(int(r["visit"]) for r in R)
M, E = np.full((2, len(stars), nv), np.nan), np.full((2, len(stars), nv), np.nan)
year = np.full(nv, np.nan)
yr = lambda d: 2000 + (d - 51544.5) / 365.25
for r in R:
    i, j = stars.index(r["star"]), int(r["visit"])
    year[j] = yr(float(r["mjd"]))
    for b_ in (0, 1):
        if r[f"w{b_ + 1}"]:
            M[b_, i, j], E[b_, i, j] = float(r[f"w{b_ + 1}"]), float(r[f"e_w{b_ + 1}"])
D = M - np.nanmean(M, axis=2, keepdims=True)
D -= np.nanmedian(D[:, 1:], axis=1)[:, None, :]
D -= np.nanmean(D, axis=2, keepdims=True)
rms = 1e3 * np.nanstd(D, axis=2)
for b_ in (0, 1):
    k = rms[b_, 1:]
    print(f"NEOWISE W{b_ + 1}: scatter {rms[b_, 0]:.0f} mmag, {np.isfinite(k).sum()} controls median {np.nanmedian(k):.1f}, highest {np.nanmax(k):.1f}; "
          f"range {np.nanmax(D[b_, 0]) - np.nanmin(D[b_, 0]):.2f} mag; {np.isfinite(D[b_, 0]).sum()} visits {np.nanmin(year):.1f}-{np.nanmax(year):.1f}; "
          f"mean {np.nanmean(M[b_, 0]):.2f}, {10 ** (0.4 * (BARE[b_] - np.nanmax(M[b_, 0]))):.1f} to {10 ** (0.4 * (BARE[b_] - np.nanmin(M[b_, 0]))):.1f} times the bare star, "
          f"extra light alone varies by a factor {(10 ** (0.4 * (BARE[b_] - np.nanmin(M[b_, 0]))) - 1) / (10 ** (0.4 * (BARE[b_] - np.nanmax(M[b_, 0]))) - 1):.2f}")
F = [flux(b_ + 1, D[b_, 0] + np.nanmean(M[b_, 0])) for b_ in (0, 1)]
ok = np.isfinite(F[0]) & np.isfinite(F[1])
f1, f2 = F[0][ok], F[1][ok]


def slope(a, b):
    va, vb, cv = np.var(a), np.var(b), np.cov(a, b, bias=True)[0, 1]
    return (vb - va + np.hypot(vb - va, 2 * cv)) / (2 * cv)


rng = np.random.default_rng(1)
boot = np.percentile([slope(f1[i], f2[i]) for i in rng.integers(0, f1.size, (4000, f1.size))], [2.5, 97.5])
TT = np.arange(300, 6000, 5.0)
col = bb(LAM[2], TT) / bb(LAM[1], TT)
temp = lambda q: TT[abs(col - q).argmin()]
print(f"varying light: dF(W2)/dF(W1) {slope(f1, f2):.2f} ({boot[0]:.2f}-{boot[1]:.2f} at 95 %), r {np.corrcoef(f1, f2)[0, 1]:.2f}: "
      f"blackbody {temp(slope(f1, f2)):.0f} K ({temp(boot[1]):.0f}-{temp(boot[0]):.0f} K); starlight would give {bb(LAM[2], P['teff']) / bb(LAM[1], P['teff']):.2f}")
for b in ("1", "2"):                                     # 2010 against later years within one homogeneous data set, the unWISE epoch catalogue
    a = np.array([(float(r["year"]), float(r["mag"])) for r in rows("unwise_epochs.csv") if r["band"] == b and r["mag"] != "nan"])
    k = a[:, 0] < 2012
    print(f"  W{b}, {k.sum()} visits of 2010 minus mean of {(~k).sum()} visits {a[~k, 0].min():.0f}-{a[~k, 0].max():.0f}: {a[k, 1].mean() - a[~k, 1].mean():+.3f} mag "
          f"({P['controls_2010'][b]} control stars scatter by {P['control_scatter_2010_mag'][b]:.3f} mag, {P['controls_2010_as_large'][b]} of them deviate as much)")

# 4. Position of the extra light relative to the star (measured in the WISE images and the unWISE epoch catalogue, 1 sigma from control stars)
for r in rows("positions.csv"):
    x, y, ex, ey = (float(r[k]) for k in ("east_arcsec", "north_arcsec", "e_east", "e_north"))
    print(f"position of the {r['quantity']}: {math.hypot(x, y):.2f} arcsec from the star (east {x:+.2f} +- {ex:.2f}, north {y:+.2f} +- {ey:.2f}; "
          f"chance to be this far off without a real offset {100 * math.exp(-0.5 * ((x / ex) ** 2 + (y / ey) ** 2)):.0f} %)")
v = np.array([[float(r[k]) for k in ("east_arcsec", "north_arcsec", "e_east", "e_north")] for r in rows("positions.csv") if r["quantity"].startswith("varying")])
g = 1 / v[:, 2:] ** 2
x, ex = (v[:, :2] * g).sum(0) / g.sum(0), g.sum(0) ** -0.5
print(f"  varying light, both bands: {math.hypot(*x):.2f} +- {ex.mean():.2f} arcsec")

# 5. Visible light
L = {}
for r in rows("optical_nightly.csv"):
    L.setdefault((r["survey"], r["band"]), []).append((float(r["mjd"]), float(r["mag"])))
for (s, b_), d in L.items():
    d = np.array(d)
    print(f"{s} {b_}: {len(d)} points {yr(d[:, 0].min()):.1f}-{yr(d[:, 0].max()):.1f}, median {np.median(d[:, 1]):.3f}, robust scatter {1e3 * mad(d[:, 1]):.0f} mmag, "
          f"faintest {d[:, 1].max() - np.median(d[:, 1]):.2f} mag below the median")
q = P["gaia_neighbours"]
print(f"  Gaia G of {q['n']} neighbouring stars: median scatter {q['median_mmag']} mmag, highest {q['highest_mmag']} mmag")

# 6. Unrelated AllWISE sources that could imitate the excess of 2010, from comparison fields at similar Galactic latitude
val = lambda r, k: float(r[k]) if r[k] else np.nan
FL = rows("allwise_fields.csv")
area = P["background_area_deg2"]
m1, m2, m3 = (mag(b_, flux(b_, o) - flux(b_, b)) for b_, o, b in ((1, W1, BARE[0]), (2, W2, BARE[1]), (3, W3, BARE[2])))
hit = [r for r in FL if abs(val(r, "w3") - m3) < 0.4 and abs(val(r, "w2") - m2) < 0.4 and abs(val(r, "w1") - m1) < 0.6]
up = {0: 3.0, 1: 4.74, 2: 6.30, 3: 7.75, 4: 9.15}.get(len(hit), len(hit) + 2 * len(hit) ** 0.5 + 2)
print(f"background: extra light alone W1 {m1:.2f}, W2 {m2:.2f}, W3 {m3:.2f}; {len(hit)} of {len(FL)} sources in {area:.0f} deg2 match; among {P['n_search']} stars expected "
      + ", ".join(f"{len(hit) / area * np.pi * s**2 / 3600**2 * P['n_search']:.4f} (95 % limit {up / area * np.pi * s**2 / 3600**2 * P['n_search']:.4f}) within {s} arcsec" for s in (0.3, 0.5)))

# 7. Fractional luminosity (model, good to about 20 %): star as a blackbody at the catalogue temperature tied to 2MASS J
#    (a blackbody tied there exceeds the luminosity of a normal G or K star by 9 %), dust as two blackbodies through the WISE excess of 2010
star = 1.594e6 * 10 ** (-0.4 * (P["j"] - P["a_j"])) / bb(1.235, P["teff"]) * P["teff"] ** 4 / 1.09
lw = np.array([LAM[b] for b in (1, 2, 3, 4)])
obs = np.array([flux(b, m) for b, m in zip((1, 2, 3, 4), (W1, W2, W3, W4))])
ex = obs - np.array([flux(b, o) for b, o in zip((1, 2, 3, 4), BARE)])
er = np.array([0.1, 0.1, 0.1, 0.16]) * obs
if P["e_w4"] is None:                                    # W4 is an upper limit: use half of it with an equally large error
    ex[3], er[3] = obs[3] / 2, obs[3] / 2
fits = []
for t1 in np.arange(500, 1651, 25.0):
    for t2 in np.arange(80, 460, 20.0):
        A_ = np.c_[bb(lw, t1), bb(lw, t2)] / er[:, None]
        q = np.linalg.lstsq(A_, ex / er, rcond=None)[0]
        if (q >= 0).all():
            fits.append((((A_ @ q - ex / er) ** 2).sum(), (q[0] * t1**4 + q[1] * t2**4) / star, t1, t2))
fits = np.array(fits)
best, near_ = fits[fits[:, 0].argmin()], fits[fits[:, 0] < fits[:, 0].min() + 1]
print(f"dust luminosity / star, WISE 2010: {best[1]:.3f} ({near_[:, 1].min():.3f}-{near_[:, 1].max():.3f}), blackbodies {best[2]:.0f} K ({near_[:, 2].min():.0f}-{near_[:, 2].max():.0f}) "
      f"and {best[3]:.0f} K ({near_[:, 3].min():.0f}-{near_[:, 3].max():.0f}), chi2 {best[0]:.2f}")

# 8. The star: luminosity and radius from Gaia G and the DR4 parallax (A_G = 2.5 E(B-V), bolometric correction of Andrae et al. 2018), and its motion
dist = 1000 / P["plx_dr4"]
mg = P["g"] + 5 * math.log10(P["plx_dr4"] / 100) - 2.5 * P["e_bv"]
x = P["teff"] - 5772
lum = 10 ** (-0.4 * (mg + 0.06 + 6.731e-5 * x - 6.647e-8 * x**2 + 2.859e-11 * x**3 - 7.197e-15 * x**4 - 4.74))
rad = math.radians
print(f"star: distance {dist:.0f} +- {dist * P['e_plx_dr4'] / P['plx_dr4']:.0f} pc, absolute magnitude M_G {mg:.2f}, luminosity {lum:.2f} Lsun, radius {lum**0.5 / (P['teff'] / 5772) ** 2:.2f} Rsun at {P['teff']} K, "
      f"{dist * math.sin(rad(P['b_deg'])) + 20.8:.0f} pc from the Galactic plane")
T = np.array([[-0.0548755604, -0.8734370902, -0.4838350155], [0.4941094279, -0.4448296300, 0.7469822445], [-0.8676661490, -0.1980763734, 0.4559837762]])
a, d = rad(P["ra"]), rad(P["dec"])
east, north = np.array([-math.sin(a), math.cos(a), 0]), np.array([-math.sin(d) * math.cos(a), -math.sin(d) * math.sin(a), math.cos(d)])
out_ = np.array([math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)])
uvw = T @ (4.74047 * dist / 1e3 * (P["pmra"] * east + P["pmdec"] * north) + P["rv_dr4"] * out_) + np.array([11.1, 12.24, 7.25])
print(f"  velocity against the local standard of rest: U {uvw[0]:+.0f}, V {uvw[1]:+.0f}, W {uvw[2]:+.0f}, total {np.linalg.norm(uvw):.0f} km/s (radial velocity {P['rv_dr4']} +- {P['e_rv_dr4']} km/s, Gaia DR4)")
print(f"  temperature: TESS Input Catalog {P['teff']} K, Gaia DR3 " + (f"{P['teff_gaia_dr3']:.0f} K" if P["teff_gaia_dr3"] else "none") + f"; E(B-V) {P['e_bv']}")
print(f"  H-alpha in the Gaia DR3 low-resolution spectrum: pseudo-equivalent width {10 * P['halpha_ew_nm']:+.1f} +- {10 * P['e_halpha_ew_nm']:.1f} Angstrom (positive means absorption)")

# Vertical motion backwards in time: when was the star last inside the gas layer (within 100 pc of the plane), where stars usually form?
# Force law of Kuijken & Gilmore (1989) with generous ranges; motion parallel to the plane is ignored.
rg = np.random.default_rng(1)
N = 2000
sd_, dd, rh = rg.normal(48, 5, N), rg.uniform(180, 300, N), rg.uniform(0.005, 0.015, N)      # Msun/pc2, pc, Msun/pc3
ds = 1000 / rg.normal(P["plx_dr4"], P["e_plx_dr4"], N)
w = T[2] @ (P["pmra"] * east + P["pmdec"] * north) * 4.74047e-3 * ds + rg.normal(P["rv_dr4"], P["e_rv_dr4"], N) * (out_ @ T[2]) + 7.25
z = ds * math.sin(rad(P["b_deg"])) + 20.8
acc = lambda z: -2 * np.pi * 4.30091e-3 * (sd_ * z / np.sqrt(z**2 + dd**2) + 2 * rh * z) * 1.02269     # km/s per Myr
v, since, top, dt = -w, np.where(abs(z) < 100, 0.0, np.nan), abs(z), 0.1
for i in range(1500):
    v = v + dt / 2 * acc(z)
    z = z + dt * 1.02269 * v
    v = v + dt / 2 * acc(z)
    top = np.maximum(top, abs(z))
    since[np.isnan(since) & (abs(z) < 100)] = (i + 1) * dt
print(f"  last within 100 pc of the Galactic plane {np.nanmedian(since):.0f} million years ago ({np.nanpercentile(since, 2.5):.1f}-{np.nanpercentile(since, 97.5):.1f}), highest distance from it {np.median(top):.0f} pc; vertical velocity {np.median(w):+.1f} +- {w.std():.1f} km/s")

# 9. Optional files (only present where useful): radial velocities per transit and TESS light curves
if (HERE / "radial_velocities.csv").exists():
    d = np.array([[float(r[k]) for k in ("mjd", "rv_kms", "error_kms")] for r in rows("radial_velocities.csv")])
    print(f"Gaia DR4 radial velocities: {len(d)} transits in {(d[:, 0].max() - d[:, 0].min()) / 365.25:.1f} years, scatter {mad(d[:, 1]):.1f} km/s, median single error {np.median(d[:, 2]):.1f} km/s")
if (HERE / "tess_2h.csv").exists():
    d = np.array([[float(r[k]) for k in ("sector", "mjd", "flux", "stray_light")] for r in rows("tess_2h.csv")])
    for s in np.unique(d[:, 0]):
        x = d[(d[:, 0] == s) & (d[:, 3] == 0)][:, 2]
        print(f"TESS sector {s:.0f}: {x.size} two-hour means without stray light, 1st to 99th percentile {np.percentile(x, 1):.3f}-{np.percentile(x, 99):.3f}, robust scatter {100 * mad(x):.1f} %")
        g = d[d[:, 0] == s]
        for (sv, b_), o in L.items():                    # ground-based brightness in the same nights
            for m, v in o:
                k = abs(g[:, 1] - m) < 0.3
                if sv == "ZTF" and k.any():
                    print(f"  same night, MJD {m:.1f}: ZTF {b_} {10 ** (-0.4 * (v - np.median([y for _, y in o]))):.3f} of its median, TESS {np.median(g[k, 2]):.3f}")
