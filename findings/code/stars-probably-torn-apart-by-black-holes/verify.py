"""Recomputes the quoted numbers from the tables in this folder. Standard library only. Usage: python3 verify.py"""
import csv
import math
import os

D = os.path.dirname(os.path.abspath(__file__))
bad = 0


def tab(name):
    return list(csv.DictReader(open(os.path.join(D, name))))


def check(what, got, want, tol):
    global bad
    ok = abs(got - want) <= tol
    bad += not ok
    print(("ok   " if ok else "FAIL ") + f"{what}: {got:.4g}" + ("" if ok else f"   expected {want} +- {tol}"))


def median(x):
    x = sorted(x)
    n = len(x)
    return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2


def med(x):
    m = median(x)
    return m, 1.2533 * 1.4826 * median([abs(v - m) for v in x]) / len(x) ** 0.5


def mean(v, w):
    return sum(a * b for a, b in zip(v, w)) / sum(w)


def poisson_limits(n):
    """3 sigma (one-sided 0.00135) lower and upper limit for n counts; n may be fractional"""
    def cdf(k, m):  # regularised upper gamma function Q(k + 1, m)
        a, term, s, i = k + 1, 1 / (k + 1), 1 / (k + 1), 0
        while term > 1e-15 * s:
            i += 1
            term *= m / (a + i)
            s += term
        return 1 - s * math.exp(-m + a * math.log(m) - math.lgamma(a))

    def solve(f):
        lo, hi = 1e-6, 100.0
        for _ in range(80):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) else (lo, mid)
        return lo
    return solve(lambda m: 1 - cdf(n - 1, m) < 0.00135), solve(lambda m: cdf(n, m) > 0.00135)


def distance_cm(z):
    """luminosity distance, flat universe, H0 = 70 km/s/Mpc, matter 0.3"""
    n = 1000
    s = sum((1 if i in (0, n) else 4 if i % 2 else 2) / math.sqrt(0.3 * (1 + z * i / n) ** 3 + 0.7) for i in range(n + 1)) * z / n / 3
    return (1 + z) * s * 299792.458 / 70 * 3.0857e24


print("AT 2022czy, visible light")
v = [(float(r["mjd"]), float(r["flux_uJy"]), r["telescope"], r["filter"]) for r in tab("at2022czy_visible.csv")]
for name, want in (("ATLAS", 1.35), ("Catalina Mt Lemmon", 1.52)):
    s = [x for x in v if x[2].startswith(name) and x[3] != "cyan"]
    quiet, eq = med([x[1] for x in s if x[0] < 60440 or x[0] > 60600])
    flare, ef = med([x[1] for x in s if 60452 < x[0] < 60505])
    r = flare / quiet
    check(name + ": flare over quiet", r, want, 0.01)
    check("   its error", r * math.hypot(eq / quiet, ef / flare), 0.03, 0.01)
top = [x[1] for x in v if x[2].startswith("ATLAS") and x[3] == "orange" and 60463 <= x[0] < 60478]
early = [x[1] for x in v if x[2].startswith("ATLAS") and x[3] == "orange" and 60448 <= x[0] < 60463]
late = [x[1] for x in v if x[2].startswith("ATLAS") and x[3] == "orange" and 60485 <= x[0] < 60507]
check("ATLAS, 2 to 16 June 2024 (microjansky)", median(top), 192, 4)
check("   18 May to 1 June", median(early), 175, 6)
check("   24 June to 15 July", median(late), 175, 6)

print("AT 2022czy, ultraviolet")
u = {r["observation"]: r for r in tab("at2022czy_ultraviolet.csv") if r["filter"] == "uvm2"}
a, b = u["00015071008"], u["00015071023"]
fa, ea, fb, eb = float(a["rate_corrected_by_stars"]), float(a["error"]), float(b["rate_corrected_by_stars"]), float(b["error"])
check("28 May 2024 over 5 July 2023", fb / fa, 6.3, 0.05)
check("   its error", fb / fa * math.hypot(ea / fa, eb / fb), 0.7, 0.05)
check("23 July 2024 over 5 July 2023", float(u["00015071027"]["rate_corrected_by_stars"]) / fa, 2.4, 0.06)

print("AT 2022czy, X-rays")
x = tab("at2022czy_xrays.csv")


def swift(lo, hi):
    s = [r for r in x if r["telescope"] == "Swift XRT" and lo < float(r["mjd"]) < hi]
    t, n, k = (sum(float(r[c]) for r in s) for c in ("exposure_s", "counts", "background_counts"))
    return len(s), 1e3 * (n - k) / t, 1e3 * math.sqrt(n + 1) / t


def nicer(lo, hi):
    s = [r for r in x if r["telescope"] == "NICER" and lo < float(r["mjd"]) < hi]
    w = [float(r["exposure_s"]) for r in s]
    return mean([float(r["rate"]) for r in s], w), math.sqrt(sum((float(r["error"]) * q) ** 2 for r, q in zip(s, w))) / sum(w)


