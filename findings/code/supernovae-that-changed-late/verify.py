"""Recomputes the numbers of the entry from the tables in this folder (standard library only)."""
import csv, math, os, sys
from datetime import date
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ztf_lightcurve as z

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda f: list(csv.DictReader(open(os.path.join(HERE, f))))
bad = []


def check(what, got, want, tol):
    ok = abs(got - want) <= tol
    print("%-72s %10.3f  quoted %-8g %s" % (what, got, want, "ok" if ok else "DIFFERS"))
    if not ok:
        bad.append(what)


def yes(what, ok):
    print("%-72s %s" % (what, "ok" if ok else "DIFFERS"))
    if not ok:
        bad.append(what)


O = {r["name"]: r for r in read("objects.csv")}
R = read("radio.csv")
age = lambda r: (date.fromisoformat(r["date"]) - date.fromisoformat(O[r["object"]]["exploded"])).days / 365.25
lum = lambda mJy, Mpc: 4 * math.pi * (Mpc * 3.0857e24) ** 2 * mJy * 1e-26

# SN 2004et
v = [r for r in R if r["object"] == "SN 2004et" and r["telescope"] == "VLASS"]
f, e = [float(r["flux_mJy"]) for r in v], [float(r["error_mJy"]) for r in v]
check("SN 2004et: age at the first VLASS image (years)", age(v[0]), 15, 0.5)
check("SN 2004et: age at the last VLASS image (years)", age(v[2]), 20, 0.5)
check("SN 2004et: rise factor", f[2] / f[0], 2.5, 0.06)
cal = lambda i: math.hypot(e[i], 0.08 * f[i])
check("SN 2004et: rise in standard errors, 8 % calibration error included", (f[2] - f[0]) / math.hypot(cal(0), cal(2)), 5.5, 0.1)
F = read("vlass_field_sources.csv")
ch = max(abs(float(r[k]) / float(r["flux_2019_mJy"]) - 1) for r in F for k in ("flux_2021_mJy", "flux_2024_mJy"))
check("largest change among the five other sources (percent)", 100 * ch, 5, 0.3)
B = read("vlass_inband.csv")
a, w = [], []
for r in B:
    p, q, ep, eq = (float(r[k]) for k in ("flux_tt0_mJy", "flux_tt1_mJy", "error_tt0", "error_tt1"))
    a.append(q / p); w.append(1 / ((eq / p) ** 2 + (q / p * ep / p) ** 2))
check("SN 2004et: mean spectral index inside the band", sum(x * y for x, y in zip(a, w)) / sum(w), 1.9, 0.05)
check("SN 2004et: its error", sum(w) ** -0.5, 0.2, 0.05)
idx = [float(r[k]) for r in F for k in ("index_2019", "index_2021", "index_2024")]
check("lowest index of the other sources", min(idx), -1.2, 0.06)
check("highest index of the other sources", max(idx), 0.2, 0.06)
lo = [r for r in R if r["telescope"] == "LOFAR"][0]
check("LOFAR limit, 3 standard errors (mJy)", 3 * float(lo["error_mJy"]), 0.7, 0.02)
check("144 MHz flux of a source with index -0.7 (mJy)", f[0] * (144 / 3000) ** -0.7, 9, 0.4)
yes("Webb: no filter brighter in 2023 than in 2022", all(float(r["flux_2023_over_2022"]) < 1 for r in read("webb.csv")))
yr = 20 * 3.156e7
for speed, want in ((5e8, 5.5), (1e9, 11)):
    check("SN 2004et: width of a shell at %d km/s (milliarcsec)" % (speed / 1e5), 2 * speed * yr / (7.7 * 3.0857e24) * 206265e3, want, 0.6)

# PTF10xfl
v = [r for r in R if r["object"] == "PTF10xfl" and r["telescope"] == "VLASS"]
s = [r for r in R if r["object"] == "PTF10xfl" and r["telescope"] == "ASKAP"]
f, e = [float(r["flux_mJy"]) for r in v], [float(r["error_mJy"]) for r in v]
check("PTF10xfl: age at the first VLASS image (years)", age(v[0]), 7, 0.1)
check("PTF10xfl: age at the second VLASS image (years)", age(v[1]), 10, 0.2)
check("PTF10xfl: age at the second ASKAP image (years)", age(s[1]), 10, 0.4)
check("PTF10xfl: age at the third ASKAP image (years)", age(s[2]), 13, 0.4)
for r in s:
    yes("PTF10xfl: ASKAP detection above 4.5 standard errors (%s MHz)" % r["frequency_MHz"], float(r["flux_mJy"]) > 4.5 * float(r["error_mJy"]))
check("PTF10xfl: luminosity at 184 Mpc (1e28 erg/s/Hz)", lum(f[0], 184) / 1e28, 5, 0.3)
check("PTF10xfl: luminosity at 222 Mpc (1e28 erg/s/Hz)", lum(f[0], 222) / 1e28, 7, 0.1)
check("PTF10xfl: lowest ratio to the middle peak 10^25.5, in thousands", lum(f[0], 184) / 10 ** 25.5 / 1e3, 1.5, 0.05)


def wmean(x, y):
    w = [1 / b ** 2 for b in y]
    return sum(p * q for p, q in zip(w, x)) / sum(w), sum(w) ** -0.5


m1, s1 = wmean(f[:2], e[:2]); m2, s2 = wmean(f[2:], e[2:])
check("PTF10xfl: light lost between the two pairs of images (percent)", 100 * (1 - m2 / m1), 62, 1)
check("PTF10xfl: its error", 100 * m2 / m1 * math.hypot(s1 / m1, s2 / m2), 10, 1)
c = 0.08 / math.sqrt(2)
check("PTF10xfl: fade in standard errors, calibration error included", (m1 - m2) / math.sqrt(s1**2 + s2**2 + (c * m1) ** 2 + (c * m2) ** 2), 4.4, 0.1)

