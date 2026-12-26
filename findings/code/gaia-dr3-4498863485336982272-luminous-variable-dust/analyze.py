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
#    W1 and K already contain dust light, so the bare star comes from Gaia G. The star varies by 0.1-0.2 mag in visible light,
#    so these factors are uncertain by 10-20 %.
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

# 3. SPHEREx observed 3.82-4.42 um and 4.42-5.0 um about a week apart. One blackbody temperature for both parts, separate amount of dust light
tm = np.array([float(r["mjd"]) for r in rows("spherex_photometry.csv") if r["star"] == "target"])


def step(name):
    l, f, m = star_model(name)
    x, star = f / m - 1, bb(l, P["teff"])
    parts = []
    for a, b in ((3.8, 4.42), (4.42, 5.01)):
        k = np.where((l >= a) & (l < b))[0]
        k = k[abs(x[k] - np.median(x[k])) < 0.5 * (1 + abs(np.median(x[k])))]
        parts.append(k)

    def fit(i5, i6):
        best = (np.inf,)
        for t_ in np.arange(400, 1700, 25.0):
            g = bb(l, t_) / star
            a5, a6 = ((x[i] * g[i]).sum() / (g[i] ** 2).sum() for i in (i5, i6))
            c_ = sum(((x[i] - a_ * g[i]) ** 2).sum() for i, a_ in ((i5, a5), (i6, a6)))
            if c_ < best[0]:
                best = (c_, t_, a6 / a5)
        return best[1:]
    r_ = np.random.default_rng(1)
    b_ = np.array([fit(*(r_.choice(i, len(i)) for i in parts)) for _ in range(300)])
    return fit(*parts), np.percentile(b_, [2.5, 97.5], axis=0), parts


(tb, st), lim, parts = step("target")
print(f"SPHEREx step at 4.42 um: dust light {st:.2f} times brighter in the second part ({lim[0, 1]:.2f}-{lim[1, 1]:.2f} at 95 %), common temperature {tb:.0f} K ({lim[0, 0]:.0f}-{lim[1, 0]:.0f}); "
      f"median MJD {np.median(tm[parts[0]]):.0f} and {np.median(tm[parts[1]]):.0f}")
tot = []
for n in S:
    if n != "target":
        l, f, m = star_model(n)
        a_, b_ = ((f / m)[(l >= u) & (l < v)] for u, v in ((4.1, 4.42), (4.42, 4.8)))
        if min(a_.size, b_.size) > 1:
            tot.append(np.median(b_) / np.median(a_))
print(f"  same ratio of the total light in {len(tot)} control stars: median {np.median(tot):.3f}, scatter {mad(np.array(tot)):.3f}")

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

# 5. Visible light, nightly medians
L = {}
for r in rows("optical_nightly.csv"):
    L.setdefault((r["survey"], r["band"]), []).append((float(r["mjd"]), float(r["mag"])))
L = {k: np.array(v) for k, v in L.items()}
yr = lambda t: 2000 + (t - 51544.5) / 365.25
for (s, b_), d in L.items():
    q = np.percentile(d[:, 1], [2, 5, 50, 95])
    print(f"{s} {b_}: {len(d)} nights {yr(d[0, 0]):.1f}-{yr(d[-1, 0]):.1f}, median {q[2]:.2f}, 5-95 % range {q[1]:.2f}-{q[3]:.2f}, "
          f"faintest {d[:, 1].max():.2f} = {d[:, 1].max() - q[0]:.2f} mag below the bright level (2nd percentile)")
r = L[("ZTF", "r")]
print("  ZTF r median per calendar year: " + ", ".join(f"{int(y)} {np.median(r[np.floor(yr(r[:, 0])) == y, 1]):.2f}" for y in np.unique(np.floor(yr(r[:, 0])))))