n, r0, e0 = swift(60000, 60440)
check("Swift visits June 2023 to March 2024", n, 17, 0)
check("   counts per 1000 s", r0, 46.0, 0.1)
check("   error", e0, 1.0, 0.05)
n, r1, e1 = swift(60440, 60800)
check("Swift visits 28 May 2024 to March 2025", n, 19, 0)
check("   counts per 1000 s", r1, 0.36, 0.01)
check("   error", e1, 0.15, 0.01)
check("   drop at least (3 sigma)", r0 / (r1 + 3 * e1), 57, 3)
check("Swift March to May 2022", swift(59600, 59800)[1], 0.36, 0.02)
back = nicer(59700, 59720)[0]
on, off = nicer(60441, 60443), nicer(60456, 60457)
check("NICER February to April 2024, background taken off", nicer(60350, 60430)[0] - back, 1.08, 0.01)
check("NICER 12 May 2024, background taken off", on[0] - back, 1.21, 0.02)
check("NICER 26 May 2024, background taken off", off[0] - back, 0.01, 0.02)
g = tab("at2022czy_radio.csv")
check("VLASS 1 June 2024 (mJy per beam)", float(g[2]["flux_mJy_per_beam"]), 6.3, 0.05)
check("VLASS November 2021, 3 sigma", 3 * float(g[1]["error"]), 0.36, 0.01)

print("AT 2022jai")
z = tab("at2022jai_visible.csv")
for f, want, peak in (("g", 49, 4.9), ("r", 46, 2.9)):
    s = [(float(r["mjd"]), float(r["flux_uJy"]), float(r["error_uJy"])) for r in z if r["filter"] == f]
    q = [a for a in s if a[0] < 59660 or a[0] > 60200]
    level = mean([a[1] for a in q], [a[2] ** -2 for a in q])
    p = [a for a in s if 59708 < a[0] < 59715]
    ex = mean([a[1] for a in p], [a[2] ** -2 for a in p]) - level
    check(f"ZTF {f}, 10 to 14 May 2022, above the quiet level (microjansky)", ex, want, 1.5)
    check("   total over quiet", ex / level + 1, peak, 0.1)
    if f == "r":
        w = [a for a in s if 59668 < a[0] < 59690]
        check("   9 April 2022 and before, excess", mean([a[1] for a in w], [a[2] ** -2 for a in w]) - level, 0, 5)
c = tab("candidates_xrays.csv")
band = lambda t: [(float(r["flux_erg_cm2_s"]), float(r["error"]), r["band_keV"]) for r in c if r["object"] == "AT 2022jai" and r["telescope"].startswith(t)]
ero, xmm = band("eROSITA"), band("XMM")
before, eb = sum(r[0] for r in ero), math.sqrt(sum(r[1] ** 2 for r in ero))
after = sum(r[0] for r in xmm)
check("XMM-Newton flux, 0.2 to 2 keV (1e-13)", after * 1e13, 4.8, 0.05)
check("   over eROSITA 2019", after / before, 46, 0.5)
check("   at least (3 sigma)", after / (before + 3 * eb), 23.9, 0.5)
check("   part of the flux below 1 keV", sum(r[0] for r in xmm[:2]) / after, 0.96, 0.01)
check("   luminosity at z = 0.1868 (1e43 erg/s)", after * 4 * math.pi * distance_cm(0.1868) ** 2 / 1e43, 4.7, 0.2)
w = tab("at2022jai_infrared.csv")
for b, want in (("W1", 1.22), ("W2", 1.25)):
    r = [float(q["flux_to_2024_nmgy_vega"]) / float(q["flux_to_2020_nmgy_vega"]) for q in w if q["band"] == b]
    check(f"WISE stacks {b}, galaxy", r[0], want, 0.01)
    check("   neighbours", median(r[1:]), 1.0, 0.01)
    check("   neighbours, scatter", 1.4826 * median([abs(k - median(r[1:])) for k in r[1:]]), 0.03, 0.015)

print("2MASX J13042654-2027357")
p = {r["band"]: r for r in tab("j1304_panstarrs_neighbours.csv") if not r["object"].startswith("neigh")}
for b, want in (("r", 0.91), ("i", 0.60), ("z", 0.53), ("y", 0.40)):
    check(f"Pan-STARRS {b}: magnitudes brighter in 2012 and 2013", float(p[b]["mag_quiet"]) - float(p[b]["mag_2012_2013"]), want, 0.006)
    d = [float(r["mag_quiet"]) - float(r["mag_2012_2013"]) for r in tab("j1304_panstarrs_neighbours.csv") if r["band"] == b and r["object"].startswith("neigh")]
    check(f"   {len(d)} neighbours", median(d), 0.0, 0.01)
