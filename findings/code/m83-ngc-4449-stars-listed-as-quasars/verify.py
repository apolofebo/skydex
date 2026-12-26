#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder. Standard library only, a few seconds."""
import csv, math, os, sys
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
def table(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
bad = 0
def check(text, ok):
    global bad
    bad += not ok
    print(("ok    " if ok else "WRONG ") + text)
near = lambda x, y, d: abs(x - y) <= d
C = 299792.458
N4449, M83 = "J122809.11+440640.3", "J133654.85-294815.3"
INFO = {r["star"]: r for r in table("stars.csv")}

# ---- 1. What Gaia says
for s, z3, z4 in ((N4449, 4.396, 1.624), (M83, 4.350, 1.360)):
    r = INFO[s]
    check(f"{s}: Gaia redshift {z3:.3f} (DR3) and {z4:.3f} (DR4), quasar probability above 0.99 in both", near(float(r["redshift_gaia_dr3"]), z3, .0006) and near(float(r["redshift_gaia_dr4"]), z4, .0006) and min(float(r["quasar_probability_gaia_dr3"]), float(r["quasar_probability_gaia_dr4"])) > .99)
line = [121.567 * (1 + float(r["redshift_gaia_dr3"])) for r in INFO.values()]
check("DR3 redshifts put Lyman alpha at 650 and 656 nm, close to H alpha at 656 to 657 nm", near(min(line), 650.4, .1) and near(max(line), 655.9, .1))
check("336 nm would be 62 to 63 nm at redshift 4.35 to 4.40, far beyond the Lyman limit at 91.2 nm; at redshift 1.360 (M83 star, DR4) magnesium (279.9 nm) falls on 660.5 nm, inside Hubble's filters for H alpha", near(335.5 / 5.396, 62.2, .1) and near(335.5 / 5.350, 62.7, .1) and near(279.9 * 2.35991, 660.5, .15))

# ---- 2. Hubble's filters
H = {(r["star"], r["date"], r["camera"][:4], r["filter"]): float(r["mag_AB"]) for r in table("hubble.csv")}
m = lambda s, d, cam, f: H[s, d, cam, f]
a04 = [m(M83, "2004-07-28", "ACS/", f) for f in ("F435W", "F555W", "F814W")]; a12 = [m(M83, "2012-08-27", "ACS/", f) for f in ("F435W", "F555W", "F814W")]
ch = [x - y for x, y in zip(a04, a12)]; print("  M83, 2004 to 2012, brighter by", [round(c, 2) for c in ch])
check("M83 star: 1.10, 1.22 and 1.49 mag brighter in 2012 than in 2004 (blue, green, near-infrared): redder when brighter by 0.39 mag", near(ch[0], 1.10, .006) and near(ch[1], 1.22, .006) and near(ch[2], 1.49, .006) and near(ch[2] - ch[0], .39, .006))
NB = table("hubble_neighbours.csv")
d = [float(r["mag_2"]) - float(r["mag_1"]) for r in NB if r["near_star"] == M83 and r["date_1"] == "2004-07-28"]
d6 = sorted(abs(x) for x in d); print(f"  {len(d)} neighbour measurements 2004 to 2012: median {median(d):+.3f}, largest {max(d, key=abs):+.2f}")
check("its neighbours: 11 of 12 comparisons agree within 0.05 mag, one differs by 0.11", len(d) == 12 and d6[-2] < .05 and near(d6[-1], .114, .002))
def width(excess, w): return (10 ** (.4 * excess) - 1) * w
c12 = (a12[1] + a12[2]) / 2; ex = c12 - m(M83, "2012-08-27", "ACS/", "F658N")
exw = m(M83, "2012-07-22", "WFC3", "F814W") - m(M83, "2012-07-22", "WFC3", "F657N")
check("M83 star, 2012: 1.1 mag brighter in F658N than beside it, 0.7 in the wider F657N: a line of about 12 to 13 nm", near(ex, 1.09, .01) and near(exw, .74, .01) and near(width(ex, 74.9), 130, 3) and near(width(exw, 121.0), 118, 3))
check("no line next door: F673N and F502N agree with F547M within 0.07 mag", abs(m(M83, "2012-08-31", "WFC3", "F673N") - m(M83, "2012-08-31", "WFC3", "F547M")) < .03 and abs(m(M83, "2012-08-31", "WFC3", "F502N") - m(M83, "2012-08-31", "WFC3", "F547M")) < .07)
c05 = (m(N4449, "2005-11-18", "ACS/", "F550M") + m(N4449, "2005-11-17", "ACS/", "F814W")) / 2; ex5 = c05 - m(N4449, "2005-11-17", "ACS/", "F658N")
check("NGC 4449 star, 2005: 0.8 mag brighter in F658N than beside it: a line of about 8 nm; 0.6 mag in F660N", near(ex5, .81, .01) and near(width(ex5, 74.9), 83, 3) and near(m(N4449, "2005-11-18", "ACS/", "F550M") - m(N4449, "2005-11-18", "ACS/", "F660N"), .63, .01))
exn = m(N4449, "2005-11-18", "ACS/", "F550M") - m(N4449, "2005-11-18", "ACS/", "F660N")
def band(c, fw, lo, hi): s = fw / 2.355; P = lambda x: .5 * (1 + math.erf(x / 2 ** .5)); return (P((hi - c) / s) - P((lo - c) / s)) / (hi - lo)
seen = (10 ** (.4 * exn) - 1) / (10 ** (.4 * ex5) - 1); broad = [band(c, 9, 658.1, 661.7) / band(c, 9, 654.6, 662.2) for c in (655, 656, 657)]
print(f"  NGC 4449: extra light per nm in F660N against F658N {seen:.2f}; one line 9 nm wide centred at 655, 656, 657 nm would give", ", ".join(f"{b:.2f}" for b in broad))
check("NGC 4449 star: a broad line, such as magnesium of a quasar at redshift 1.34 to 1.35, would fit both filters", min(broad) < seen < max(broad) and near(655 / 279.9 - 1, 1.340, .001) and near(657 / 279.9 - 1, 1.347, .001))
wide = band(660.5, 9, 650.6, 662.7) * 12.1 / (band(660.5, 9, 654.6, 662.2) * 7.6); print(f"  M83: strength in F657N over F658N {width(exw, 121.0) / width(ex, 74.9):.2f}; a line 9 nm wide at 660.5 nm would give {wide:.2f}, a narrow one 1.00")
check("M83 star: the two filters agree better with a narrow line than with broad magnesium at redshift 1.360", abs(width(exw, 121.0) / width(ex, 74.9) - 1) < abs(width(exw, 121.0) / width(ex, 74.9) - wide))
check("ultraviolet light: M83 star 20.4 at 336 nm (2012); NGC 4449 star 20.6 at 336 nm and 21.2 at 275 nm (2014)", near(m(M83, "2012-07-22", "WFC3", "F336W"), 20.38, .01) and near(m(N4449, "2014-07-09", "WFC3", "F336W"), 20.61, .01) and near(m(N4449, "2014-07-09", "WFC3", "F275W"), 21.19, .01))

# ---- 3. Gaia, DECam and ZTF
G = {}
for r in table("gaia_g.csv"): G.setdefault(r["star"], []).append((float(r["year"]), float(r["G_mag"]), float(r["error"])))
g = lambda s, a, b: median(v for y, v, _ in G[s] if a <= y < b)
f2, b2 = g(N4449, 2015.5, 2016), g(N4449, 2019, 2020)
check("Gaia, NGC 4449 star: G 20.21 (late 2015) to 19.06 (2019), 1.15 mag brighter", near(f2, 20.21, .006) and near(b2, 19.06, .006) and near(f2 - b2, 1.15, .006))
f3, b3 = g(M83, 2017, 2017.5), g(M83, 2019.7, 2020.1)
check("Gaia, M83 star: G 20.88 (early 2017) to 20.14 (winter 2019/20), 0.7 mag brighter", near(f3, 20.88, .01) and near(b3, 20.14, .015) and near(f3 - b3, .74, .02))
q = {}
for y, v, _ in G["neighbour in M83"]: q.setdefault(int(y), []).append(v)
q = [median(v) for v in q.values()]
check("a steady neighbour of like brightness in M83 stays within 0.13 mag from year to year; typical error of one crossing 0.02 to 0.04 mag", max(q) - min(q) < .131 and all(.015 < median(e for _, _, e in G[s]) < .045 for s in (N4449, M83)))
DC = table("decam_m83.csv")
for size, few in (("1", (.70, .74)), ("2", (.60, .64))):
    k = [c for c in DC[0] if c.startswith(f"mag_{size}arcsec")]; ref = k[0]; ds = []
    for c in k[3:]:
        v = [float(r[c]) - float(r[ref]) for r in DC if r["object"] != "star" and r[c] and r[ref]]; a = float(DC[0][c]) - float(DC[0][ref]) - median(v); ds.append(a); sc = 1.48 * median(abs(x - median(v)) for x in v)
    print(f"  DECam, circle of {size} arcsec, May 2013 to March 2018: star {', '.join(f'{a:+.2f}' for a in ds)} mag against {len(v)} neighbours (scatter {sc:.2f}; {sum(x - median(v) >= a for x in v)} fade as much)")
    check(f"DECam: the M83 star {few[0]:.2f} to {few[1]:.2f} mag fainter in green light, more than any neighbour", few[0] - .011 < min(ds) and max(ds) < few[1] + .011 and not any(x - median(v) >= a for x in v))
Z = {}
for r in table("ztf_ngc4449_star.csv"): Z.setdefault((r["band"], int(float(r["year"]))), []).append(float(r["mag"]))
z = {k: median(v) for k, v in Z.items()}
check("ZTF, NGC 4449 star: g 19.06 and r 18.80 in 2019; g 19.09 in 2023, 19.34 in 2024 and 19.5 in 2025 (8 measurements)", near(z["g", 2019], 19.06, .006) and near(z["r", 2019], 18.80, .006) and near(z["g", 2023], 19.09, .006) and near(z["g", 2024], 19.34, .006) and near(z["g", 2025], 19.5, .02) and len(Z["g", 2025]) == 8)
v = z["g", 2019] - .5784 * (z["g", 2019] - z["r", 2019]) - .0038 - .02   # Lupton's V from g and r, then Vega to AB
gain = m(N4449, "2005-11-10", "ACS/", "F555W") - .17 - v                   # .17 mag: light outside the 0.15 arcsec circle
check(f"NGC 4449 star: {gain:.1f} mag brighter in green light in 2019 than in Hubble's images of 2005", near(gain, 1.4, .06))

# ---- 4. Light
def suns(s, G0):
    r = INFO[s]; M = G0 - 5 * math.log10(float(r["distance_Mpc"]) * 1e5) - float(r["foreground_A_G"]); return M, 10 ** (.4 * (4.67 - M))
L = {s: suns(s, x) for s, x in ((N4449, b2), (M83, b3))}
print("  absolute G, Suns:", {s[:7]: (round(a, 1), round(b, -4)) for s, (a, b) in L.items()})
check("at their brightest in Gaia they shine with roughly 180,000 (M83) and 290,000 Suns (NGC 4449)", near(L[M83][1], 1.8e5, 1e4) and near(L[N4449][1], 2.9e5, 1e4))
check("one object alone gives at least 49% (M83, 0.74 mag) and 65% (NGC 4449, 1.15 mag) of the light", near(1 - 10 ** (-.4 * (f3 - b3)), .49, .01) and near(1 - 10 ** (-.4 * (f2 - b2)), .65, .01))

# ---- 5. X-rays: what a quasar of this brightness would show (Steffen et al. 2006, AJ 131, 2826; flat universe, H0 70, matter 0.3)
def lumdist(z):
    n = 2000; h = z / n; E_ = lambda x: 1 / math.sqrt(.3 * (1 + x) ** 3 + .7)
    return (1 + z) * C / 70 * h * (sum(E_(i * h) for i in range(1, n)) + (E_(0) + E_(z)) / 2) * 3.0857e24
def xray(mag, z):
    f = 10 ** (-.4 * (mag + 48.6)) * (550 / (1 + z) / 250) ** -.44; D = lumdist(z)
    lo = math.log10(4 * math.pi * D * D / (1 + z) * f); lx = 10 ** (lo + 2.6052 * (-.137 * lo + 2.638))
    return lx * (1 + z) / (4 * math.pi * D * D) * (1 + z) ** -.9 * 4.836e17 / 2 * 2 ** .9 * (7 ** .1 - .5 ** .1) / .1
X = {s: [xray(mag, float(INFO[s][k])) for k in ("redshift_gaia_dr4", "alternative_redshift_gaia_dr4")] for s, mag in ((N4449, 19.8), (M83, 20.0))}
print("  expected 0.5 to 7 keV flux:", {s[:7]: [f"{x:.1e}" for x in v] for s, v in X.items()})
check("a typical quasar of this brightness at Gaia's DR4 redshifts would give 2e-14 to 4e-14 erg/s/cm2", all(2.2e-14 < x < 4.2e-14 for v in X.values() for x in v))
K = {}
for r in table("chandra_neighbours.csv"): K.setdefault(r["star"], []).append((float(r["separation_arcsec"]), float(r["flux_0p5_7keV_erg_s_cm2"] or "nan"), r["catalogue_class"]))
check("the Chandra Source Catalog has nothing within 19 arcsec of either", all(min(k)[0] > 19 for k in K.values()))
faint = {s: min(f for d_, f, c in k if f == f and d_ <= 80 and c == "TRUE") for s, k in K.items()}
print("  faintest catalogued source within 80 arcsec:", {s[:7]: f"{f:.1e}" for s, f in faint.items()})
check("but lists sources some 70 or more times fainter than that within 80 arcsec of each", all(70 * faint[s] < min(X[s]) for s in faint))

# ---- 6. Gaia's own low-resolution spectra
W = {r["source"]: r for r in table("gaia_line_test.csv")}
check("Gaia's spectra: extra light at H alpha 3.5 times its error for the M83 star (13 +- 4 nm), only 1.5 times for NGC 4449 (2 +- 1 nm)", near(float(W[M83]["height_over_error"]), 3.46, .05) and near(float(W[M83]["equivalent_width_nm"]), 13.5, .1) and near(float(W[N4449]["height_over_error"]), 1.52, .05) and near(float(W[N4449]["equivalent_width_nm"]), 1.7, .1))

# ---- 7. Known stars in Gaia's quasar tables
T = {}
for r in table("known_stars.csv"): T.setdefault(r["kind"], []).append((int(r["in_quasar_table_dr3"]), int(r["in_quasar_table_dr4"])))
for k, n, a, b in (("CV", 1006, 428, 583), ("planetary nebula nucleus", 394, 45, 217), ("Wolf-Rayet", 178, 18, 70)):
    v = T[k]; check(f"{k}: {n} known in Gaia, {a} ({100*a/n:.0f}%) in the DR3 table, {b} ({100*b/n:.0f}%) in the DR4 table", (len(v), sum(x for x, _ in v), sum(y for _, y in v)) == (n, a, b))
O = [r for r in table("comparison_stars.csv") if "LMC" not in r["kind_of_the_known_star"]]
n3, i3, n4, i4 = (sum(int(r[k]) for r in O) for k in ("comparison_stars_dr3", "in_quasar_table_dr3", "comparison_stars_dr4", "in_quasar_table_dr4"))
check(f"ordinary stars of like brightness and colour next to them: {i3} of {n3} (DR3), {i4} of {n4} (DR4), 1% or less", (i3, n3, i4, n4) == (24, 2437, 3, 839))

print("ALL OK" if not bad else f"{bad} WRONG")
sys.exit(1 if bad else 0)
