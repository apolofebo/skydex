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
scatter = lambda v: 1.48 * median(abs(x - median(v)) for x in v)

# ---- 1. Gaia: the fading
G = [(float(r["year"]), float(r["G_mag"])) for r in table("gaia_g.csv")]
g = lambda a, b: median(v for y, v in G if a <= y < b)
g14, g15, g16, g19 = g(2014.5, 2015.2), g(2015.75, 2016.15), g(2016.4, 2016.95), g(2019, 2020)
print(f"  Gaia G: {g14:.2f} (late 2014), {g15:.2f} (around the turn of 2015/16), {g16:.2f} (second half of 2016), {g19:.2f} (2019)")
check("Gaia: 0.41 mag fainter by the turn of 2015/16, 0.45 by the second half of 2016, 0.77 to 0.78 by 2019 (G 19.42 to 20.19)", near(g15 - g14, .41, .012) and near(g16 - g14, .45, .012) and near(g19 - g14, .775, .012) and near(g14, 19.42, .006) and near(g19, 20.19, .006))
check("one object alone gives at least half of the light (0.78 mag: 51%)", near(1 - 10 ** (-.4 * .78), .51, .01))

# ---- 2. DECam: the same fading, against field stars of like brightness and shape
D = {}
for r in table("decam.csv"): D.setdefault(r["filter"], []).append(r)
P = ("mag_december_2015", "mag_august_september_2016"); fade = {p: [] for p in P}
for f in "griz":
    star = next(r for r in D[f] if r["object"] == "star")
    for p in P:
        v = [float(r[p]) - float(r["mag_december_2014"]) for r in D[f] if r["object"] != "star" and r[p]]
        a = float(star[p]) - float(star["mag_december_2014"]) - median(v); fade[p].append((a, scatter(v)))
        print(f"  DECam {f}, December 2014 to {p[4:].replace('_', ' ').title()}: {a:+.2f} mag against {len(v)} field stars (scatter {scatter(v):.2f}; {sum(x - median(v) >= a for x in v)} fade as much)")
def mean(v): w = [1 / s ** 2 for _, s in v]; return sum(a * q for (a, _), q in zip(v, w)) / sum(w), sum(w) ** -.5
m15, m16 = mean(fade[P[0]][:2]), mean(fade[P[1]][:2]); print(f"  mean of g and r: {m15[0]:.2f} +- {m15[1]:.2f} (December 2015), {m16[0]:.2f} +- {m16[1]:.2f} (August/September 2016)")
check("DECam: fainter by 0.33 (g) and 0.29 mag (r) in December 2015, by 0.37 (g) and 0.41 mag (r) in September 2016; in i and z, where a neighbour disturbs, by 0.34 to 0.58 mag", all(near(fade[p][k][0], v, .006) for p, k, v in ((P[0], 0, .33), (P[0], 1, .29), (P[1], 0, .37), (P[1], 1, .41))) and all(.335 < a < .585 for p in P for a, _ in fade[p][2:]))
both = {}
for f in "gr":
    star = next(r for r in D[f] if r["object"] == "star"); v = {r["object"]: float(r[P[1]]) - float(r["mag_december_2014"]) for r in D[f] if r[P[1]]}; z = median(x for k, x in v.items() if k != "star")
    for k, x in v.items(): both.setdefault(k, []).append(x - z)
four = {k: median(v) for k, v in both.items() if len(v) == 2}; print(f"  field stars measured in both g and r: {len(four) - 1}; median fading of the star {four['star']:.2f}, largest of the others {max(x for k, x in four.items() if k != 'star'):.2f}")
check("no field star measured in both g and r fades as much", all(x < four["star"] - .1 for k, x in four.items() if k != "star") and len(four) > 5)
check("means of g and r 0.32 and 0.40 mag, as Gaia's 0.41 and 0.45 within 0.1 mag", near(m15[0], .32, .015) and near(m16[0], .40, .015) and abs(m15[0] - (g15 - g14)) < .1 and abs(m16[0] - (g16 - g14)) < .1)

# ---- 3. The VLT spectrum
S = [(float(r["wavelength_air_A"]), float(r["star"]), float(r["surroundings"])) for r in table("muse_spectrum.csv")]
def flatten(F): return [F[i] / median(F[max(0, i - 90):i + 91]) for i in range(len(F))]
LA = [p[0] for p in S]; ST = flatten([p[1] for p in S]); RING = [p[2] for p in S]
def measure(la, n, l0, v0=450, w=230):
    """equivalent width (angstrom), its error, mean speed"""
    x = [(a / l0 - 1) * C - v0 for a in la]
    side = [f for a, f in zip(x, n) if 450 < abs(a) < 1100]; k = median(side); sd = 1.48 * median(abs(f - k) for f in side)
    inside = [(a, f - k) for a, f in zip(x, n) if abs(a) < w]; up = [(a, max(f, 0)) for a, f in inside]
    return sum(f for _, f in inside) * 1.25, sd * math.sqrt(len(inside)) * 1.25, sum(a * f for a, f in up) / (sum(f for _, f in up) or 1) + v0
E = {}
for name, l0 in (("H beta", 4861.33), ("H alpha", 6562.79), ("He I 587.6", 5875.6), ("Fe II 531.7", 5316.6), ("Fe II 501.8", 5018.44), ("Fe II 492.4", 4923.92), ("[Fe II] 515.9", 5158.8), ("[N II] 575.5", 5754.6), ("[N II] 658.3", 6583.45), ("[S II] 671.6", 6716.44), ("[O III] 500.7", 5006.84), ("[O I] 630.0", 6300.3)):
    E[name] = measure(LA, ST, l0); print(f"  {name}: equivalent width {E[name][0]/10:.2f} +- {E[name][1]/10:.2f} nm, {E[name][2]:.0f} km/s")
