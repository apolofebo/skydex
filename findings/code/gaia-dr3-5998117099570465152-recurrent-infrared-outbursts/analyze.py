"""Recomputes the brightness numbers quoted in this finding. Offline, needs only NumPy, runs in under a minute.
Run from anywhere: python analyze.py"""
import csv
import json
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
    return 1.4826 * np.median(abs(x - np.median(x)))


def bb(lam, t):
    """Blackbody F_nu, arbitrary units."""
    return 1 / (lam**3 * np.expm1(14387.77 / lam / t))


def flux(band, m):
    return 1e3 * ZERO[band] * 10 ** (-0.4 * m)


def mag(band, mjy):
    return -2.5 * np.log10(max(mjy, 1e-4) / 1e3 / ZERO[band])


# 1. AllWISE (2010) excess against the 200 nearest stars in colour and absolute magnitude.
#    W1 and K already contain dust light, so the bare star comes from Gaia G. The infrared light varies by about 1 mag,
#    so these factors describe 2010 only.
W1, W2, W3, W4 = (P[k] for k in ("w1", "w2", "w3", "w4"))
c = np.array([[float(r[k]) for k in ("g", "w1", "w2", "w3")] for r in rows("comparison_stars.csv")])
cg, c12, c13 = c[:, 0] - c[:, 1], c[:, 1] - c[:, 2], c[:, 1] - c[:, 3]
print(f"colours: W1-W2 {W1 - W2:.3f} against {np.median(c12[:200]):.3f}, W1-W3 {W1 - W3:.2f} against {np.median(c13[:200]):.2f}; "
      f"of {len(c)} nearest stars {int((c12 >= W1 - W2).sum())} are as red in W1-W2 and {int((c13 >= W1 - W3).sum())} in W1-W3")
n12, n13 = np.median(c12[:200]), np.median(c13[:200])
B0 = P["g"] - np.median(cg[:200])                        # bare star in W1
BARE = (B0, B0 - n12, B0 - n13, B0 - n13)
print(f"  bare star from G: W1 {B0:.2f} (scatter of similar stars {mad(cg[:200]):.2f} mag); brightness against the bare star "
      + ", ".join(f"W{b} {10 ** (0.4 * (m - o)):.{0 if b == 4 else 1}f}" for b, m, o in zip((1, 2, 3, 4), BARE, (W1, W2, W3, W4))) + f" times (W4 S/N {1.0857 / P['e_w4']:.1f})")

# 2. SPHEREx DR1: stellar spectrum from the running median of the control stars, one constant and one slope term
S = {}
for r in rows("spherex_photometry.csv"):
    S.setdefault(r["star"], []).append([float(r[k]) for k in ("wavelength_um", "flux_mjy", "error_mjy")])
S = {n: np.array(v).T for n, v in S.items()}
GRID = np.r_[np.arange(0.76, 2.4, 0.03), np.arange(2.4, 5.02, 0.06)]


def design(l):
    return np.c_[np.ones(l.size), l**-1.7]


def star_model(name, cut=1.7):                           # hot dust already contributes near 2 um, so only shorter wavelengths define the star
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
out, model = {}, None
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
    if n == "target":
        model = np.array([np.median(m[k]) if (k := (l >= a) & (l < b)).any() else np.nan for a, b in BANDS])
ctrl = np.array([out[n][:, 0] for n in out if n != "target"])
sd = np.array([max(mad(x[np.isfinite(x)]), 0.01) for x in ctrl.T])      # robust against single corrupted exposures
t, err = out["target"][:, 0], np.hypot(out["target"][:, 1], sd)
print(f"SPHEREx {P['spherex_dates']}: {len(ctrl)} controls, {S['target'].shape[1]} target measurements")
for j in range(len(BANDS)):
    print(f"  {cen[j]:.2f} um: excess {100 * t[j]:+5.1f} +- {100 * err[j]:.1f} %, "
          f"controls {100 * np.nanmin(ctrl[:, j]):+.1f} to {100 * np.nanmax(ctrl[:, j]):+.1f} %")
mean_c = np.array([np.nanmean(x) for x in ctrl[:, 6:] if np.isfinite(x).any()])
print(f"mean excess 3.8-5 um: target {100 * np.nanmean(t[6:]):.1f} %, {mean_c.size} controls scatter {100 * mad(mean_c):.1f} %, highest {100 * mean_c.max():.1f} %")

# 4. NEOWISE 2014-2024: visit means relative to the median of 25 control stars in the same sky tile
R = rows("neowise_visits.csv")
stars = list(dict.fromkeys(r["star"] for r in R))
nv = 1 + max(int(r["visit"]) for r in R)
M, E = np.full((2, len(stars), nv), np.nan), np.full((2, len(stars), nv), np.nan)
year = np.full(nv, np.nan)
for r in R:
    i, j = stars.index(r["star"]), int(r["visit"])
    year[j] = 2000 + (float(r["mjd"]) - 51544.5) / 365.25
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
          f"range {1e3 * (np.nanmax(D[b_, 0]) - np.nanmin(D[b_, 0])):.0f} mmag; {np.isfinite(D[b_, 0]).sum()} visits")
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
print(f"variable flux dF(W2)/dF(W1) {slope(f1, f2):.2f} ({boot[0]:.2f}-{boot[1]:.2f} at 95 %), r {np.corrcoef(f1, f2)[0, 1]:.2f}: "
      f"blackbody {temp(slope(f1, f2)):.0f} K ({temp(boot[1]):.0f}-{temp(boot[0]):.0f} K)")

