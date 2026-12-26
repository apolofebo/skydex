"""Recomputes the numbers quoted in the entry from the tables in this folder (standard library)."""
import csv, json, math, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
T = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
K = json.load(open(os.path.join(HERE, "results.json")))
year = lambda mjd: 2000 + (mjd - 51544) / 365.25
bad = []

def check(what, value, low, high):
    ok = low <= value <= high
    print("%-74s %10.4g  %s" % (what, value, "ok" if ok else "NOT in %g to %g" % (low, high)))
    if not ok: bad.append(what)

sep = lambda a, b, c, d: math.hypot((a - c) * math.cos(math.radians((b + d) / 2)), b - d) * 3600
S = K["star"]
near = T("gaia_dr4_stars_near_crab.csv")
star = [r for r in near if r["source_id"] == S["gaia_dr4_source_id"]][0]
pulsar = [r for r in near if r["source_id"] == "3403818172572314624"][0]
f = lambda r, k: float(r[k])
check("G magnitude", f(star, "phot_g_mean_mag"), 16.855, 16.865)
check("arcseconds from the pulsar", sep(f(star, "ra"), f(star, "dec"), f(pulsar, "ra"), f(pulsar, "dec")), 55.5, 56.5)
check("parallax of the star, mas", f(star, "parallax"), .385, .395)
check("parallax of the pulsar, mas", f(pulsar, "parallax"), .495, .505)
check("difference in standard errors", (f(pulsar, "parallax") - f(star, "parallax")) / math.hypot(f(pulsar, "parallax_error"), f(star, "parallax_error")), 1.45, 1.55)

# ZTF and Gaia
z = T("ztf.csv")
def drop(obj, band, a, b, base=(0, 2022)):
    m = [(f(r, "mjd"), f(r, "mag")) for r in z if r["object"] == obj and r["band"] == band]
    zero = st.median(v for t, v in m if base[0] < year(t) < base[1])
    return [v - zero for t, v in m if a < t < b]
check("14 September 2023, ZTF red", drop("star", "r", 60201, 60202)[0], 1.14, 1.16)
check("   ZTF green, catalogue value", drop("star", "g", 60201, 60202)[0], 2.4, 2.6)
check("   neighbour star, same red image", abs(drop("neighbour", "r", 60201, 60202, (0, 2030))[0]), 0, .05)
g = [(f(r, "jd_tcb") - 2400000.5, f(r, "g_mag")) for r in T("gaia_alerts.csv")]
zero = st.median(v for t, v in g if year(t) < 2022)
s = [v - zero for t, v in g if 60202 < t < 60203]
check("15 September 2023, Gaia, first passage", s[0], 1.34, 1.36); check("   second passage, 1.8 hours later", s[1], 1.14, 1.16)
d = drop("star", "r", 60519, 60520)
check("28 July 2024, ZTF red, smaller of two images", min(d), 1.25, 1.3); check("   larger", max(d), 1.45, 1.5); check("   number of images", len(d), 2, 2)
check("   neighbour star, largest departure", max(abs(v) for v in drop("neighbour", "r", 60519, 60520, (0, 2030))), 0, .06)
check("usual level in the red between dips, July 2023 to April 2024", st.median(drop("star", "r", 60150, 60420)), .15, .2)
check("   in the green", st.median(drop("star", "g", 60150, 60420)), .35, .42)
check("after September 2024, red", abs(st.median(drop("star", "r", 60560, 61500))), 0, .05)
night = lambda band: [(f(r, "mjd"), v) for r, v in zip([r for r in z if r["object"] == "star" and r["band"] == band and 60150 < f(r, "mjd") < 60420], drop("star", band, 60150, 60420))]
pair = [(a, st.median(b for u, b in night("r") if abs(u - t) < .35)) for t, a in night("g") if any(abs(u - t) < .35 for u, b in night("r"))]
check("fade in the green over fade in the red, same nights", sum(a * b for a, b in pair) / sum(b * b for a, b in pair), 1.8, 2.3)
check("Gaia before 2022, scatter", st.pstdev(v for t, v in g if year(t) < 2022), .015, .025)
half = [v for v in drop("star", "r", 60196, 60197) + drop("star", "r", 60204, 60205)]
check("9 and 17 September 2023, red, both below", max(half), .1, .25)

# Hubble
h = T("hubble_f550m.csv"); zero = st.median(f(r, "star_mag") for r in h if year(f(r, "mjd")) > 2014.5)
v = {r["date"]: f(r, "star_mag") - zero for r in h}
for day, a, b in (("2012-01-08", .08, .1), ("2012-02-10", .17, .19), ("2012-03-12", .415, .43), ("2012-04-22", .15, .17), ("2010-12-13", -.01, .02)): check("Hubble " + day, v[day], a, b)
check("   scatter of the neighbour star", st.pstdev(f(r, "neighbour_mag") for r in h if r["neighbour_mag"]), 0, .03)
c = T("hubble_2024.csv"); o = [f(r, "change_mag") for r in c if r["object"] == "other"]
check("Hubble 23 February 2024", [f(r, "change_mag") for r in c if r["object"] == "star"][0] - st.median(o), .27, .29); check("   scatter of the others", st.pstdev(o), .015, .03)