# SN 2024pkt, ZTF
rows = z.load(); zero = z.zero_levels(rows); c = z.corrected(rows, zero)
q = z.binned(c, "r", 315, 450, "598"); p = z.binned(c, "r", 630, 690, "598"); t = z.binned(c, "r", 150, 185)
check("SN 2024pkt: r magnitude, days 315 to 450", z.mag(q[1]), 19.76, 0.015)
check("SN 2024pkt: r magnitude, days 630 to 690", z.mag(p[1]), 19.42, 0.015)
eq, ep = (math.hypot(x[2], zero["r", "598"][1]) for x in (q, p))
check("SN 2024pkt: error of the first (mag)", 1.0857 * eq / q[1], 0.05, 0.006)
check("SN 2024pkt: error of the second (mag)", 1.0857 * ep / p[1], 0.08, 0.005)
check("SN 2024pkt: rise factor in r, field 598", p[1] / q[1], 1.4, 0.05)
check("SN 2024pkt: rise in standard errors, field 598", (p[1] - q[1]) / math.hypot(q[2], p[2]), 3.9, 0.06)
q2, p2 = z.binned(c, "r", 290, 315, "1594"), z.binned(c, "r", 630, 690, "1594")
check("SN 2024pkt: field 1594, first day", q2[0], 305, 1)
check("SN 2024pkt: field 1594, last day", p2[0], 665, 1)
check("SN 2024pkt: rise factor in r, field 1594", p2[1] / q2[1], 1.2, 0.05)
check("SN 2024pkt: rise in standard errors, field 1594", (p2[1] - q2[1]) / math.hypot(q2[2], p2[2]), 3.6, 0.06)
check("SN 2024pkt: r magnitude on day 164", z.mag(t[1]), 19.3, 0.05)
check("SN 2024pkt: r magnitude that decay (111.3 days) leaves on day 660", z.mag(t[1]) + 1.0857 * (660 - t[0]) / 111.3, 24, 0.15)
g0, g1 = z.binned(c, "g", 150, 185), z.binned(c, "g", 400, 560)
check("SN 2024pkt: g magnitude, days 150 to 185", z.mag(g0[1]), 19.7, 0.05)
check("SN 2024pkt: g magnitude, days 400 to 560", z.mag(g1[1]), 21.2, 0.05)

# SN 2024pkt, place
P = [r for r in read("ztf_positions.csv") if r["day_from"] == "630"]
for r in P:
    check("SN 2024pkt: late light from the supernova, field %s (arcsec)" % r["field"], math.hypot(float(r["east_arcsec"]), float(r["north_arcsec"])), 0.1, 0.05)
cen = [(float(r["east_arcsec"]), float(r["north_arcsec"])) for r in read("galaxy_centre.csv")]
check("SN 2024pkt: middle of the galaxy west of the supernova (arcsec)", -sum(x for x, _ in cen) / len(cen), 0.4, 0.05)

# SN 2024pkt, SPHEREx and NEOWISE
S = read("spherex_exposures.csv")


def epoch(name, a, b):
    v = [r for r in S if r["object"] == name and a < float(r["mjd"]) < b]
    m, e = wmean([float(r["flux_fit_mJy"]) for r in v], [float(r["error_fit"]) for r in v])
    chi = sum((float(r["flux_fit_mJy"]) - m) ** 2 / float(r["error_fit"]) ** 2 for r in v) / (len(v) - 1)
    return m, e * math.sqrt(max(1, chi)), sum(float(r["mjd"]) for r in v) / len(v) - z.PEAK


a, b = epoch("SN 2024pkt", 60700, 60960), epoch("SN 2024pkt", 61090, 61260)
check("SN 2024pkt: SPHEREx, day of the first visit", a[2], 330, 5)
check("SN 2024pkt: SPHEREx, day of the last visit", b[2], 700, 5)
check("SN 2024pkt: rise at 3.8 to 5 micrometres (mJy)", b[0] - a[0], 0.28, 0.01)
check("SN 2024pkt: its error", math.hypot(a[1], b[1]), 0.08, 0.006)
o = [abs(epoch("galaxy %d" % i, 61090, 61260)[0] - epoch("galaxy %d" % i, 60700, 60960)[0]) for i in range(1, 5)]
check("largest change of the four other galaxies (mJy)", max(o), 0.04, 0.006)
H = read("host_level.csv")
k = [float(r["spherex_4.6um_mJy"]) / float(r["unwise_4.6um_mJy"]) for r in H[1:]]
mk = sum(k) / 4; sk = math.sqrt(sum((x - mk) ** 2 for x in k) / 3)
u, sp, es = (float(H[0][x]) for x in ("unwise_4.6um_mJy", "spherex_4.6um_mJy", "error_spherex_4.6um"))
check("SN 2024pkt: excess at 4.6 micrometres over the galaxy (mJy)", sp - mk * u, 1.2, 0.05)
check("SN 2024pkt: its error", math.hypot(es, sk * u), 0.2, 0.03)
N = read("neowise_visits.csv")
for band in ("flux_3.4um_mJy", "flux_4.6um_mJy"):
    x = [float(r[band]) for r in N]; m = sum(x) / len(x)
    yes("NEOWISE 2013 to 2024: scatter of the galaxy at most 3 percent (%s)" % band[5:10], math.sqrt(sum((y - m) ** 2 for y in x) / (len(x) - 1)) / m <= 0.03)

print("\nALL QUOTED NUMBERS REPRODUCED" if not bad else "\nDIFFERENT: %s" % bad)