check("   red light over quiet", 10 ** (0.4 * (float(p["r"]["mag_quiet"]) - float(p["r"]["mag_2012_2013"]))), 2.3, 0.03)
s = tab("j1304_panstarrs.csv")
hi = [r for r in s if r["filter"] == "r" and 55900 < float(r["mjd"]) < 56500]
lo = [r for r in s if r["filter"] == "r" and not 55900 < float(r["mjd"]) < 56500]
dra = (median([float(r["ra_deg"]) for r in hi]) - median([float(r["ra_deg"]) for r in lo])) * math.cos(math.radians(20.46)) * 3600
dde = (median([float(r["dec_deg"]) for r in hi]) - median([float(r["dec_deg"]) for r in lo])) * 3600
check("   shift of the centre (arcsec)", math.hypot(dra, dde), 0.03, 0.03)
y = [float(r["median_mag_r"]) for r in tab("j1304_ztf_r_by_year.csv")]
check("ZTF 2018 to 2025, spread of the yearly medians (mag)", max(y) - min(y), 0.04, 0.005)
W = tab("wise.csv")


def w2(name, col="w2_mag"):
    return [(float(r["mjd"]), float(r[col])) for r in W if r["object"].startswith(name)]


s = w2("2MASX J1304")
q = median([m for t, m in s if t < 55800])
check("WISE 4.6 micron January 2014 over quiet", 10 ** (0.4 * (q - [m for t, m in s if 56600 < t < 56700][0])), 2.7, 0.05)
check("   January 2015", 10 ** (0.4 * (q - [m for t, m in s if 57000 < t < 57100][0])), 1.8, 0.05)
check("   July 2015", 10 ** (0.4 * (q - [m for t, m in s if 57200 < t < 57250][0])), 2.5, 0.05)

print("WISEA J061745.68-581822.6")
s = w2("WISEA J0617")
quiet = [m for t, m in s if t < 59700]
q = median(quiet)
check("WISE 4.6 micron, last three visits over quiet", 10 ** (0.4 * (q - median([m for t, m in s if t > 60000]))), 1.4, 0.02)
check("   October 2022 over quiet", 10 ** (0.4 * (q - [m for t, m in s if 59800 < t < 59900][0])), 1.18, 0.02)
s1 = w2("WISEA J0617", "w1_mag")
check("   3.4 micron", 10 ** (0.4 * (median([m for t, m in s1 if t < 59700]) - median([m for t, m in s1 if t > 60000]))), 1.17, 0.02)
for i in range(1, 5):
    s = w2(f"neighbour {i}")
    check(f"   neighbour {i}", 10 ** (0.4 * (median([m for t, m in s if t < 59700]) - median([m for t, m in s if t > 59950]))), 1.0, 0.03)

print("X-rays of the last two: XMM-Newton slew against eROSITA")
a, one, b = [r for r in c if r["object"].startswith("2MASX")]
f, k = float(a["flux_erg_cm2_s"]), float(a["counts"])
f0, e0 = float(b["flux_erg_cm2_s"]), float(b["error"])
check("2MASX: XMM-Newton flux over eROSITA 2019 to 2021", f / f0, 69, 0.5)
check("   at least (XMM-Newton 3 sigma low, eROSITA 3 sigma high)", f * poisson_limits(k)[0] / k / (f0 + 3 * e0), 9.3, 0.1)
check("   luminosity in 2013 (1e43 erg/s)", f * 4 * math.pi * distance_cm(0.0534) ** 2 / 1e43, 1.2, 0.05)
check("   luminosity in 2019 to 2021 (1e41 erg/s)", f0 * 4 * math.pi * distance_cm(0.0534) ** 2 / 1e41, 1.8, 0.05)
ECF, PART = 9.31e-13, 0.75  # erg/cm2 per count, part of the light within 30 arcsec
a, b, d = [r for r in c if r["object"].startswith("WISEA")]
f, k = float(a["flux_erg_cm2_s"]), float(a["counts"])
up = (poisson_limits(float(b["counts"]))[1] - float(b["background_counts"])) / PART / 512 * ECF
check("WISEA: eROSITA limit of 2020, 3 sigma (1e-14)", up * 1e14, 2.4, 0.1)
check("   XMM-Newton flux over the limit", f / up, 85, 1)
check("   the same with the XMM-Newton counts 3 sigma low", f / up * poisson_limits(k)[0] / k, 24.8, 0.1)
check("   XMM-Newton flux over the faint sources of eROSITA DR2 nearby", f / float(d["flux_erg_cm2_s"]), 300, 5)
check("   luminosity (1e43 erg/s)", f * 4 * math.pi * distance_cm(0.073) ** 2 / 1e43, 2.7, 0.15)

print("ALL QUOTED NUMBERS REPRODUCED" if not bad else f"{bad} NUMBERS DIFFER")
raise SystemExit(bool(bad))