check("H alpha: 10 nm of equivalent width in the core, peak 30 times the starlight", near(E["H alpha"][0], 100.8, 1.5) and near(max(f for a, f in zip(LA, ST) if 6560 < a < 6585), 29.7, .5))
seen = [k for k in E if k[:5] not in ("[O II", "[O I]", "[S II") and k != "[N II] 658.3"]
check("hydrogen, helium, iron and nitrogen, each at least 4 sigma, between 440 and 480 km/s; median about +450", all(E[k][0] > 4 * E[k][1] and 438 < E[k][2] < 481 for k in seen) and near(median(E[k][2] for k in seen), 450, 4))
check("no [O III] at 500.7 nm (under 0.1 nm), [O I] at 630.0 nm under 3 sigma; sulfur lines of thin gas are there", E["[O III] 500.7"][0] + E["[O III] 500.7"][1] < 1 and E["[O I] 630.0"][0] < 3 * E["[O I] 630.0"][1] and E["[S II] 671.6"][0] > 4 * E["[S II] 671.6"][1])
gas = [measure(LA, [f / median(RING) for f in RING], l0, 440, 180)[2] for l0 in (4861.33, 6562.79, 6583.45, 6716.4, 6730.8)]
print("  gas around the star:", ", ".join(f"{v:.0f}" for v in gas), "km/s")
check("the gas around it moves at about +440 km/s", near(median(gas), 440, 6) and max(gas) - min(gas) < 20)
one = {}
for r in table("muse_single_exposures.csv"): one.setdefault(r["date"], []).append((float(r["wavelength_air_A"]), float(r["star"])))
ha = [measure([p[0] for p in L], flatten([p[1] for p in L]), 6562.79) for L in one.values()]
check("two single exposures of 26 September 2022 give the same H alpha (9.6 and 10.0 nm)", len(ha) == 2 and sorted(round(h[0] / 10, 1) for h in ha) == [9.6, 10.0])

# ---- 4. Gaia's own low-resolution spectrum shows the same line
T = table("gaia_line_test.csv"); me = float(T[0]["height_over_error"]); rest = [float(r["height_over_error"]) for r in T[2:]]
check("Gaia: line at H alpha 12 +- 2 nm of equivalent width, 5.7 times its error; 2 of 658 other sources show one as strong", near(float(T[0]["equivalent_width_nm"]), 12.1, .1) and near(float(T[0]["error_nm"]), 2.1, .1) and near(me, 5.7, .1) and len(rest) == 658 and sum(x >= me for x in rest) == 2)
Q = [r for r in table("gaia_low_resolution_spectrum.csv") if r["star"].startswith("J004717")]
over = [(float(r["wavelength_nm"]), float(r["flux"]) - float(r["continuum_fit"])) for r in Q if 635 < float(r["wavelength_nm"]) < 690]; top = max(over, key=lambda p: p[1])
print(f"  highest point of the bump at {top[0]:.0f} nm")
check("the bump peaks between 655 and 668 nm", 655 < top[0] < 668)
check("Gaia's redshift 4.355 (DR3) puts Lyman alpha at 651 nm; at 0.926 (DR4) no strong quasar line falls near 657 nm (rest 341 nm)", near(121.567 * 5.3547, 651.0, .1) and near(657.8 / 1.9259, 341.6, .2))

# ---- 5. Light and X-rays
M = 19.42 - 5 * math.log10(3.5e5) - .05; print(f"  absolute G {M:.1f}, {10 ** (.4 * (4.67 - M)):.0f} Suns")
check("at its brightest in Gaia about 160,000 Suns (absolute G -8.4) at 3.5 million parsecs", near(M, -8.35, .03) and 1.5e5 < 10 ** (.4 * (4.67 - M)) < 1.7e5)
def lumdist(z):
    n = 2000; h = z / n; E_ = lambda x: 1 / math.sqrt(.3 * (1 + x) ** 3 + .7)
    return (1 + z) * C / 70 * h * (sum(E_(i * h) for i in range(1, n)) + (E_(0) + E_(z)) / 2) * 3.0857e24
def xray(mag, z):
    f = 10 ** (-.4 * (mag + 48.6)) * (550 / (1 + z) / 250) ** -.44; dist = lumdist(z)
    lo = math.log10(4 * math.pi * dist * dist / (1 + z) * f); lx = 10 ** (lo + 2.6052 * (-.137 * lo + 2.638))
    return lx * (1 + z) / (4 * math.pi * dist * dist) * (1 + z) ** -.9 * 4.836e17 / 2 * 2 ** .9 * (7 ** .1 - .5 ** .1) / .1
x = [xray(20.0, .9259), xray(20.0, 2.4448)]; K = [(float(r["separation_arcsec"]), float(r["flux_0p5_7keV_erg_s_cm2"] or "nan") if r["catalogue_class"] == "TRUE" else math.nan) for r in table("chandra_neighbours.csv")]
faint = min(f for d, f in K if f == f and d <= 80); print(f"  a typical quasar would give {min(x):.1e} to {max(x):.1e} erg/s/cm2; faintest Chandra source within 80 arcsec {faint:.1e}, nearest source {min(K)[0]:.0f} arcsec away")
check("no Chandra source within 19 arcsec, though sources five times fainter than a typical quasar are listed nearby", min(K)[0] > 19 and faint * 5 < min(x))

print("ALL OK" if not bad else f"{bad} WRONG")
sys.exit(1 if bad else 0)
