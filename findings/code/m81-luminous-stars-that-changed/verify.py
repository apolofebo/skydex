#!/usr/bin/env python3
"""Recomputes the numbers quoted in the entry from the tables of this folder (standard library only)."""
import csv, json, math, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)) + "/"
rd = lambda n: list(csv.DictReader(open(H + n)))
R = json.load(open(H + "results.json"))
bad = []


def ck(what, got, want, tol):
    ok = abs(got - want) <= tol + 1e-9
    print(("ok   " if ok else "FAIL ") + f"{what}: {got:.3f} (quoted {want})")
    if not ok: bad.append(what)


# changes between two images, relative to the neighbours in the same two images
P = rd("pairs.csv"); ch = {}; counts = []
for key in dict.fromkeys((r["star"], r["image_1"], r["image_2"]) for r in P):
    q = [(r["role"], float(r["mag_2"]) - float(r["mag_1"])) for r in P if (r["star"], r["image_1"], r["image_2"]) == key]
    nb = [d for k, d in q if k == "neighbour"]; m = median(nb); s = 1.4826 * median(abs(d - m) for d in nb)
    ch[key] = [d for k, d in q if k == "star"][0] - m, s, len(nb); counts.append(len(nb))
    print("     star", *key, "change %+.2f, scatter of %d neighbours %.2f" % (ch[key][0], len(nb), s))
g = lambda s, a, b: ch[s, a, b]
x = g("1", "Hubble F160W 2010", "Euclid H"); ck("star 1 against its neighbours, Euclid H and Hubble F160W", -x[0], 2.1, .05); ck("  its error", x[1], .2, .05); rise = x
x = g("1", "Hubble F814W 2004", "Euclid VIS"); ck("star 1 brighter at 0.7-0.8 um", -x[0], 1.7, .05); ck("  its error", x[1], .2, .05)
x = g("2", "Hubble F606W 2006", "Hubble F555W 2010"); ck("star 2 fainter, 2006 to 2010", x[0], .95, .01); ck("  its error", x[1], .11, .01)
x = g("2", "Hubble F606W 2006", "Euclid VIS"); ck("star 2 fainter, 2006 to 2024 (all neighbours)", x[0], 2.2, .05); ck("  its error", x[1], .25, .01)
y = R["star2_change_like_colours_mag"]["value"]; ck("star 2 fainter, 2006 to 2024 (like colours)", y, 2.4, .05); ck("star 2: one part in", 10 ** (.4 * (x[0] + y) / 2), 8, .5)
x = g("3", "Hubble F606W 2005", "Euclid VIS"); ck("star 3 fainter, 2005 to 2024", x[0], .6, .05); ck("  its error", x[1], .2, .05)
ck("fewest neighbours", min(counts), 18, 0); ck("most neighbours", max(counts), 34, 0)

# star 1: Spitzer
S = rd("spitzer_star1.csv")
for b, n in (("3.6um", 18), ("4.5um", 17)):
    f = [float(r["flux_over_median"]) for r in S if r["band"] == b]; ck(f"Spitzer {b}, number of dates", len(f), n, 0); ck(f"Spitzer {b}, largest deviation from the median", max(abs(v - 1) for v in f), .25, .02)
yy = [float(r["year"]) for r in S]; ck("Spitzer, first", min(yy), 2003.9, .1); ck("Spitzer, last", max(yy), 2019.6, .1)
# star 1: ZTF stacks; aperture factor 1.35, zero point 25
Z = {r["mjd_first"]: r for r in rd("ztf_stacks_star1.csv") if r["band"] == "r"}
mg = lambda f: 25 - 2.5 * math.log10(1.35 * f)
F = lambda k: float(Z[k]["flux_above_2022_2024_zp25"]); E = lambda k: float(Z[k]["error"])
ck("ZTF r limit (3 sigma), 13-26 Oct 2024", mg(3 * E("60596")), 21.9, .05)
for k, w, n in (("60615", 21.2, 4.9), ("60649", 20.8, 9.7), ("60757", 20.9, 7.6)): ck(f"ZTF r from MJD {k}", mg(F(k)), w, .05); ck("  sigma", F(k) / E(k), n, .15)
ck("star 1, least rise in red light after mid October 2024", mg(3 * E("60596")) - mg(F("60649")), 1.1, .05)
ck("ZTF r limit (3 sigma), Oct 2025 to Jan 2026", mg(3 * E("60950")), 22.1, .05)
ck("days from Euclid to the report", 60671.225 - 60603.222, 68, .1)
# star 1: power, 0.8 to 8 and to 24 micrometres, and absolute magnitude of star 2; distance 3.63 Mpc
D = 3.63; A = {r["star"]: r for r in rd("stars.csv")}; zpt = {"3p6": 280.9e6, "4p5": 179.7e6, "5p8": 115.0e6, "8p0": 64.9e6, "24": 7.17e6}; lam = {"3p6": 3.6, "4p5": 4.5, "5p8": 5.8, "8p0": 8., "24": 24.}
B = {(r["star"], r["date"], r["band"]): float(r["mag_ab_aperture"]) for r in rd("brightness.csv")}
pt = [(.80, 3631e6 * 10 ** (-.4 * B["1", "2004-09-15", "F814W"])), (1.54, 3631e6 * 10 ** (-.4 * B["1", "2010-04-24", "F160W"]))] + [(lam[k], zpt[k] * 10 ** (-.4 * float(A["1"][f"spitzer_{k}_mag"]))) for k in zpt]
# the star is redder than its neighbours: power law from 1.54 to 3.6 um gives its share in the change of filter (1.537 to 1.771 um)
col = 2.5 * math.log10(pt[2][1] / pt[1][1]) / math.log(3.6 / 1.54) * math.log(1.771 / 1.537)
ck("star 1, share of its red colour", col, .3, .05); ck("star 1 brighter near 1.7 um", -rise[0] - col, 1.8, .05); ck("  its error", math.hypot(rise[1], .2), .3, .05)
nu = [(2.998e14 / w, f * 1e-29) for w, f in pt]; tot = 0; L = {}
for (n1, f1), (n2, f2), (w, _) in zip(nu, nu[1:], pt[1:]):
    a = math.log(f2 / f1) / math.log(n2 / n1); tot += abs((n2 * f2 - n1 * f1) / (a + 1)); L[w] = 4 * math.pi * (D * 3.0857e24) ** 2 * tot / 3.828e33
