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

# 2b. AllWISE (2010) against the bare star. Two estimates of the bare star: from Gaia G and the colours of the 200 most similar stars, and from the
#     SPHEREx star model of part 2, which rests on wavelengths below 1.7 um, divided by the SPHEREx to 2MASS ratio in J and H
W1, W2, W3, W4 = (P[k] for k in ("w1", "w2", "w3", "w4"))
c = np.array([[float(r[k]) for k in ("g", "w1", "w2", "w3")] for r in rows("comparison_stars.csv")])
cg, c12, c13 = c[:, 0] - c[:, 1], c[:, 1] - c[:, 2], c[:, 1] - c[:, 3]
n12, n13 = np.median(c12[:200]), np.median(c13[:200])
print(f"colours: W1-W2 {W1 - W2:.3f} against {n12:.3f}, W1-W3 {W1 - W3:.2f} against {n13:.2f}; "
      f"of {len(c)} nearest stars {int((c12 >= W1 - W2).sum())} are as red in W1-W2 and {int((c13 >= W1 - W3).sum())} in W1-W3")
l, f, m = star_model("target")
o = np.argsort(l)
ratio = [np.median((f / m)[(l > a) & (l < b)]) * np.interp(x, l[o], m[o]) / (1e3 * z * 10 ** (-0.4 * P[k])) for a, b, x, z, k in ((1.16, 1.32, 1.235, 1594, "j"), (1.52, 1.70, 1.662, 1024, "h"))]
print(f"SPHEREx to 2MASS flux ratio: J {ratio[0]:.2f}, H {ratio[1]:.2f}")
S46 = np.interp(LAM[2], l[o], m[o]) / np.mean(ratio)
B0 = P["g"] - np.median(cg[:200])
BG = (B0, B0 - n12, B0 - n13, B0 - n13)
b2 = mag(2, S46)
BARE = (b2 + n12, b2, b2 + n12 - n13, b2 + n12 - n13)
for nme, b in (("G", BG), ("SPHEREx", BARE)):
    print(f"  bare star from {nme}: W1 {b[0]:.2f}; brightness against the bare star "
          + ", ".join(f"W{i} {10 ** (0.4 * (x - y)):.{0 if i == 4 else 1}f}" for i, x, y in zip((1, 2, 3, 4), b, (W1, W2, W3, W4))) + f" times (W4 S/N {1.0857 / P['e_w4']:.1f})")

# 3. Position: AllWISE (mean epoch 2010.56) against the Gaia position moved there. The infrared light is mostly extra light, so its centre shows where that light comes from
yrs = 2010.56 - 2016.0
dx = (P["ra_allwise"] - P["ra"]) * np.cos(np.radians(P["dec"])) * 3600 - P["pm_ra"] * yrs / 1e3
dy = (P["dec_allwise"] - P["dec"]) * 3600 - P["pm_dec"] * yrs / 1e3
part = [1 - 10 ** (-0.4 * (b - m)) for b, m in ((BARE[0], W1), (BARE[1], W2))]
print(f"AllWISE position {np.hypot(dx, dy):.2f} arcsec from the star (error {P['e_pos_allwise']:.2f} per axis); extra light is {100 * part[0]:.0f} % of W1 and {100 * part[1]:.0f} % of W2; "
      f"12 um image centre, measured separately: {P['offset_12um_arcsec']:.2f} arcsec (error {P['e_offset_12um_per_axis']:.2f} per axis)")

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
q0 = slope(f1, f2)
small = lambda q: temp(q * LAM[2] / LAM[1])             # grains much smaller than the wavelength radiate like a blackbody times 1/wavelength
print(f"variable flux dF(W2)/dF(W1) {q0:.2f} ({boot[0]:.2f}-{boot[1]:.2f} at 95 %), r {np.corrcoef(f1, f2)[0, 1]:.2f}: blackbody {temp(q0):.0f} K ({temp(boot[1]):.0f}-{temp(boot[0]):.0f} K); "
      f"small grains (emissivity 1/wavelength) {small(q0):.0f} K ({small(boot[1]):.0f}-{small(boot[0]):.0f} K)")