# 5b. Colour of the dips: total least squares through nights with both filters
for a, b_, ism in (("g", "r", 1.40),):
    A, B = L[("ZTF", a)], L[("ZTF", b_)]
    j = [int(abs(B[:, 0] - t).argmin()) for t in A[:, 0]]
    p = np.array([(m, B[k, 1]) for (t, m), k in zip(A, j) if abs(B[k, 0] - t) < 0.6])
    tls = lambda x: (lambda v: v[0] / v[1])(np.linalg.svd(x - x.mean(0), full_matrices=False)[2][0])
    bs = [tls(p[i]) for i in rng.integers(0, len(p), (1000, len(p)))]
    print(f"dimming ratio {a}/{b_}: {tls(p):.3f} +- {np.std(bs):.3f} ({len(p)} nights); ordinary interstellar dust gives about {ism:.2f}")

# 5c. Visible against infrared light: ZTF g and ASAS-SN V within 45 days of each NEOWISE visit, Spearman rank correlation.
#     Chance level twice: shuffled infrared data, and cyclically shifted or time-reversed data, which keep their slow variation
vis = {}
tn = np.array([51544.5 + (y - 2000) * 365.25 for y in year])
for key, need in ((("ASAS-SN", "V"), 4), (("ZTF", "g"), 3), (("ZTF", "r"), 3)):
    d = L[key]
    vis[key] = np.array([np.median(d[k, 1]) if (k := abs(d[:, 0] - t) < 45).sum() >= need else np.nan for t in tn])
a, z_ = vis[("ASAS-SN", "V")], vis[("ZTF", "g")]
u = np.isfinite(a + z_)
vis[("ASAS-SN and ZTF", "V/g joined")] = np.where(np.isfinite(z_), z_ - np.median(z_[u] - a[u]), a) if u.any() else a
rank = lambda x: np.argsort(np.argsort(x)).astype(float)
rho = lambda x, y: np.corrcoef(rank(x), rank(y))[0, 1]
for key, m in vis.items():
    k = np.isfinite(m + D[1, 0])
    x, y = m[k], D[1, 0][k]
    r0 = rho(x, y)
    mixed = np.mean([abs(rho(x, rng.permutation(y))) >= abs(r0) for _ in range(4000)])
    shifted = np.mean([abs(rho(x, np.roll(q, j))) >= abs(r0) for q in (y, y[::-1]) for j in range(k.sum())][1:])
    print(f"visible against W2, {key[0]} {key[1]}: {k.sum()} visits, rank correlation {r0:+.2f}, chance {100 * mixed:.1f} % shuffled, {100 * shifted:.0f} % shifted "
          f"(negative: infrared brighter while the star is fainter)")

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

# 8. Fractional luminosity (model, good to about 20 %): star as a blackbody at the catalogue temperature tied to 2MASS J (A_J = 0.10 mag;
#    a blackbody tied there exceeds the luminosity of a normal G star by 9 %), dust as two blackbodies through the WISE excess of 2010
star = 1.594e6 * 10 ** (-0.4 * (P["j"] - 0.10)) / bb(1.235, P["teff"]) * P["teff"] ** 4 / 1.09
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

# SPHEREx epochs: the step at 4.42 um exists only in March 2026
E = [(float(r["wavelength_um"]), float(r["mjd"]), float(r["flux_mjy"])) for r in rows("spherex_epochs.csv") if r["star"] == "target"]
for name, a, b in (("Aug-Sep 2025", 60900, 60930), ("17-19 Mar 2026", 61110, 61121), ("22-30 Mar 2026", 61121, 61132), ("Apr-May 2026", 61150, 61172), ("Aug-Sep 2026", 61260, 61290)):
    print("spherex epoch " + name + ":", ", ".join(f"{lo}-{hi} um {np.median(v):.2f} mJy ({len(v)})" for lo, hi in ((1.1, 1.6), (3.9, 4.4), (4.45, 4.95)) if (v := [f for l, t, f in E if a <= t < b and lo < l < hi])))