ck("star 1, power to 8 um in 1000 Suns", L[8.] / 1e3, 50, 5); ck("star 1, power to 24 um in 1000 Suns", L[24.] / 1e3, 90, 5)
ck("star 2, absolute magnitude at 0.6 um in 2006 (0.2 mag of Milky Way dust)", B["2", "2006-03-21", "F606W"] - 5 * math.log10(D * 1e5) - .2, -8.9, .06)
# star 2: Gaia yearly medians, colours
Gx = [(int(float(r["year"])), float(r["g_mag"]), float(r["year"])) for r in rd("gaia_dr4.csv") if r["star"] == "2"]
ck("Gaia star 2, median 2014", median(m for t, m, _ in Gx if t == 2014), 20.42, .01); ck("Gaia star 2, median 2019", median(m for t, m, _ in Gx if t == 2019), 21.08, .01)
c = rd("colours_star2.csv"); s = [r for r in c if r["role"] == "star"][0]; col = lambda r: float(r["euclid_vis_2024"]) - float(r["euclid_y_2024"]); ck("star 2, VIS - Y in 2024", col(s), -.1, .05)
like = [col(r) for r in c if r["role"] == "neighbour" and abs(float(r["f606w_2006"]) - float(r["f814w_2004"]) - float(s["f606w_2006"]) + float(s["f814w_2004"])) < .35]; ck("  the same for %d neighbours of like colour in 2004-2006, median" % len(like), median(like), .15, .05)
# star 3: Gaia and ZTF
Gx = [(float(r["year"]), float(r["g_mag"])) for r in rd("gaia_dr4.csv") if r["star"] == "3"]
w = lambda a, b: median(m for t, m in Gx if a <= t < b)
ck("Gaia star 3, October 2014", w(2014.7, 2014.85), 20.7, .05); ck("Gaia star 3, late 2015", w(2015.45, 2015.95), 19.9, .05); ck("Gaia star 3, mid 2017", w(2017.5, 2017.85), 20.8, .05)
Q = rd("ztf_star3_and_neighbours.csv"); se = {r["season"]: float(r["median_r_mag"]) for r in Q if r["role"] == "star"}; ck("ZTF star 3, season 2024 minus 2021", se["2024"] - se["2021"], .8, .05)
nb = {}
for r in Q:
    if r["role"] == "neighbour": nb.setdefault(r["ra_deg"], {})[r["season"]] = float(r["median_r_mag"])
ck("  largest such change among %d neighbours" % len(nb), max(abs(v["2024"] - v["2021"]) for v in nb.values()), .1, .05)
ck("Spitzer colour [3.6]-[4.5] of star 3", float(A["3"]["spitzer_3p6_mag"]) - float(A["3"]["spitzer_4p5_mag"]), -.13, .001); ck("  its error", math.hypot(float(A["3"]["e_3p6"]), float(A["3"]["e_4p5"])), .10, .005)
ck("lowest Gaia class probability in percent", 100 * min(float(A[k]["gaia_dr4_class_probability"]) for k in "23"), 99.9, .05)
print("ALL QUOTED NUMBERS REPRODUCED" if not bad else "NOT REPRODUCED: " + "; ".join(bad))
raise SystemExit(bool(bad))