tr = [np.polyfit(year[np.isfinite(D[b_, 0])], D[b_, 0][np.isfinite(D[b_, 0])], 1)[0] * 1e4 for b_ in (0, 1)]
print(f"  linear trend over ten years: W1 {tr[0]:+.0f} mmag, W2 {tr[1]:+.0f} mmag; W2 range as a share of the dust light {100 * (10 ** (0.4 * (np.nanmax(D[1, 0]) - np.nanmin(D[1, 0]))) - 1) / part[1]:.0f} %")

# 5. Visible light: Gaia DR4 transits, nightly ASAS-SN and ZTF medians, and Kepler K2 campaign 16
yr = lambda t: 2000 + (t - 51544.5) / 365.25
val = lambda r, k: float(r[k]) if r[k] else np.nan
GA = np.array([[val(r, k) for k in ("mjd", "g", "bp", "rp")] for r in rows("gaia_epochs.csv")])
print(f"Gaia G: {len(GA)} transits {yr(GA[0, 0]):.1f}-{yr(GA[-1, 0]):.1f}, {np.nanmin(GA[:, 1]):.2f}-{np.nanmax(GA[:, 1]):.2f} mag (range {np.nanmax(GA[:, 1]) - np.nanmin(GA[:, 1]):.2f}), scatter {1e3 * np.nanstd(GA[:, 1]):.0f} mmag")
q = GA[np.isfinite(GA).all(1)][:, 2:]
tls = lambda x: (lambda v: v[1] / v[0])(np.linalg.svd(x - x.mean(0), full_matrices=False)[2][0])
bs = [tls(q[i]) for i in rng.integers(0, len(q), (2000, len(q)))]
print(f"  dimming ratio RP/BP {tls(q):.3f} +- {np.std(bs):.3f} ({len(q)} transits); ordinary interstellar dust gives {1 / 1.700:.2f} (Wang & Chen 2019, arXiv:1904.04575)")
L = {}
for r in rows("optical_nightly.csv"):
    L.setdefault((r["survey"], r["band"]), []).append((float(r["mjd"]), float(r["mag"])))
L = {k: np.array(v) for k, v in L.items()}
for (s, b_), d in L.items():
    q = np.percentile(d[:, 1], [2, 5, 50, 95])
    print(f"{s} {b_}: {len(d)} nights {yr(d[0, 0]):.1f}-{yr(d[-1, 0]):.1f}, median {q[2]:.2f}, 5-95 % range {q[1]:.2f}-{q[3]:.2f}, faintest {d[:, 1].max() - q[0]:.2f} mag below the bright level (2nd percentile)")
K = np.array([[float(r[k]) for k in ("mjd", "flux_over_bright_level")] for r in rows("k2_c16_2h.csv")])
u = np.interp(np.arange(K[0, 0], K[-1, 0], 1 / 12), K[:, 0], K[:, 1])
u = (u - np.polyval(np.polyfit(np.arange(u.size), u, 2), np.arange(u.size))) * np.hanning(u.size)
pw = abs(np.fft.rfft(u)) ** 2
fq = np.fft.rfftfreq(u.size, 1 / 12)
print(f"K2 campaign 16 (MJD {K[0, 0]:.0f}-{K[-1, 0]:.0f}, {yr(K[0, 0]):.1f}): 1-99 % range {100 * (np.percentile(K[:, 1], 99) - np.percentile(K[:, 1], 1)):.0f} % of the bright level, faintest {K[:, 1].min():.2f}; "
      f"{100 * pw[(fq > 1 / 40) & (fq < 1 / 3)].sum() / pw[1:].sum():.0f} % of the variation at time scales of 3-40 days")