# 4b. Bright and quiet phases in W2 against the bare star, with the two WISE visits of 2010 on the NEOWISE scale
yr = lambda t: 2000 + (t - 51544.5) / 365.25
M10 = {b: [(float(r["mjd"]), float(r["mag"])) for r in rows("wise_2010.csv") if int(r["band"]) == b] for b in (1, 2)}
for b in (1, 2):
    m = M[b - 1, 0]
    print(f"W{b}: bare star {BARE[b - 1]:.2f}; 2010 " + ", ".join(f"{yr(t):.2f} {v:.2f}" for t, v in M10[b]) + "; NEOWISE "
          + ", ".join(f"{y:.2f} {v:.2f}" for y, v in zip(year, m) if np.isfinite(v)))
    print(f"  excess over the bare star: quietest visit {100 * (10 ** (0.4 * (BARE[b - 1] - np.nanmax(m))) - 1):.0f} %, brightest {100 * (10 ** (0.4 * (BARE[b - 1] - np.nanmin(m))) - 1):.0f} %")

# 5. Visible light, and Gaia G during bright and quiet infrared phases (NEOWISE W2 interpolated to the Gaia dates)
L = {}
for r in rows("optical_nightly.csv"):
    L.setdefault((r["survey"], r["band"]), []).append((float(r["mjd"]), float(r["mag"])))
L = {k: np.array(v) for k, v in L.items()}
for (s, b_), d in L.items():
    q = np.percentile(d[:, 1], [5, 50, 95])
    print(f"{s} {b_}: {len(d)} points {yr(d[0, 0]):.1f}-{yr(d[-1, 0]):.1f}, median {q[1]:.3f}, 5-95 % range {q[0]:.3f}-{q[2]:.3f}, scatter {1e3 * d[:, 1].std():.0f} mmag")
d = L[("Gaia", "G")]
k = np.isfinite(M[1, 0])
w2 = np.interp(yr(d[:, 0]), year[k], M[1, 0][k])
hi, lo = w2 < 11.7, w2 > 12.0
diff = np.median(d[hi, 1]) - np.median(d[lo, 1])
sh = [np.median(d[np.roll(hi, i), 1]) - np.median(d[np.roll(lo, i), 1]) for i in range(1, len(d))]
print(f"Gaia G in bright minus quiet infrared phases: {1e3 * diff:+.0f} mmag ({hi.sum()} and {lo.sum()} transits); {100 * np.mean(abs(np.array(sh)) >= abs(diff)):.0f} % of time-shifted assignments reach this")

# 6. TESS, 2-hour medians in 3x3 pixels, relative to the 97th percentile of each sector
T = np.array([[float(r[k]) for k in ("sector", "mjd", "flux_over_bright_level")] for r in rows("tess_2h.csv")])
for s in np.unique(T[:, 0]):
    t, x = T[T[:, 0] == s][:, 1:].T
    k = x < (1 + x.min()) / 2
    i0 = x.argmin()
    a = i0 - np.argmin(k[:i0 + 1][::-1]) + 1 if not k[:i0 + 1].all() else 0
    b_ = i0 + np.argmin(k[i0:]) if not k[i0:].all() else len(k)
    print(f"TESS sector {s:.0f} (year {yr(t[0]):.2f}): median {np.median(x):.2f}, faintest {x.min():.2f}, below half depth for {24 * (t[b_ - 1] - t[a]) + 2:.0f} h; "
          f"{100 * np.mean(x < 0.9):.0f} % of the time more than 10 % fainter")

# 7. Unrelated AllWISE sources that could imitate the excess of 2010, bare star from G
val = lambda r, k: float(r[k]) if r[k] else np.nan
FL = rows("allwise_fields.csv")
area = P["background_area_deg2"]
m1, m2, m3 = (mag(b_, flux(b_, o) - flux(b_, b)) for b_, o, b in ((1, W1, BARE[0]), (2, W2, BARE[1]), (3, W3, BARE[2])))
hit = [r for r in FL if abs(val(r, "w3") - m3) < 0.4 and abs(val(r, "w2") - m2) < 0.4 and abs(val(r, "w1") - m1) < 0.6]
up = {0: 3.0, 1: 4.74, 2: 6.30, 3: 7.75, 4: 9.15}.get(len(hit), len(hit) + 2 * len(hit) ** 0.5 + 2)
print(f"background: excess W1 {m1:.2f}, W2 {m2:.2f}, W3 {m3:.2f}; {len(hit)} of {len(FL)} similar sources in {area:.0f} deg2 match; among {P['n_search']} stars expected "
      + ", ".join(f"{len(hit) / area * np.pi * s**2 / 3600**2 * P['n_search']:.4f} (95 % limit {up / area * np.pi * s**2 / 3600**2 * P['n_search']:.4f}) within {s} arcsec" for s in (0.12, 0.3, 0.5)))

# 8. Fractional luminosity (model, good to about 20 %): star as a blackbody at the catalogue temperature tied to 2MASS J (A_J = 0.20 mag;
#    a blackbody tied there exceeds the luminosity of a normal G star by 9 %), dust as two blackbodies through the WISE excess of 2010
star = 1.594e6 * 10 ** (-0.4 * (P["j"] - 0.20)) / bb(1.235, P["teff"]) * P["teff"] ** 4 / 1.09
lw = np.array([LAM[b] for b in (1, 2, 3, 4)])
ex = np.array([flux(b, m) - flux(b, o) for b, m, o in zip((1, 2, 3, 4), (W1, W2, W3, W4), BARE)])
er = np.array([0.1, 0.1, 0.1, 0.16]) * np.array([flux(b, m) for b, m in zip((1, 2, 3, 4), (W1, W2, W3, W4))])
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
