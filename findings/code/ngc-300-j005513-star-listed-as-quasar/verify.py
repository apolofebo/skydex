#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder. Standard library only, a second."""
import csv, math, os, sys
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__)); bad = 0
def table(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f: return list(csv.DictReader(f))
def check(text, ok):
    global bad
    bad += not ok; print(("ok    " if ok else "WRONG ") + text)
near = lambda x, y, d: abs(x - y) <= d
def scatter(v): m = median(v); return 1.48 * median(abs(x - m) for x in v)
C = 299792.458

# ---- 1. Gaia alone
STAR = "5001348098883373568"; VARIABLE = "5001347239889935104"; G = {}; n = 0
for r in table("gaia_g.csv"):
    n += r["gaia_dr4_source_id"] == STAR
    if r["used"] == "yes": G.setdefault(r["gaia_dr4_source_id"], []).append((float(r["year"]), float(r["G_mag"])))
def gaia(s, a, b):
    v = [m for y, m in G[s] if a <= y <= b]; return median(v) if v else None
W = dict(aug2014=(2014.5, 2014.65), oct2014=(2014.75, 2014.9), early2016=(2016, 2016.6), end2017=(2017.8, 2018), spring2018=(2018.25, 2018.6), end2019=(2019.8, 2020))
g = {k: gaia(STAR, *w) for k, w in W.items()}; print("  Gaia G:", {k: round(v, 2) for k, v in g.items()}, "last", G[STAR][-1])
check("Gaia: 135 measurements, 2014.58 to 2019.98", n == 135 and near(G[STAR][0][0], 2014.58, .006) and near(G[STAR][-1][0], 2019.98, .006))
check("Gaia alone: G 19.19 (August 2014), 20.17 (first half of 2016), 19.20 (October to December 2019), last value 19.04", near(g["aug2014"], 19.19, .006) and near(g["early2016"], 20.17, .006) and near(g["end2019"], 19.20, .006) and near(G[STAR][-1][1], 19.04, .006))
check("1.0 mag fainter, then 1.0 mag brighter", near(g["early2016"] - g["aug2014"], 1, .05) and near(g["early2016"] - g["end2019"], 1, .05))
check("0.4 mag of the fading within 80 days (August to October 2014)", near(g["oct2014"] - g["aug2014"], .43, .01))
check("a smaller dip in 2018: 19.77 (end of 2017), 20.01 (spring 2018)", near(g["end2017"], 19.77, .01) and near(g["spring2018"], 20.01, .015))
quiet = [s for s in G if s not in (STAR, VARIABLE)]; ch = []
for s in quiet:
    v = [gaia(s, *w) for w in W.values()]; v = [x for x in v if x is not None]; ch.append(max(v) - min(v))
print("  largest change of the comparison stars:", ", ".join(f"{x:.2f}" for x in ch))
check("eight comparison stars stay within 0.09 mag in these six windows", len(quiet) == 8 and max(ch) < .09)
v = [gaia(VARIABLE, *w) for w in W.values()]; check("the ninth is itself variable (about 0.3 mag)", near(max(v) - min(v), .31, .03))

# ---- 2. Hubble alone
H = table("hubble_stars.csv"); star = H[0]
def hst(b):
    a, z = b + "_2014", b + "_2025"; q = [float(r[z]) - float(r[a]) for r in H[1:] if float(r[a + "_err"]) < .03 and float(r[a]) > 18]; q = [x for x in q if abs(x) < 1]; m = median(q); d = float(star[z]) - float(star[a]) - m
    return d, scatter(q), len(q), sum(abs(x - m) >= abs(d) for x in q)
for b, d0, s0, n0 in (("f606w", -.49, .03, 134), ("f814w", -.56, .04, 123)):
    d, s, k, big = hst(b); print(f"  Hubble {b}: star {d:+.3f}, scatter of {k} field stars {s:.3f}, as large: {big}")
    check(f"Hubble alone, {b}: {-d0} mag brighter from 2 July 2014 to 31 July 2025; field stars scatter by {s0}; one of {n0} changes as much", near(d, d0, .006) and near(s, s0, .006) and k == n0 and big == 1)
f14, f25 = float(star["f606w_2014_r05"]), float(star["f606w_2025_r05"]); check("Hubble, 0.5 arcsec radius: F606W 19.36 and 18.88 (AB)", near(f14, 19.36, .006) and near(f25, 18.88, .006))
br = [float(r["concentration_2014"]) for r in H[1:] if float(r["f606w_2014"]) < 21.5]; check("as sharp as the field stars: light between 0.1 and 0.2 arcsec 0.30 mag, middle of the others 0.32", near(float(star["concentration_2014"]), .30, .006) and near(median(br), .32, .006))

q = hst("f606w")[0] / hst("f814w")[0]; print(f"  Hubble, change at 0.6 over change at 0.8 micron: {q:.2f}; dust gives {2.471 / 1.526:.2f} (Schlafly & Finkbeiner 2011)"); check("Hubble: F606W changed 0.9 times as much as F814W; dust would give 1.6", near(q, .88, .01) and near(2.471 / 1.526, 1.62, .005))

# ---- 3. VST alone
V = table("vst_stars.csv")
def vst(a, z):
    q = [float(r[z]) - float(r[a]) for r in V[1:] if r[a] and r[z] and float(r[a + "_snr"]) > 25]; m = median(q); return float(V[0][z]) - float(V[0][a]) - m, scatter(q), len(q), max(abs(x - m) for x in q)
for a, z, d0, s0, n0, t in (("r_2012", "r_2023", .86, .06, 51, "r: 0.86 mag fainter from 15 December 2012 to the second half of 2023"), ("g_2014", "g_2023", -.72, .05, 56, "g: 0.72 mag brighter from 22 December 2014 to the second half of 2023")):
    d, s, k, big = vst(a, z); print(f"  VST {t[:1]}: star {d:+.3f}, scatter of {k} field stars {s:.3f}, largest change {big:.2f}"); check("VST alone, " + t + f"; {k} field stars scatter by {s0}, none changes as much", near(d, d0, .006) and near(s, s0, .006) and k == n0 and big < abs(d))
K = {r["gaia_dr3_source_id"]: r for r in table("vst_atlas_catalogue.csv")}; c = K[STAR]
check("VST ATLAS catalogue: r 18.14, i 18.18, z 18.18 in September and December 2012", all(near(float(c[k]), x, .006) for k, x in (("r_2012-12-15", 18.14), ("i_2012-09-27", 18.18), ("z_2012-09-26", 18.18))))
blue = [float(r["r_2012-12-15"]) - float(r["gaia_dr3_G"]) for r in K.values() if r["role"] == "comparison" and float(r["gaia_dr3_bp_rp"]) < .2]; off = median(blue); peak = float(c["r_2012-12-15"]) - off
print(f"  r minus G of {len(blue)} steady blue stars {off:.2f}: star at G about {peak:.2f} in December 2012")
check("about 2 mag brighter in December 2012 than in 2016 (2.1 on Gaia's scale)", len(blue) == 3 and near(g["early2016"] - peak, 2.1, .06))
share = 1 - 10 ** (-.4 * (g["early2016"] - peak)); check("if one star makes this swing it gives at least 86% of the light at the peak", near(share, .86, .01))

# ---- 4. The MUSE spectrum of 20 July 2023
S = [(float(r["wavelength_air_A"]), float(r["star_1e-20_erg_s_cm2_A"]), float(r["error"]), float(r["surroundings_same_area"])) for r in table("muse_spectrum_2023.csv")]
def line(l, col=1, v0=110, half=330):
    x = [((p[0] / l - 1) * C - v0, p[col], p[2]) for p in S if abs((p[0] / l - 1) * C - v0) < 1000]; b = [y for v, y, e in x if abs(v) > 420]; k = median(b); sd = max(scatter(b), median(e for *_, e in x)); i = [(v, y - k) for v, y, _ in x if abs(v) < half]; step = l * (x[1][0] - x[0][0]) / C
    pos = [(v, y) for v, y in i if y > .3 * max(q for _, q in i)]; return sum(y for _, y in i) * step / k, sd * math.sqrt(len(i)) * step / k, sum(v * y for v, y in pos) / sum(y for _, y in pos) + v0
L = {"Fe II 516.9": 5169.03, "Fe II 531.7": 5316.6, "[Fe II] 515.9": 5158.8, "[N II] 575.5": 5754.6, "He I 587.6": 5875.6, "He I 706.5": 7065.2, "[Fe II] 715.5": 7155.2, "[Ni II] 737.8": 7377.8, "O I 844.6": 8446.4}; sp = []
for k, l in L.items():
    w, e, u = line(l); sp.append(u); print(f"  {k:14s} width {w:5.2f} +- {e:.2f} A, {u:+.0f} km/s"); check(f"{k} nm in emission, 3 sigma or more", w / e >= 3)
hb, ha = line(4861.33), line(6562.79); print(f"  H beta {hb[0]:.1f} A {hb[2]:+.0f}, H alpha {ha[0]:.1f} A {ha[2]:+.0f}; middle of nine other lines {median(sp):+.0f}")
check("nine lines of iron, nickel, nitrogen, helium and oxygen at about +100 km/s (75 to 145)", near(median(sp), 105, 12) and min(sp) > 70 and max(sp) < 150)
cont = median(p[1] for p in S if 6620 < p[0] < 6700 or 6420 < p[0] < 6490); pk = max(p[1] for p in S if 6555 < p[0] < 6575) / cont; full = sum(p[1] - cont for p in S if abs(p[0] - 6565.6) < 55) * 1.25 / cont
print(f"  H alpha: peak {pk:.0f} times the starlight, whole line {full:.0f} A"); check("H alpha peaks at about 28 times the starlight; width of the whole line about 14 nm", near(pk, 28.4, 1) and near(full, 139, 6))
gas = line(5006.84, 3)[2]; check("the gas beside the star ([O III] 500.7 nm) moves at about +80 km/s", near(gas, 80, 10)); print(f"  gas beside the star {gas:+.0f} km/s")
o1, ca = line(6300.3), line(7291.5); print(f"  [O I] 630.0 {o1[0]:.2f} +- {o1[1]:.2f}, [Ca II] 729.1 {ca[0]:.2f} +- {ca[1]:.2f} A"); check("[O I] 630.0 nm absent (under 0.3 A), [Ca II] 729.1 nm at most weak (under 0.7 A)", o1[0] + 3 * o1[1] < .3 and ca[0] + 3 * ca[1] < .7)
z = [(p[0] / 4923.92 - 1) * C for p in S if -400 < (p[0] / 4923.92 - 1) * C < 0]; d = min((p for p in S if -400 < (p[0] / 4923.92 - 1) * C < 0), key=lambda p: p[1]); base = median(p[1] for p in S if 4880 < p[0] < 4960)
dip = (d[0] / 4923.92 - 1) * C - 105; print(f"  dip beside Fe II 492.4: depth {1 - d[1] / base:.2f} at {dip:+.0f} km/s from the line"); check("narrow dip about 170 km/s on the blue side of Fe II 492.4 nm", near(dip, -172, 45) and d[1] / base < .9)
for k, l in {"H beta": 4861.33, "H alpha": 6562.79, "Fe II 516.9": 5169.03}.items():
    p = [((q[0] / l - 1) * C - 105, q[1]) for q in S if -320 < (q[0] / l - 1) * C - 105 < -60]; j = min(range(1, len(p) - 1), key=lambda i: p[i][1]); deep = p[j][1] / max(y for _, y in p[:j])
    print(f"  dip beside {k}: {p[j][0]:+.0f} km/s from the line, {deep:.2f} of the light left of it"); check(f"dip about 170 km/s on the blue side of {k}", near(p[j][0], -170, 15) and deep < .95)
ox = line(7774.2, v0=40, half=250); print(f"  O I 777.4 {ox[0]:.2f} +- {ox[1]:.2f} A"); check("oxygen absorbs at 777 nm, 3 sigma or more", ox[0] < -3 * ox[1])

# ---- 5. Wrong redshifts, light
vac = 6564.61 * (1 + ha[2] / C); Q = {r["list"]: float(r["redshift"]) for r in table("quasar_lists.csv")}; a, b = vac / 1215.67 - 1, vac / 2799.1 - 1; print(f"  H alpha at {vac:.1f} A (vacuum) read as Lyman alpha: {a:.3f}, as magnesium 280 nm: {b:.3f}; Gaia: {Q}")
check("Gaia DR3 4.368 against 4.402 for Lyman alpha; Gaia DR4 1.335 against 1.346 for magnesium", near(Q["Gaia DR3"], 4.368, .001) and near(a, 4.402, .003) and near(Q["Gaia DR4"], 1.335, .001) and near(b, 1.346, .002))
DM = 26.37; Mr = float(c["r_2012-12-15"]) - DM; sun = 10 ** (.4 * (4.65 - Mr)); print(f"  absolute r magnitude {Mr:.2f}, {sun:.0f} Suns"); check("distance 1.88 million parsecs; absolute r magnitude -8.2; about 140,000 Suns in red light", near(10 ** (DM / 5 + 1) / 1e6, 1.88, .005) and near(Mr, -8.2, .05) and near(sun, 140000, 8000))
R = {r["reference"][:9]: r for r in table("earlier_reports.csv")}; check("earlier reports: Mennickent et al. 2004 (star 121, V 18.83), AT 2024oth at 19.9, Tranin et al. 2025, Maravelias et al. 2026", "18.83" in R["Mennicken"]["what_it_says"] and "19.9" in R["Rochester"]["what_it_says"] and "Tranin et" in R and "Maravelia" in R)
print("ALL OK" if not bad else f"{bad} WRONG"); sys.exit(bool(bad))