# 5b. Visible against infrared light: medians within 45 days of each NEOWISE visit, Spearman rank correlation with W2.
#     Gaia (2014-2019) and ZTF g (2018-2024) are joined through their common visits
tn = np.array([51544.5 + (y - 2000) * 365.25 for y in year])
win = lambda t, m, need: np.array([np.nanmedian(m[k]) if (k := abs(t - x) < 45).sum() >= need else np.nan for x in tn])
ga, zt, asn = win(GA[:, 0], GA[:, 1], 2), win(*L[("ZTF", "g")].T, 3), win(*L[("ASAS-SN", "V")].T, 4)
k = np.isfinite(ga + zt)
off = zt[k] - ga[k]
join = np.where(np.isfinite(zt), zt - np.mean(off), ga)
print(f"ZTF g - Gaia G at {k.sum()} common visits: {np.mean(off):.3f} +- {np.std(off, ddof=1) / k.sum() ** 0.5:.3f} mag")
rank = lambda x: np.argsort(np.argsort(x)).astype(float)
rho = lambda x, y: np.corrcoef(rank(x), rank(y))[0, 1]
lin = lambda x, t: x - np.polyval(np.polyfit(t, x, 1), t)
for nme, m in (("Gaia G", ga), ("ASAS-SN V", asn), ("ZTF g", zt), ("Gaia and ZTF joined", join)):
    k = np.isfinite(m + D[1, 0])
    x, y, t_ = m[k], D[1, 0][k], tn[k]
    out = []
    for a, b in ((x, y), (lin(x, t_), lin(y, t_))):
        r0 = rho(a, b)
        mixed = np.mean([abs(rho(a, rng.permutation(b))) >= abs(r0) for _ in range(4000)])
        shifted = np.mean([abs(rho(a, np.roll(q, j))) >= abs(r0) for q in (b, b[::-1]) for j in range(k.sum())][1:])
        out.append(f"{r0:+.2f} (chance {100 * mixed:.1f} % shuffled, {100 * shifted:.0f} % shifted)")
    print(f"visible against W2, {nme}: {k.sum()} visits, rank correlation {out[0]}; without linear trends {out[1]} (negative: infrared brighter while the star is fainter)")
sim = [rho(np.where(np.isfinite(zt), zt - np.mean(off) - e, ga)[np.isfinite(join + D[1, 0])], D[1, 0][np.isfinite(join + D[1, 0])]) for e in rng.normal(0, np.std(off, ddof=1) / len(off) ** 0.5, 1000)]
print(f"  joined series with the offset varied within its error: {np.percentile(sim, 2.5):+.2f} to {np.percentile(sim, 97.5):+.2f}")

# 6. Spectra. GALAH DR3 (R = 28,000, January 2017, normalised, already at the star's velocity): H-alpha and lithium. LAMOST (R = 1,800): H-alpha in 2014 and 2019
Y = np.array([[float(r[k]) for k in ("wavelength_a", "flux_normalised")] for r in rows("galah_2017.csv")])
v = (Y[:, 0] / 6562.80 - 1) * 299792.458 + 1.4         # -1.4 km/s from ten narrow metal lines
k = abs(v) < 950
v, h = v[k], Y[k, 1]
sm = lambda a, b: h[(v >= a) & (v < b)].mean()
print(f"GALAH H-alpha: core {h[abs(v) < 15].min():.2f}; flux at -300 to -120 km/s {sm(-300, -120):.2f}, at +120 to +300 km/s {sm(120, 300):.2f}; highest blue-side 20 km/s mean {max(sm(x, x + 20) for x in range(-300, -60, 10)):.2f}")
edge = [x for x in range(60, 600, 20) if sm(x, x + 40) < sm(-x - 40, -x) - 0.05]
print(f"  red side stays at least 5 % below the mirrored blue side out to +{max(edge) + 40} km/s")
w_, y_ = Y[abs(Y[:, 0] - 6707.84) < 14].T
w_ = w_ * (1 + 1.4 / 299792.458)


def width(c0, d=0.8):
    x = w_ - c0
    k = (abs(x) > d + 0.5) & (abs(x) < d + 6)
    z = y_ / np.polyval(np.polyfit(x[k], y_[k], 1), x)
    i = abs(x) < d
    return 1e3 * (1 - z[i]).sum() * np.gradient(w_).mean(), 1e3 * np.std(z[k]) * (2 * i.sum()) ** 0.5 * np.gradient(w_).mean()


print("GALAH lithium 6707.8 A: equivalent width %.0f +- %.0f mA" % width(6707.84))
A_ = {}
for r in rows("lamost_halpha.csv"):
    A_.setdefault(r["date"], []).append((float(r["velocity_km_s"]), float(r["flux_normalised"])))
g_ = np.arange(120, 301, 10)
LC = rows("lamost_comparison.csv")
early = ("F0", "F2", "F3", "F4", "F5", "F6")
con = np.array([[float(r[k]) for k in ("blue_flux", "red_flux")] for r in LC if r["obsid"] != "target"])
ef = np.array([[float(r[k]) for k in ("blue_flux", "red_flux")] for r in LC if r["obsid"] != "target" and r["spectral_type"] in early])
for d_, x in A_.items():
    x = np.array(x).T
    b_, r_ = np.interp(-g_[::-1], *x).mean(), np.interp(g_, *x).mean()
    print(f"LAMOST {d_}: H-alpha flux at 120-300 km/s, blue side {b_:.3f}, red side {r_:.3f}, red minus blue {r_ - b_:+.3f}")