e = T("hubble_1994_2008.csv"); long = {r["date"] for r in e if r["method"] == "outer light"}; o = [f(r, "fainter_mag") for r in e if r["method"] == "outer light" and r["date"] in long]
check("Hubble 1994 to 2001: number of dates", len(long), 17, 17); check("   scatter", st.pstdev(o), .05, .1); check("   largest fade", max(o), .1, .15)
check("Hubble 29 January 2008", max(abs(f(r, "fainter_mag")) for r in e if r["date"] == "2008-01-29"), 0, .01)
o = [r for r in e if r["date"] == "1999-10-24"]; check("24 October 1999, the image in F547M", [f(r, "fainter_mag") for r in o if r["filter"] == "F547M"][0], 0, .1)
n = [f(r, "fainter_mag") for r in o if r["filter"] != "F547M"]; check("   number of later images that night", len(n), 7, 7); check("   their median", abs(st.median(n)), 0, .05)
check("   largest departure of the eight images", max(abs(f(r, "fainter_mag")) for r in o), 0, .15); check("normal Hubble dates from October 1999 to April 2001", len({r["date"] for r in e if "1999-10" < r["date"] < "2001-05" and abs(f(r, "fainter_mag")) < .2}), 10, 10)

# SOAR
q = T("soar.csv"); m = lambda day: [f(r, "fainter_than_jan2013_mag") for r in q if r["date"] == day]
check("SOAR 28 December 2011", st.median(m("2011-12-28")), .01, .03); check("   scatter", st.stdev(m("2011-12-28")), .02, .03)
check("SOAR 5 February 2012", m("2012-02-05")[0], .08, .1)

# motion of the gas
e, n = K["gas_motion"]["east_arcsec_per_year"], K["gas_motion"]["north_arcsec_per_year"]; mu = math.hypot(e, n); D = K["distance_kpc"]
check("motion, arcsec per year", mu, .0705, .0715); speed = 4.74047 * mu * D * 1000; check("   km/s at 2 kpc", speed, 665, 680)
check("distance of the gas from the star in October 1999, arcsec", mu * 24.33, 1.65, 1.75)
C = K["expansion_centre"]; r = sep(S["ra_deg"], S["dec_deg"], C["ra_deg"], C["dec_deg"]); check("arcseconds from the centre of the expansion", r, 62.5, 64)
away = math.degrees(math.atan2((S["ra_deg"] - C["ra_deg"]) * math.cos(math.radians(22.01)), S["dec_deg"] - C["dec_deg"]) - math.atan2(e, n)); check("angle between motion and direction away from the centre", abs(away), 0, 6); check("distance of the tip from the star in March 2012, arcsec", mu * 11.95, .8, .87)
sp = [(f(x, "vacuum_wavelength_A"), f(x, "at_the_star")) for x in T("sitelle_spectrum.csv")]; base = st.median(b for a, b in sp if 6640 < a < 6670); vel = []
for rest in (6718.29, 6732.67):
    w = [(a, b - base) for a, b in sp if abs(a - rest * (1 + 570 / 299792.458)) < 2.5]; vel.append((sum(a * b for a, b in w) / sum(b for a, b in w) / rest - 1) * 299792.458)
check("radial velocity of the sulphur lines, km/s", st.mean(vel), 555, 585)
check("parsecs behind the centre", 570 * (r / mu) * 3.15576e7 / 3.0857e13, .48, .56)
check("width of a clump that takes 5 days, au", speed * 5 * 86400 / 1.495979e8, 1.8, 2.0)
check("Hubble pixel of 0.04 arcsec, au", .04 * D * 1000, 79, 81)

# forecast
p = T("gas_path.csv"); peaks = [max((f(x, k), f(x, "year")) for x in p)[1] for k in ("oi_from_1999", "sii_from_1999", "sii_from_1994")]
check("earliest peak of the gas", min(peaks), 2033, 2037); check("latest peak of the gas", max(peaks), 2033, 2037)
check("lowest value of the three between 2030.5 and 2038", min(f(x, k) for x in p for k in ("oi_from_1999", "sii_from_1999", "sii_from_1994") if 2030.5 <= f(x, "year") <= 2038), 1.25, 3)

# Webb
j = T("jwst_stars.csv"); ratio = lambda x: f(x, "f1130w_uJy") / f(x, "f480m_uJy"); o = [ratio(x) for x in j if x["object"] == "other" and f(x, "f560w_uJy") > 25 and f(x, "bp_rp") < 2.4]
own = [ratio(x) for x in j if x["object"] == "star"][0]; check("light at 11.3 micron against 15 other stars", own / st.median(o), 1.2, 1.35); check("   scatter of the others", st.stdev(o) / st.median(o), .2, .35); check("   number of others", len(o), 15, 15)

# chance
k = K["gaia_dr4_counts"]; total = k["stars"] / 1e7 * k["largest_random_index"]; fades = T("gaia_fading_alerts.csv")
check("stars brighter than G 17.5 within 2.5 arcmin", len(near), 41, 41); check("   in the whole sky, million", total / 1e6, 217, 220); check("fading alerts of such stars", len(fades), 308, 308)
check("one unrelated fade here: 1 in", total / (len(near) * len(fades)), 16500, 18000)

print("ALL QUOTED NUMBERS REPRODUCED" if not bad else "FAILED: " + "; ".join(bad)); raise SystemExit(bool(bad))
