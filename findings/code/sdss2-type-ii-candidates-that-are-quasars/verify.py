"""Recomputes every number quoted in the entry from the tables in this folder (standard library, a few seconds). Exit code 1 if one differs."""
import csv, math, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
bad = 0


def table(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def check(what, got, want, tolerance=0):
    global bad
    ok = abs(got - want) <= tolerance if isinstance(want, (int, float)) else got == want
    bad += not ok
    print("ok  " if ok else "BAD ", what, got if not isinstance(got, float) else round(got, 4), "" if ok else f"(quoted {want})")


def arcsec(a, d, b, e):
    da = (float(a) - float(b) + 180) % 360 - 180
    return math.hypot(da * math.cos(math.radians(float(d))), float(d) - float(e)) * 3600


CELL = 0.01


def grid(quasars):
    g = {}
    for q in quasars:
        g.setdefault((int(q[0] / CELL), math.floor(q[1] / CELL)), []).append(q)
    return g


def nearest(g, ra, dec):
    i, j = int(ra / CELL), math.floor(dec / CELL)
    d = [arcsec(ra, dec, q[0], q[1]) for x in (i - 1, i, i + 1) for y in (j - 1, j, j + 1) for q in g.get((x, y), [])]
    return min(d, default=9e9)


def absolute(m, z, h0=70.0, om=0.3, n=400):
    """Peak magnitude minus distance modulus; flat universe, no correction for the shift of the band."""
    f = lambda x: 1 / math.sqrt(om * (1 + x) ** 3 + 1 - om)
    s = f(0) + f(z) + sum((4 if k % 2 else 2) * f(k * z / n) for k in range(1, n))
    return m - (5 * math.log10((1 + z) * 299792.458 / h0 * s * z / n / 3) + 25)


cand = table("candidates_1628.csv")
q350 = table("quasars_350.csv")
near = [(float(r["ra"]), float(r["dec"])) for r in table("quasar_spectra_near.csv")]
comp = table("comparison_421.csv")
cls = {r["class"]: (int(r["candidates"]), int(r["quasar_within_1_arcsec"])) for r in table("classes.csv")}
allm = table("matches_all_classes.csv")

print("-- the count, matched again from the positions")
g = grid(near)
pos = [(float(r["ra"]), float(r["dec"])) for r in cand]
sep = [nearest(g, a, d) for a, d in pos]
check("candidates of class pSNII", len(cand), 1628)
check("with a quasar spectrum within 1 arcsec", sum(s < 1 for s in sep), 350)
check("per cent", 100 * sum(s < 1 for s in sep) / len(cand), 21.5, 0.05)
check("within 0.5 arcsec", sum(s < 0.5 for s in sep), 348)
check("between 1 and 3 arcsec", sum(1 <= s < 3 for s in sep), 0)
check("median separation", statistics.median(s for s in sep if s < 1), 0.11, 0.005)
moved = []
for r in (30, 60, 90, 120):
    for k in range(8):
        t = k * math.pi / 4
        moved.append(sum(nearest(g, (a + r / 3600 * math.cos(t) / math.cos(math.radians(d))) % 360, d + r / 3600 * math.sin(t)) < 1 for a, d in pos))
check("moved lists", len(moved), 32)
check("matches in all moved lists together", sum(moved), 1)

print("-- DESI DR1, a second instrument")
q653 = table("quasars_653.csv")
desi = table("desi_spectra.csv")
dnear = [(float(r["ra"]), float(r["dec"])) for r in table("desi_quasars_near.csv")]
gd = grid(dnear)
sepd = [nearest(gd, a, d) for a, d in pos]
sdss, dq = {r["cid"] for r, s in zip(cand, sep) if s < 1}, {r["cid"] for r, s in zip(cand, sepd) if s < 1}
both = [min(s, t) for s, t in zip(sep, sepd)]
check("candidates with a DESI quasar spectrum", len(dq), 517)
check("in SDSS or DESI", len(sdss | dq), 653)
check("per cent", 100 * len(sdss | dq) / len(cand), 40.1, 0.05)
check("in both", len(sdss & dq), 214)
check("DESI only", len(dq - sdss), 303)
check("between 1 and 3 arcsec, SDSS or DESI", sum(1 <= s < 3 for s in both), 0)
movedd = []
for r in (30, 60, 90, 120):
    for k in range(8):
        t = k * math.pi / 4
        p = [((a + r / 3600 * math.cos(t) / math.cos(math.radians(d))) % 360, d + r / 3600 * math.sin(t)) for a, d in pos]
        movedd.append(sum(nearest(g, a, d) < 1 or nearest(gd, a, d) < 1 for a, d in p))
check("matches in all moved lists together, SDSS or DESI", sum(movedd), 2)
check("fewer than 0.1 per list", sum(movedd) / 32 < 0.1, True)
ds = {r["cid"]: r for r in desi if r["class"] == "pSNII"}
check("candidates with any DESI spectrum", len(ds), 589)
check("DESI-only quasars with a redshift margin below 40", sum(int(ds[c]["redshift_margin"]) < 40 for c in dq - sdss), 33)
check("same quasars in both DESI tables", {c for c, r in ds.items() if r["spectral_class"] == "qso"} == dq, True)
old = {r["candidate"].split()[-1]: float(r["redshift"]) for r in q350}
again = [c for c in ds if c in old]
check("of the 350 observed again", len(again), 225)
check("at the same redshift", sum(abs(float(ds[c]["redshift"]) - old[c]) / (1 + old[c]) < .01 for c in again), 220)
check("galaxy spectrum in DESI", sum(ds[c]["spectral_class"] == "galaxy" for c in again), 11)

print("-- the table of 653")
check("rows", len(q653), 653)
check("same objects as in the count", {r["candidate"].split()[-1] for r in q653} == sdss | dq, True)
s = [float(r["sep_arcsec"]) for r in q653]
check("within 0.5 arcsec", sum(x < .5 for x in s), 649)
check("median separation", statistics.median(s), 0.13, 0.0051)
z = [float(r["redshift"]) for r in q653]
check("smallest redshift", min(z), 0.20, 0.005)
check("largest redshift", max(z), 3.58, 0.005)
check("median redshift", statistics.median(z), 1.50, 0.005)
for a, b, n in ((0, .5, 18), (.5, 1, 134), (1, 2, 346), (2, 9, 155)):
    check(f"redshift {a} to {b}", sum(a <= x < b for x in z), n)
m = [absolute(float(r["peak_r_mag"]), float(r["redshift"])) for r in q653 if float(r["redshift"]) >= .5]
check("faintest peak needed at redshift 0.5 and more", max(m), -20.3, 0.05)
check("middle peak needed there", statistics.median(m), -23.1, 0.05)
check("listed as Type II in the Open Supernova Catalog", sum(r["type_in_open_supernova_catalog"] == "II" for r in q653), 642)

print("-- the table of 350")
check("rows", len(q350), 350)
check("same objects as in the count", {r["candidate"].split()[-1] for r in q350} == {r["cid"] for r, s in zip(cand, sep) if s < 1}, True)
check("largest error of a listed separation", max(abs(arcsec(r["ra_candidate"], r["dec_candidate"], r["ra_quasar"], r["dec_quasar"]) - float(r["sep_arcsec"])) for r in q350), 0, 0.003)
z = [float(r["redshift"]) for r in q350]
check("smallest redshift", min(z), 0.31, 0.005)
check("largest redshift", max(z), 3.45, 0.005)
check("median redshift", statistics.median(z), 1.54, 0.005)
for a, b, n in ((0, .5, 5), (.5, 1, 79), (1, 2, 173), (2, 9, 93)):
    check(f"redshift {a} to {b}", sum(a <= x < b for x in z), n)
check("first spectrum", min(r["date_spectrum"] for r in q350), "2009-12-17")
check("last spectrum", max(r["date_spectrum"] for r in q350), "2018-01-07")
check("lowest plate number", min(int(r["plate"]) for r in q350), 3587)
check("first peak", min(r["date_peak"] for r in q350)[:7], "2005-09")
check("last peak", max(r["date_peak"] for r in q350)[:7], "2007-11")
m = [absolute(float(r["peak_r_mag"]), float(r["redshift"])) for r in q350 if float(r["redshift"]) >= .5]
check("faintest peak needed at redshift 0.5 and more", max(m), -20.3, 0.05)
check("middle peak needed there", statistics.median(m), -23.2, 0.05)
check("in DR16Q", sum(r["in_dr16q"] == "yes" for r in q350), 330)
check("checked by eye in DR16Q", sum(r["checked_by_eye_dr16q"] == "yes" for r in q350), 109)
check("redshift differs in DR16Q", sorted(r["candidate"].split()[-1] for r in q350 if r["redshift_dr16q"] and abs(float(r["redshift"]) - float(r["redshift_dr16q"])) / (1 + float(r["redshift"])) > .01), ["1649", "18726", "4626"])
check("named as quasars in arXiv:1905.11516", sorted(int(r["candidate"].split()[-1]) for r in q350 if r["named_as_quasar_before"]), [1706, 17339, 17509, 17756, 19395])
check("the sixth of that paper, 4652, has a spectrum with a warning", [r["record_within_1_arcsec"] for r in cand if r["cid"] == "4652"], ["spectrum with a warning"])

check("of the 350, listed as Type II in the Open Supernova Catalog", sum(r["type_in_open_supernova_catalog"] == "II" for r in q350), 347)

print("-- the other candidates")
rec = [r["record_within_1_arcsec"] for r in cand]
check("others", sum(x != "quasar" for x in rec), 1278)
for k, n in (("quasar in DR16Q only", 53), ("questionable in DR16Q", 3), ("galaxy", 30), ("spectrum with a warning", 58), ("no spectrum", 1134)):
    check(k, rec.count(k), n)
check("quasars in SDSS DR18 or DR16Q", rec.count("quasar") + rec.count("quasar in DR16Q only"), 403)
check("per cent", 100 * 403 / 1628, 24.8, 0.05)
check("accepted in DR16Q alone", 330 + rec.count("quasar in DR16Q only"), 383)
rest = [r for r in cand if r["cid"] not in sdss | dq]
kind = lambda r: "DR16Q" if r["record_within_1_arcsec"] == "quasar in DR16Q only" else "galaxy or star" if r["record_within_1_arcsec"] == "galaxy" or r["cid"] in ds else "uncertain" if r["record_within_1_arcsec"] != "no spectrum" else "none"
check("others, without a quasar in SDSS or DESI", len(rest), 975)
for k, n in (("DR16Q", 26), ("galaxy or star", 82), ("uncertain", 45), ("none", 822)):
    check(k, sum(kind(r) == k for r in rest), n)
check("quasars in SDSS, DESI or DR16Q", 653 + 26, 679)
check("per cent", 100 * 679 / 1628, 41.7, 0.05)

print("-- other classes")
check("all candidates", sum(n for n, _ in cls.values()), 10258)
for c, want in (("pSNII", (1628, 350)), ("zSNII", (357, 20)), ("SNII", (64, 0)), ("pSNIa", (624, 4)), ("SNIa", (499, 1)), ("AGN", (906, 838)), ("Variable", (3225, 935))):
    check(c, cls[c], want)
for c, (_, n) in cls.items():
    if sum(r["class"] == c for r in allm) != n:
        check("matches listed for " + c, sum(r["class"] == c for r in allm), n)
for c, want in (("zSNII", 29), ("SNII", 0), ("pSNIa", 7)):
    check(c + " with a quasar in SDSS or DESI", len({r["cid"] for r in allm if r["class"] == c} | {r["cid"] for r in desi if r["class"] == c and r["spectral_class"] == "qso"}), want)
check("zSNII per cent, SDSS or DESI", 100 * 29 / 357, 8.1, 0.05)
check("pSNIa per cent, SDSS or DESI", 100 * 7 / 624, 1.1, 0.05)
for c, p in (("zSNII", 5.6), ("pSNIa", 0.6)):
    check(c + " per cent", 100 * cls[c][1] / cls[c][0], p, 0.05)
ns = [r for r in allm if r["cid"] == "18782"][0]
check("SN 2007ns (18782): class", ns["class"], "SNIa")
check("SN 2007ns: separation", float(ns["sep_arcsec"]), 0.75, 0.005)
check("SN 2007ns: redshifts agree", abs(float(ns["redshift_in_catalogue"]) - float(ns["redshift_quasar"])), 0, 0.001)

print("-- distance from the centre of the catalogued host")
off = lambda rows: [float(r["host_offset_arcsec"]) for r in rows if r["host_offset_arcsec"]]
desiq = {r["cid"] for r in desi if r["spectral_class"] == "qso"}
a = off(r for r in cand if r["cid"] in sdss | dq)
b = off(r for r in comp if r["class"] == "SNII")
c = off(r for r in comp if r["class"] == "zSNII" and r["quasar_within_1_arcsec"] == "no" and r["cid"] not in desiq)
check("quasars with a host in the catalogue: number", len(a), 570)
check("quasars: median", statistics.median(a), 0.13, 0.005)
check("proven Type II: number", len(b), 56)
check("proven Type II: median", statistics.median(b), 3.4, 0.05)
check("Type II candidates with a galaxy redshift: number", len(c), 325)
check("Type II candidates with a galaxy redshift: median", statistics.median(c), 1.1, 0.05)

print("-- WISE colours: W1 - W2 above 0.6, W1 brighter than 16.5, both errors below 0.1, source within 1.5 arcsec")


def colour(rows):
    x = [float(r["w1_mag"]) - float(r["w2_mag"]) for r in rows if r["w1_mag"] and float(r["w1_mag"]) < 16.5 and float(r["w1_err"]) < .1 and float(r["w2_err"]) < .1]
    return sum(v > .6 for v in x), len(x)


check("quasars", colour(r for r in cand if r["cid"] in sdss | dq), (81, 145))
check("Type II candidates with a galaxy redshift or proven, without a quasar", colour(r for r in comp if r["quasar_within_1_arcsec"] == "no" and r["cid"] not in desiq), (3, 118))
check("candidates without a quasar record", colour(r for r in cand if r["cid"] not in sdss | dq and "DR16Q" not in r["record_within_1_arcsec"]), (65, 276))
for n, d, p in ((81, 145, 56), (3, 118, 3), (65, 276, 24)):
    check(f"{n} of {d} in per cent", 100 * n / d, p, 0.5)

print("ALL NUMBERS AGREE" if not bad else f"{bad} NUMBERS DIFFER")
sys.exit(bool(bad))