d_ = con[:, 1] - con[:, 0]
print(f"  same quantity in {len(con)} Pleiades and Praesepe stars of types F0 to G9: red minus blue median {np.median(d_):+.3f}, scatter {mad(d_):.3f}, range {d_.min():+.3f} to {d_.max():+.3f}")
print(f"  {len(ef)} of them of types F0 to F6: blue side {np.median(ef[:, 0]):.2f} (scatter {mad(ef[:, 0]):.2f}), red side {np.median(ef[:, 1]):.2f} (scatter {mad(ef[:, 1]):.2f})")
for cl in ("Pleiades", "Praesepe"):
    li = np.array([float(r["lithium_ew_ma"]) for r in LC if r["cluster"] == cl and r["spectral_type"] in early])
    print(f"LAMOST lithium, {cl}, types F0 to F6: {len(li)} stars, median {np.median(li):.0f} mA, scatter {mad(li):.0f} mA, range {li.min():.0f} to {li.max():.0f} mA")
print("  target: " + ", ".join(f"{float(r['lithium_ew_ma']):.0f} mA" for r in LC if r["obsid"] == "target"))

# 6b. Neighbour in the FIRST radio survey (VizieR VIII/92, J090232.3+135054, 16.25 mJy at 1.4 GHz)
x_, y_ = (15 * (9 + 2 / 60 + 32.374 / 3600) - P["ra"]) * np.cos(np.radians(P["dec"])) * 3600, (13 + 50 / 60 + 54.12 / 3600 - P["dec"]) * 3600
print(f"FIRST radio source: {np.hypot(x_, y_):.1f} arcsec from the star; AllWISE position {np.hypot(x_ - dx, y_ - dy):.1f} arcsec from the radio source")

# 7. Distance, height and vertical motion: when was the star last within 100 pc of the Galactic plane?
#    Force law of Kuijken & Gilmore 1989 (disc 48 +- 5 Msun/pc2, scale height 180-300 pc, halo 0.005-0.015 Msun/pc3), Sun 20 pc above the plane moving up at 7.25 km/s
N = 4000
ra, de = np.radians(P["ra"]), np.radians(P["dec"])
pole = np.array([-0.8676661490, -0.1980763734, 0.4559837762])
sinb = pole @ [np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)]
pa = pole @ [-np.sin(ra), np.cos(ra), 0]
pd = pole @ [-np.sin(de) * np.cos(ra), -np.sin(de) * np.sin(ra), np.cos(de)]
dist = 1000 / rng.normal(P["plx_dr4"], P["e_plx_dr4"], N)
z = dist * sinb + 20
vz = 4.74047e-3 * dist * (P["pm_ra"] * pa + P["pm_dec"] * pd) + rng.normal(P["rv_galah"], P["e_rv_galah"], N) * sinb + 7.25
sig, hd, rho_h = rng.normal(48, 5, N), rng.uniform(180, 300, N), rng.uniform(0.005, 0.015, N)
acc = lambda z: -2 * np.pi * 4.30091e-3 * (sig * z / np.sqrt(z * z + hd * hd) + 2 * rho_h * z)
z0, w0, w, x, t_in, dt, kms = np.median(z), np.median(vz), -vz.copy(), z.copy(), np.full(N, np.nan), 0.1, 1.02269
for i in range(1500):
    w += 0.5 * dt * kms * acc(x)
    x += dt * kms * w
    w += 0.5 * dt * kms * acc(x)
    k = np.isnan(t_in) & (abs(x) < 100)
    t_in[k] = (i + 1) * dt
dm = 5 * np.log10(np.median(dist)) - 5
print(f"distance {np.median(dist):.0f} +- {dist.std():.0f} pc (Gaia DR4), M_G {P['g'] - dm:.2f} before extinction, {z0:.0f} pc above the plane, vertical velocity {w0:.0f} km/s; "
      f"last within 100 pc of the plane {np.nanmedian(t_in):.0f} Myr ago (95 %: {np.nanpercentile(t_in, 2.5):.0f}-{np.nanpercentile(t_in, 97.5):.0f})")

