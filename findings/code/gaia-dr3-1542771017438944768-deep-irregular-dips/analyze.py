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
#    The star is dimmed most of the time, so the bare star is not taken from G. Two estimates: from 2MASS K, and from W1.
#    Both contain some dust light or dimming, so they bracket the excess only roughly.
W1, W2, W3, W4 = (P[k] for k in ("w1", "w2", "w3", "w4"))
c = np.array([[float(r[k]) for k in ("w1", "w2", "w3")] for r in rows("comparison_stars.csv")])
c12, c13 = c[:, 0] - c[:, 1], c[:, 0] - c[:, 2]
print(f"colours: W1-W2 {W1 - W2:.3f} against {np.median(c12[:200]):.3f}, W1-W3 {W1 - W3:.2f} against {np.median(c13[:200]):.2f}; "
      f"of {len(c)} nearest stars {int((c12 >= W1 - W2).sum())} are as red in W1-W2 and {int((c13 >= W1 - W3).sum())} in W1-W3")
n12, n13 = np.median(c12[:200]), np.median(c13[:200])
for nme, b1 in (("W1", W1), ("K (K - W1 = 0.05 assumed)", P["k"] - 0.05)):
    b = (b1, b1 - n12, b1 - n13, b1 - n13)
    print(f"  bare star from {nme}: brightness against the bare star W1 {10 ** (0.4 * (b[0] - W1)):.2f}, W2 {10 ** (0.4 * (b[1] - W2)):.2f}, "
          f"W3 {10 ** (0.4 * (b[2] - W3)):.1f}, W4 {10 ** (0.4 * (b[3] - W4)):.0f} times (W4 S/N {1.0857 / P['e_w4']:.1f})")

# 2. SPHEREx DR1: stellar spectrum from the running median of the control stars, one constant and one slope term
S = {}
for r in rows("spherex_photometry.csv"):
    S.setdefault(r["star"], []).append([float(r[k]) for k in ("wavelength_um", "flux_mjy", "error_mjy")])
S = {n: np.array(v).T for n, v in S.items()}
GRID = np.r_[np.arange(0.76, 2.4, 0.03), np.arange(2.4, 5.02, 0.06)]


def design(l):
    return np.c_[np.ones(l.size), l**-1.7]


def star_model(name, cut=1.7):                           # hot dust already contributes near 2 um, so only shorter wavelengths define the star
    ctrl = [(S[n][0], np.log(S[n][1] / bb(S[n][0], 5400.0))) for n in S if n not in (name, "target")]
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
    p = fit(l, np.log(f / bb(l, 5400.0)))
    return l, f, bb(l, 5400.0) * np.exp(np.interp(l, GRID, tmpl) + design(l) @ p)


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
sd = np.array([max(mad(x[np.isfinite(x)]), 0.01) for x in ctrl.T])      # robust: one control has a corrupted exposure at 3.67 um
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
for a, b_, ism in (("g", "r", 1.40), ("r", "i", 1.35)):
    A, B = L[("ZTF", a)], L[("ZTF", b_)]
    j = [int(abs(B[:, 0] - t).argmin()) for t in A[:, 0]]
    p = np.array([(m, B[k, 1]) for (t, m), k in zip(A, j) if abs(B[k, 0] - t) < 0.6])
    tls = lambda x: (lambda v: v[0] / v[1])(np.linalg.svd(x - x.mean(0), full_matrices=False)[2][0])
    bs = [tls(p[i]) for i in rng.integers(0, len(p), (1000, len(p)))]
    print(f"dimming ratio {a}/{b_}: {tls(p):.3f} +- {np.std(bs):.3f} ({len(p)} nights); ordinary interstellar dust gives about {ism:.2f}")

# 5c. Periods between 1.05 and 100 days after removing yearly medians. Shuffled data give the chance level
def power(t, m, f):
    y = m - m.mean()
    P_ = np.empty(f.size)
    for k in range(0, f.size, 2000):
        w = 2 * np.pi * np.outer(f[k:k + 2000], t)
        c_, s_ = np.cos(w), np.sin(w)
        c_ -= c_.mean(1, keepdims=True)
        s_ -= s_.mean(1, keepdims=True)
        yc, ys, cc, ss, cs = c_ @ y, s_ @ y, (c_ * c_).sum(1), (s_ * s_).sum(1), (c_ * s_).sum(1)
        P_[k:k + 2000] = (ss * yc**2 + cc * ys**2 - 2 * cs * yc * ys) / (cc * ss - cs**2) / (y @ y)
    return P_


fr = np.linspace(1 / 100, 1 / 1.05, 24000)
for key in (("ZTF", "g"), ("ZTF", "r"), ("ZTF", "i"), ("ASAS-SN", "V")):
    d = L[key]
    season = np.floor((d[:, 0] - 58000) / 365.25)
    m = d[:, 1] - np.array([np.median(d[season == s, 1]) for s in season])
    pw = power(d[:, 0], m, fr)
    ch = max(power(d[:, 0], rng.permutation(m), fr[::3]).max() for _ in range(20))
    print(f"period {key[0]} {key[1]}: {1 / fr[pw.argmax()]:.2f} d, explains {100 * pw.max():.0f} % of the scatter (best of 20 shuffled series {100 * ch:.0f} %)")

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

# 7. Unrelated AllWISE sources that could imitate the excess, bare star from K. SPHEREx, scaled at 0.8-2.35 um in the same
#    months, shows +45 % at 3.25 um, so the source would also have to supply part of W1. A star behind a grey dip in 2MASS
#    would move W1, hence the wide limit there
val = lambda r, k: float(r[k]) if r[k] else np.nan
FL = rows("allwise_fields.csv")
b0 = P["k"] - 0.05
m1, m2, m3 = (mag(b_, flux(b_, o) - flux(b_, b)) for b_, o, b in ((1, W1, b0), (2, W2, b0 - n12), (3, W3, b0 - n13)))
hit = [r for r in FL if abs(val(r, "w3") - m3) < 0.4 and abs(val(r, "w2") - m2) < 0.4 and abs(val(r, "w1") - m1) < 0.6]
up = {0: 3.0, 1: 4.74, 2: 6.30, 3: 7.75, 4: 9.15}.get(len(hit), len(hit) + 2 * len(hit) ** 0.5 + 2)
area = P["background_area_deg2"]
print(f"background: excess W1 {m1:.2f}, W2 {m2:.2f}, W3 {m3:.2f}; {len(hit)} of {len(FL)} similar sources in {area:.0f} deg2 match; among {P['n_search']} stars expected "
      + ", ".join(f"{len(hit) / area * np.pi * s**2 / 3600**2 * P['n_search']:.3f} (95 % limit {up / area * np.pi * s**2 / 3600**2 * P['n_search']:.3f}) within {s} arcsec" for s in (0.3, 0.6)))
