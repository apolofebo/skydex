"""Recomputes the brightness numbers quoted in this finding. Offline, needs only NumPy, runs in about a minute.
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
#    W1 and K already contain dust light, so the bare star comes from Gaia G, which varies by only a few percent.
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
for j in np.flatnonzero(np.isfinite(t)):                  # the 2.4-3.8 um images were not measured
    print(f"  {cen[j]:.2f} um: excess {100 * t[j]:+5.1f} +- {100 * err[j]:.1f} %, "
          f"controls {100 * np.nanmin(ctrl[:, j]):+.1f} to {100 * np.nanmax(ctrl[:, j]):+.1f} %")
mean_c = np.array([np.nanmean(x) for x in ctrl[:, 6:] if np.isfinite(x).any()])
print(f"mean excess 3.8-5 um: target {100 * np.nanmean(t[6:]):.1f} %, {mean_c.size} controls scatter {100 * mad(mean_c):.1f} %, highest {100 * mean_c.max():.1f} %")

# 2b. Second estimate that does not extrapolate the slope of the stellar model: SPHEREx fluxes scaled to 2MASS J and H, the bare star from
#     Gaia G in W1 and W2 with a blackbody shape in between. The difference to the first estimate shows the systematic error
sp = lambda a, b: np.median(S["target"][1][(S["target"][0] >= a) & (S["target"][0] < b)])
q12 = [sp(x - 0.06, x + 0.06) / (1e3 * z0 * 10 ** (-0.4 * P[b])) for x, z0, b in ((1.235, 1594.0, "j"), (1.662, 1024.0, "h"))]
s12 = [np.log(flux(b, BARE[b - 1]) / bb(LAM[b], P["teff"])) for b in (1, 2)]
second = [100 * (sp(a, b) / np.mean(q12) / bb((a + b) / 2, P["teff"]) / np.exp(np.interp((a + b) / 2, (LAM[1], LAM[2]), s12)) - 1) for a, b in BANDS[6:]]
print(f"  SPHEREx against 2MASS J, H: {q12[0]:.2f}, {q12[1]:.2f}; second estimate of the excess: "
      + ", ".join(f"{x:.2f} um {y:+.0f} %" for x, y in zip(cen[6:], second)) + f", mean {np.mean(second):.0f} %")
print(f"  for comparison W2 in 2010: {100 * (10 ** (0.4 * (BARE[1] - W2)) - 1):.0f} %")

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

yr = lambda t: 2000 + (t - 51544.5) / 365.25
for b_ in (0, 1):
    m = M[b_, 0]
    lo, hi = np.nanargmax(m), np.nanargmin(m)
    print(f"  W{b_ + 1} excess over the bare star ({BARE[b_]:.2f} mag): 2010 {100 * (10 ** (0.4 * (BARE[b_] - (W1, W2)[b_])) - 1):.0f} %, "
          f"faintest visit {100 * (10 ** (0.4 * (BARE[b_] - m[lo])) - 1):.0f} % ({year[lo]:.1f}), brightest visit {100 * (10 ** (0.4 * (BARE[b_] - m[hi])) - 1):.0f} % ({year[hi]:.1f})")

# 5. Visible light
L = {}
for r in rows("optical_nightly.csv"):
    L.setdefault((r["survey"], r["band"]), []).append((float(r["mjd"]), float(r["mag"])))
L = {k: np.array(v) for k, v in L.items()}
for (s, b_), d in L.items():
    q = np.percentile(d[:, 1], [5, 50, 95])
    print(f"{s} {b_}: {len(d)} points {yr(d[0, 0]):.1f}-{yr(d[-1, 0]):.1f}, median {q[1]:.3f}, 5-95 % range {q[0]:.3f}-{q[2]:.3f}, scatter {1e3 * d[:, 1].std():.0f} mmag")

# 5b. Visible against infrared light: median within 45 days of each NEOWISE visit against W2, Spearman rank correlation. Chance level twice:
#     shuffled infrared data, and cyclically shifted or time-reversed data, which keep their slow variation. The third number uses only
#     the changes from one half-yearly visit to the next, which removes slow swings
vis = {}
tn = np.array([51544.5 + (y - 2000) * 365.25 for y in year])
rank = lambda x: np.argsort(np.argsort(x)).astype(float)
rho = lambda x, y: np.corrcoef(rank(x), rank(y))[0, 1]
for key in L:
    d = L[key]
    vis[key] = m = np.array([np.median(d[k, 1]) if (k := abs(d[:, 0] - t) < 45).sum() >= 3 else np.nan for t in tn])
    k = np.isfinite(m + D[1, 0])
    x, y = m[k], D[1, 0][k]
    r0 = rho(x, y)
    mixed = np.mean([abs(rho(x, rng.permutation(y))) >= abs(r0) for _ in range(4000)])
    shifted = np.mean([abs(rho(x, np.roll(q, j))) >= abs(r0) for q in (y, y[::-1]) for j in range(k.sum())][1:])
    dm, dw = np.diff(m), np.diff(D[1, 0])
    kd = np.isfinite(dm + dw)
    print(f"visible against W2, {key[0]} {key[1]}: {k.sum()} visits, visible means scatter {1e3 * x.std():.0f} mmag, range {1e3 * np.ptp(x):.0f} mmag, rank correlation {r0:+.2f}, "
          f"chance {100 * mixed:.2f} % shuffled, {100 * shifted:.0f} % shifted; visit-to-visit changes {format(rho(dm[kd], dw[kd]), '+.2f') if kd.sum() > 5 else 'not tested'} ({kd.sum()} pairs) "
          f"(negative: infrared brighter while the star is fainter)")

# 5b2. Control: the same medians for other stars within 60 arcsec in the same ZTF images, and the star relative to their median
NB = {}
for r in rows("ztf_neighbours.csv"):
    NB.setdefault((r["band"], r["neighbour"]), {})[int(r["visit"])] = float(r["mag"])
for b_ in "gri":
    q = np.array([[d.get(j, np.nan) for j in range(nv)] for (b1, _), d in NB.items() if b1 == b_])
    q -= np.nanmedian(q, axis=1)[:, None]
    q = q[np.nanstd(q, axis=1) < 0.02]
    m = vis[("ZTF", b_)] - np.nanmedian(q, axis=0)
    k = np.isfinite(m + D[1, 0])
    each = [rho(a[u], D[1, 0][u]) for a in q if (u := np.isfinite(a + D[1, 0])).sum() >= 8]
    r0 = rho(m[k], D[1, 0][k])
    print(f"ZTF {b_} control: {len(q)} other stars, scatter of their visit medians {1e3 * np.nanstd(q, axis=1).min():.0f}-{1e3 * np.nanstd(q, axis=1).max():.0f} mmag (median {1e3 * np.median(np.nanstd(q, axis=1)):.0f}), "
          f"rank correlation with W2 {min(each):+.2f} to {max(each):+.2f}; star minus their median: scatter {1e3 * m[k].std():.0f} mmag, {r0:+.2f}, "
          f"chance {100 * np.mean([abs(rho(m[k], rng.permutation(D[1, 0][k]))) >= abs(r0) for _ in range(4000)]):.2f} % shuffled")

# 5c. Colour of the slow visible changes, from the same visit means
tls = lambda x: (lambda v: v[0] / v[1])(np.linalg.svd(x - x.mean(0), full_matrices=False)[2][0])
for a, b_, ism in (("g", "r", 1.40), ("r", "i", 1.35), ("g", "i", 1.89)):
    p = np.c_[vis[("ZTF", a)], vis[("ZTF", b_)]]
    p = p[np.isfinite(p).all(1)]
    bs = np.percentile([tls(p[i]) for i in rng.integers(0, len(p), (1000, len(p)))], [16, 84])
    print(f"ratio of slow changes {a}/{b_}: {tls(p):.2f} ({bs[0]:.2f}-{bs[1]:.2f}, 68 %); ordinary interstellar dust gives about {ism:.2f}")


# 5d. Periods between 2 and 60 days after removing a running median (+-60 days). Shuffled data give the chance level; Gaia transits less than
#     a day apart are averaged first because they are not independent
def gain(t, m, f, w=None):
    """Drop in (weighted) squared residuals when a sine of each frequency is added to a constant."""
    w = np.ones(t.size) if w is None else w
    y = m - (w * m).sum() / w.sum()
    out_ = np.empty(f.size)
    for k in range(0, f.size, 2000):
        x = 2 * np.pi * np.outer(f[k:k + 2000], t)
        c_, s_ = np.cos(x), np.sin(x)
        c_ -= (c_ @ w)[:, None] / w.sum()
        s_ -= (s_ @ w)[:, None] / w.sum()
        yc, ys, cc, ss, cs = c_ @ (w * y), s_ @ (w * y), (c_ * c_) @ w, (s_ * s_) @ w, (c_ * s_) @ w
        out_[k:k + 2000] = (ss * yc**2 + cc * ys**2 - 2 * cs * yc * ys) / (cc * ss - cs**2)
    return out_


power = lambda t, m, f: gain(t, m, f) / ((m - m.mean()) ** 2).sum()
fr = np.linspace(1 / 60, 1 / 2, 24000)
for key in (("Gaia", "G"), ("ZTF", "g"), ("ZTF", "r"), ("ZTF", "i")):
    d = L[key]
    grp = np.r_[0, np.cumsum(np.diff(d[:, 0]) > (1 if key[0] == "Gaia" else 0))]
    d = np.array([d[grp == i].mean(0) for i in range(grp[-1] + 1)])
    m = d[:, 1] - np.array([np.median(d[abs(d[:, 0] - t) < 60, 1]) for t in d[:, 0]])
    pw = power(d[:, 0], m, fr)
    ch = max(power(d[:, 0], rng.permutation(m), fr[::3]).max() for _ in range(20))
    print(f"period {key[0]} {key[1]}, {len(d)} independent points: best {1 / fr[pw.argmax()]:.1f} d explains {100 * pw.max():.1f} % of the scatter (best of 20 shuffled series {100 * ch:.1f} %)")

# 6. TESS (QLP light curves), 2-hour medians relative to the 97th percentile of each sector
T = np.array([[float(r[k]) for k in ("sector", "mjd", "flux_over_bright_level")] for r in rows("tess_2h.csv")])
for s in np.unique(T[:, 0]):
    t, x = T[T[:, 0] == s][:, 1:].T
    print(f"TESS sector {s:.0f} (year {yr(t[0]):.2f}): {len(x)} points, faintest {x.min():.3f}, scatter {100 * x.std():.2f} %")

# 7. Unrelated AllWISE sources that could imitate the excess, with the bare star from G and, as a check, from W1
val = lambda r, k: float(r[k]) if r[k] else np.nan
FL = rows("allwise_fields.csv")
area = P["background_area_deg2"]
for nme, b0 in (("G", B0), ("W1", W1 + 0.02)):
    m1, m2, m3 = (mag(b_, flux(b_, o) - flux(b_, b)) for b_, o, b in ((1, W1, b0), (2, W2, b0 - n12), (3, W3, b0 - n13)))
    hit = [r for r in FL if abs(val(r, "w3") - m3) < 0.4 and abs(val(r, "w2") - m2) < 0.4 and (nme == "W1" and val(r, "w1") > W1 + 1 or abs(val(r, "w1") - m1) < 0.6)]
    up = {0: 3.0, 1: 4.74, 2: 6.30, 3: 7.75, 4: 9.15}.get(len(hit), len(hit) + 2 * len(hit) ** 0.5 + 2)
    print(f"background, bare star from {nme}: excess W1 {m1:.2f}, W2 {m2:.2f}, W3 {m3:.2f}; {len(hit)} of {len(FL)} similar sources in {area:.0f} deg2 match; among {P['n_search']} stars expected "
          + ", ".join(f"{len(hit) / area * np.pi * s**2 / 3600**2 * P['n_search']:.4f} (95 % limit {up / area * np.pi * s**2 / 3600**2 * P['n_search']:.4f}) within {s} arcsec" for s in (0.3, 0.6)))

# 8. Fractional luminosity (model, good to about 20 %): star as a blackbody at the catalogue temperature tied to 2MASS J (A_J = 0.09 mag;
#    a blackbody tied there exceeds the luminosity of a normal G star by 9 %), dust as two blackbodies through the WISE excess of 2010
star = 1.594e6 * 10 ** (-0.4 * (P["j"] - 0.09)) / bb(1.235, P["teff"]) * P["teff"] ** 4 / 1.09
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

# 9. The star: luminosity and radius from Gaia G with the DR4 parallax, reddening from the TESS Input Catalog (A_G = 2.6 E(B-V)),
#    bolometric correction from Andrae et al. 2018, equation 7
dT = P["teff"] - 5772.0
bc = 0.06 + 6.731e-5 * dT - 6.647e-8 * dT**2 + 2.859e-11 * dT**3 - 7.197e-15 * dT**4
dist = 1000 / P["plx_dr4"]
for ebv in (P["e_bv"], P["e_bv"] + 0.05):
    MG = P["g"] - 5 * np.log10(dist / 10) - 2.6 * ebv
    lum = 10 ** (0.4 * (4.74 - MG - bc))
    print(f"star: distance {dist:.0f} pc, E(B-V) {ebv:.2f}: M_G {MG:.2f}, luminosity {lum:.1f} Lsun, radius {lum**0.5 * (5772 / P['teff'])**2:.1f} Rsun; "
          f"blackbody grains of 1100 and 320 K would sit at {lum**0.5 * (278 / 1100)**2:.2f} and {lum**0.5 * (278 / 320)**2:.1f} au")

#     If the star were still contracting towards the main sequence: energy released so far, 3/7 G M^2 / R for a convective star, divided by
#     today's luminosity, gives its rough age (31.4 million years for solar values of G M^2 / (R L))
lum = 10 ** (0.4 * (4.74 - (P["g"] - 5 * np.log10(dist / 10) - 2.6 * P["e_bv"]) - bc))
rad = lum**0.5 * (5772 / P["teff"]) ** 2
print("  rough age if still contracting: " + ", ".join(f"{3 / 7 * 31.4 * m_**2 / (rad * lum):.0f} million years for {m_} Msun" for m_ in (1.2, 1.5, 1.8)))

# 10. Height above the Galactic plane and time since the star was last within 100 pc of it. Motion perpendicular to the plane in the
#     field of Kuijken & Gilmore 1989 (surface density 48 +- 5 Msun/pc2, scale 180-300 pc, halo 0.005-0.015 Msun/pc3), Sun at +20 pc
G_, MYR = 4.30091e-3, 1.02269                             # pc/Msun (km/s)^2; 1 km/s = 1.0227 pc/Myr
ra, de = np.radians([P["ra"], P["dec"]])
pole = np.array([-0.8676661490, -0.1980763734, 0.4559837762])
sinb = pole @ [np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)]
ga, gd = pole @ [-np.sin(ra), np.cos(ra), 0], pole @ [-np.sin(de) * np.cos(ra), -np.sin(de) * np.sin(ra), np.cos(de)]
n_ = 3000
dd = 1000 / rng.normal(P["plx_dr4"], max(P["e_plx_dr4"], 0.02), n_)
z = dd * sinb + 20
w = 4.74e-3 * dd * (P["pmra"] * ga + P["pmdec"] * gd) + rng.normal(P["rv_dr4"], max(P["e_rv_dr4"], 0.5), n_) * sinb + 7.25
sg, sc, hl = rng.normal(48, 5, n_), rng.uniform(180, 300, n_), rng.uniform(0.005, 0.015, n_)
acc = lambda z: -2 * np.pi * G_ * (sg * z / np.sqrt(z * z + sc * sc) + 2 * hl * z)
print(f"height: {np.median(z):.0f} pc from the plane (negative: south), vertical velocity {np.median(w):.1f} +- {w.std():.1f} km/s")
v, gas = -w, np.full(n_, np.nan)
for i in range(1500):
    v = v + 0.05 * MYR * acc(z)
    z = z + 0.1 * MYR * v
    v = v + 0.05 * MYR * acc(z)
    k = np.isnan(gas) & (abs(z) < 100)
    gas[k] = 0.1 * (i + 1)
print("last within 100 pc of the plane {1:.0f} million years ago ({0:.0f}-{2:.0f} at 95 %)".format(*np.nanpercentile(gas, [2.5, 50, 97.5])))

# 11. Gaia DR4 radial velocities: excess scatter, best period against shuffled series, and the smallest half-amplitude of a companion
#     on a 10-day circular orbit that would have stood out in 95 % of cases
t, y, e = np.array([[float(r[k]) for k in ("mjd", "rv_km_s", "error_km_s")] for r in rows("gaia_rv.csv")]).T
w = 1 / e**2
res = (y - (w * y).sum() / w.sum()) / e
far = abs(res) > 3
chi = lambda k: (w[k] * (y[k] - (w[k] * y[k]).sum() / w[k].sum()) ** 2).sum()
print(f"radial velocities: {t.size} in {np.ptp(t) / 365.25:.1f} years, robust scatter {mad(y):.1f} km/s, median error {np.median(e):.1f} km/s; "
      f"chi2 {chi(res < 99):.0f} for {t.size - 1} degrees of freedom, {chi(~far):.0f} for {(~far).sum() - 1} without the {far.sum()} single values beyond 3 sigma")
f = np.arange(1 / np.ptp(t), 1 / 0.35, 0.25 / np.ptp(t))
g = gain(t, y, f, w)
null = np.array([gain(t, y[i], f, w[i]).max() for i in (rng.permutation(t.size) for _ in range(60))])
print(f"  best period {1 / f[g.argmax()]:.2f} d, reached or exceeded by {100 * np.mean(null >= g.max()):.0f} % of 60 shuffled series")
for K in np.arange(4, 40, 1.0):
    hit = 0
    for ph in rng.uniform(0, 2 * np.pi, 200):
        i = rng.permutation(t.size)
        hit += gain(t, y[i] + K * np.sin(2 * np.pi * t / 10 + ph), np.array([0.1]), w[i])[0] > np.percentile(null, 99)
    if hit >= 190:
        break
print(f"  a companion with a 10-day orbit would stand out from about {K:.0f} km/s")

# 12. Measured elsewhere and only repeated here: H-alpha from the Gaia DR3 low-resolution spectra (pseudo-equivalent width, positive in
#     absorption) and positions from WISE images and the unWISE time-domain catalogue against neighbouring stars
h = [10 * x for x in P["halpha_nm"]]
print(f"H-alpha, Gaia DR3: {h[0]:.2f} +- {h[1]:.2f} Angstrom, {h[2]:.2f} expected from the stellar model")
print("offsets from the star (arcsec): " + ", ".join(f"{k} {v[0]}" + (f" +- {v[1]}" if v[1] else "") for k, v in P["positions_arcsec"].items()))
print(f"  0.1 arcsec at this distance correspond to {0.1 * dist:.0f} au")