# 8. Unrelated AllWISE sources that could imitate the excess, bare star from SPHEREx and, as a check, from W1
FL = rows("allwise_fields.csv")
area = P["background_area_deg2"]
for nme, b0 in (("SPHEREx", BARE[0]), ("W1", W1 + 0.02)):
    m1, m2, m3 = (mag(b_, flux(b_, o) - flux(b_, b)) for b_, o, b in ((1, W1, b0), (2, W2, b0 - n12), (3, W3, b0 - n13)))
    hit = [r for r in FL if abs(val(r, "w3") - m3) < 0.4 and abs(val(r, "w2") - m2) < 0.4 and (nme == "W1" and val(r, "w1") > W1 + 1 or abs(val(r, "w1") - m1) < 0.6)]
    up = {0: 3.0, 1: 4.74, 2: 6.30, 3: 7.75, 4: 9.15}.get(len(hit), len(hit) + 2 * len(hit) ** 0.5 + 2)
    print(f"background, bare star from {nme}: excess W1 {m1:.2f}, W2 {m2:.2f}, W3 {m3:.2f}; {len(hit)} of {len(FL)} similar sources in {area:.0f} deg2 match; among {P['n_search']} stars expected "
          + ", ".join(f"{len(hit) / area * np.pi * s**2 / 3600**2 * P['n_search']:.4f} (95 % limit {up / area * np.pi * s**2 / 3600**2 * P['n_search']:.4f}) within {s} arcsec" for s in (0.3, 0.6)))

# 9. Fractional luminosity (model, good to about 20 %): star as a blackbody at 6600 K tied to 2MASS J (A_J = 0.03 mag; a blackbody tied there exceeds
#    the luminosity of a normal F star by 9 %), dust as two blackbodies through the WISE excess of 2010
star = 1.594e6 * 10 ** (-0.4 * (P["j"] - 0.03)) / bb(1.235, P["teff"]) * P["teff"] ** 4 / 1.09
ang2 = 1.594e-23 * 10 ** (-0.4 * (P["j"] - 0.03)) / (np.pi * 2 * 6.62607e-34 * 2.99792458e8 / (1.235e-6) ** 3 / np.expm1(14387.77 / 1.235 / P["teff"])) / 1.09    # (radius / distance)^2, SI units
rad = ang2 ** 0.5 * np.median(dist) * 3.08568e16 / 6.957e8
print(f"star: radius {rad:.1f} Rsun, luminosity {rad**2 * (P['teff'] / 5772) ** 4:.1f} Lsun from 2MASS J; from Gaia G {10 ** (-0.4 * (P['g'] - dm - 0.11 - 4.68)):.1f} Lsun (A_G 0.11 mag, solar M_G 4.68, same bolometric correction)")
lw = np.array([LAM[b] for b in (1, 2, 3, 4)])
ex = np.array([flux(b, m) - flux(b, o) for b, m, o in zip((1, 2, 3, 4), (W1, W2, W3, W4), BARE)])
er = np.array([0.1, 0.1, 0.1, 0.16]) * np.array([flux(b, m) for b, m in zip((1, 2, 3, 4), (W1, W2, W3, W4))])
fits = []
for t1 in np.arange(500, 1651, 25.0):
    for t2 in np.arange(80, 460, 20.0):
        A = np.c_[bb(lw, t1), bb(lw, t2)] / er[:, None]
        q = np.linalg.lstsq(A, ex / er, rcond=None)[0]
        if (q >= 0).all():
            fits.append((((A @ q - ex / er) ** 2).sum(), (q[0] * t1**4 + q[1] * t2**4) / star, t1, t2, q[0] * t1**4 / (q[0] * t1**4 + q[1] * t2**4)))
fits = np.array(fits)
best, near_ = fits[fits[:, 0].argmin()], fits[fits[:, 0] < fits[:, 0].min() + 1]
print(f"dust luminosity / star, WISE 2010: {best[1]:.3f} ({near_[:, 1].min():.3f}-{near_[:, 1].max():.3f}), blackbodies {best[2]:.0f} K ({near_[:, 2].min():.0f}-{near_[:, 2].max():.0f}) "
      f"and {best[3]:.0f} K ({near_[:, 3].min():.0f}-{near_[:, 3].max():.0f}), chi2 {best[0]:.2f}; hot part {100 * best[4]:.0f} % of the dust light ({100 * near_[:, 4].min():.0f}-{100 * near_[:, 4].max():.0f} %)")
