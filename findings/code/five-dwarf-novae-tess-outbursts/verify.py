#!/usr/bin/env python3
"""Recomputes the numbers quoted for the five dwarf novae from the tables in this folder.
Standard library only, a few seconds. Exit code 0 when every check passes.

  python3 findings/code/five-dwarf-novae-tess-outbursts/verify.py
  python3 findings/code/five-dwarf-novae-tess-outbursts/verify.py --blind     also searches 5 to 60 cycles per day in J114358 (longer)"""
import csv, datetime, math, os, random, sys
from bisect import bisect_left, bisect_right
from statistics import mean, median

HERE = os.path.dirname(os.path.abspath(__file__))
D, Z, J, C, A = "Gaia J0856-7423", "ZTF20aavtfxl", "J114358", "AT 2022iwn", "ZTF19actnsda"
TAU = 2 * math.pi
bad = []


def table(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(text, value, target, tol):
    ok = abs(value - target) <= tol + 1e-9
    print(f"{'ok  ' if ok else 'FAIL'} {text}: {value:.5g} (quoted {target}, allowed {tol})")
    if not ok:
        bad.append(text)


def same(text, value, target):
    ok = value == target
    print(f"{'ok  ' if ok else 'FAIL'} {text}: {value}" + ("" if ok else f" (quoted {target})"))
    if not ok:
        bad.append(text)


def solve(M, v):
    n = len(v)
    M = [list(row) + [x] for row, x in zip(M, v)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                k = M[r][i] / M[i][i]
                M[r] = [x - k * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def least_squares(X, y):
    n = len(X[0])
    return solve([[sum(r[i] * r[j] for r in X) for j in range(n)] for i in range(n)], [sum(r[i] * b for r, b in zip(X, y)) for i in range(n)])


day = lambda mjd: str(datetime.date(1858, 11, 17) + datetime.timedelta(days=math.floor(mjd)))
stars = {r["star"]: r for r in table("stars.csv")}
out = table("outbursts.csv")

print("1. THE LIST: positions, outbursts, telescopes")
for s, ra, dec, mag, band in ((D, 134.2067, -74.3867, 22.0, "g"), (Z, 262.4939, 69.6646, 23.4, "g"), (J, 175.9947, -69.1170, 19.7, "G"), (C, 252.3861, -89.1203, 22.3, "g"), (A, 88.3459, -25.1661, 21.0, "g")):
    check(f"{s}: right ascension", float(stars[s]["ra_deg"]), ra, 5.1e-5)
    check(f"{s}: declination", float(stars[s]["dec_deg"]), dec, 5.1e-5)
    check(f"{s}: quiet {band} magnitude", float(stars[s]["quiet_mag"]), mag, 0.051)
    same(f"{s}: band", stars[s]["quiet_band"], band)
check("AT 2022iwn: degrees from the south celestial pole", 90 + float(stars[C]["dec_deg"]), 0.9, 0.05)
same("outbursts in all", len({(r["star"], r["outburst"]) for r in out}), 39)
seen = lambda s: {n: {r["telescope"] for r in out if r["star"] == s and r["outburst"] == n} for n in {r["outburst"] for r in out if r["star"] == s}}
for s, n, by in ((D, 10, {"Gaia": 6, "TESS": 4}), (Z, 9, {"ATLAS": 1, "ZTF": 8, "TESS": 3}), (J, 5, {"Gaia": 2, "TESS": 3}), (C, 9, {"Gaia": 6, "TESS": 2, "SkyMapper": 1, "ATLAS": 1}), (A, 6, {"ZTF": 4, "TESS": 2, "Gaia": 1})):
    e = seen(s)
    same(f"{s}: outbursts", len(e), n)
    same(f"{s}: by telescope", {t: sum(t in v for v in e.values()) for t in sorted({t for v in e.values() for t in v})}, dict(sorted(by.items())))
both = lambda s, x, y: sum({x, y} <= v for v in seen(s).values())
same("same outburst in TESS and ZTF: ZTF19actnsda, ZTF20aavtfxl", (both(A, "TESS", "ZTF"), both(Z, "TESS", "ZTF")), (1, 3))
same("same outburst in TESS and Gaia, any star", sum(both(s, "TESS", "Gaia") for s in stars), 0)
same("dates agree with the times", [r["date"] for r in out if r["date"] != day(float(r["mjd"]))], [])
dates = lambda s, *t: sorted({r["date"] for r in out if r["star"] == s and r["telescope"] in t})
same(f"{D}, Gaia", dates(D, "Gaia"), ["2014-08-25", "2015-04-07", "2015-11-22", "2017-05-04", "2018-11-19", "2019-07-03"])
same(f"{D}, TESS (2025: the day after the rise began)", dates(D, "TESS"), ["2019-04-02", "2023-04-08", "2023-06-06", "2025-06-24"])
same(f"{J}, Gaia", dates(J, "Gaia"), ["2014-11-27", "2015-08-18"])
same(f"{J}, TESS", dates(J, "TESS"), ["2019-05-11", "2023-05-16", "2026-01-05"])
same(f"{C}, Gaia", dates(C, "Gaia"), ["2015-05-05", "2015-12-13", "2016-12-06", "2018-04-10", "2018-11-21", "2019-04-22"])
same(f"{C}, TESS", dates(C, "TESS"), ["2020-07-05", "2023-06-04"])
same(f"{C}, SkyMapper and ATLAS", dates(C, "SkyMapper", "ATLAS"), ["2019-04-18", "2022-04-28"])
same(f"{A}, TESS", dates(A, "TESS"), ["2020-12-06", "2026-10-19"])
same(f"{A}, ZTF", dates(A, "ZTF"), ["2019-11-18", "2020-12-10", "2020-12-11", "2022-12-23", "2024-03-19"])
same(f"{A}, Gaia", dates(A, "Gaia"), ["2017-01-10"])
same(f"{Z}, ATLAS", dates(Z, "ATLAS"), ["2017-07-21"])
same(f"{Z}, ATLAS alert: time (21.389 July 2017) and reported magnitude", [(r["mjd"], r["magnitude"]) for r in out if r["star"] == Z and r["telescope"] == "ATLAS"], [("57955.389", "18.3")])
x, s = (15 * (17 + 29 / 60 + 58.440 / 3600), 69 + 39 / 60 + 52.69 / 3600), (float(stars[Z]["ra_deg"]), float(stars[Z]["dec_deg"]))
check(f"{Z}: distance of the alert AT 2017fpa (17:29:58.440 +69:39:52.69) from the star (arcsec)", 3600 * math.hypot((x[0] - s[0]) * math.cos(math.radians(s[1])), x[1] - s[1]), 0.6, 0.05)
same(f"{Z}: outbursts in ztf20aavtfxl_outbursts.csv", len(table("ztf20aavtfxl_outbursts.csv")), 9)
gaia, ztf = table("gaia_dr4_passes.csv"), table("ztf19actnsda_ztf_points.csv")
ep = [(float(r["days_since_2010_tcb"]) + 55197, r) for r in table("j114358_gaia_epochs.csv")]
images = table("ztf20aavtfxl_ztf_images.csv")
raw = {(D, "Gaia"): [(float(r["mjd_tdb"]), r["g_mag"]) for r in gaia if r["star"] == D], (C, "Gaia"): [(float(r["mjd_tdb"]), r["g_mag"]) for r in gaia if r["star"] == C],
       (A, "Gaia"): [(float(r["mjd_tdb"]), r["g_mag"]) for r in gaia if r["star"] == A], (A, "ZTF"): [(float(r["mjd"]), r["mag"]) for r in ztf],
       (J, "Gaia"): [(t, r["G"] or r["BP"]) for t, r in ep], (Z, "ZTF"): [(float(r["mjd_utc_mid"]), r["mag_ab"]) for r in images]}
off = 0
for r in out:
    q = raw.get((r["star"], r["telescope"]))
    if q:
        t, m = min(q, key=lambda v: abs(v[0] - float(r["mjd"])))
        off += abs(t - float(r["mjd"])) > 0.001 or abs(float(m) - float(r["magnitude"])) > 0.0051
same("Gaia and ZTF lines of outbursts.csv that differ from the measurements", off, 0)

print("\n2. GAIA J0856-7423, AT 2022iwn, ZTF19actnsda: the outbursts")
tess = {}
for r in table("tess_light_curves.csv"):
    tess.setdefault((r["star"], r["sector"]), []).append((float(r["btjd"]), float(r["flux_e_per_s"])))


def slope(x, y):
    mx, my = mean(x), mean(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)


for star, sector, t0, mag, end, fall, length in ((A, "32", 2189.62, 16.7, 4.9, 0.75, 5), (A, "109", 4333.38, 17.0, 2.4, 1.3, 3), (C, "66", 3099.75, 17.5, 2.0, 1.6, 2),
                                                 (D, "10", 1576.44, 16.9, 2.4, 0.9, 2.5), (D, "64", 3042.79, 17.5, 2.0, 1.25, 2.5), (D, "66", 3101.76, 17.3, 2.0, 1.35, 2.5)):
    d = [(t - t0, f) for t, f in tess[star, sector]]
    peak = median(sorted(f for t, f in d if abs(t) < 1)[-5:])
    check(f"{star}, sector {sector}, peak magnitude in the TESS band", 20.44 - 2.5 * math.log10(peak), mag, 0.1)
    last10 = min(t for t, f in d if t > 0.2 and f < 0.1 * peak)
    check(f"{star}, sector {sector}, days from the peak to a tenth of it", last10, end, 0.25)
    first10 = max(t for t, f in d if t < 0 and f < 0.1 * peak)
    check(f"{star}, sector {sector}, days above a tenth of the peak (quoted in whole days)", last10 - first10, length, 0.6)
    first = min(t for t, f in d if t > 0.3 and f < 0.75 * peak and (sector != "32" or t > 2.5))
    last = min(t for t, f in d if t > first and f < 0.2 * peak)
    s = [(t, -2.5 * math.log10(f)) for t, f in d if first <= t <= last and f > 0]
    check(f"{star}, sector {sector}, fall from 75% to 20% of the peak (mag per day)", slope(*zip(*s)), fall, 0.05)
d = tess[C, "27"]
check("AT 2022iwn, sector 27, July 2020: days from the first image until below half of the plateau (5 or more in all)", min(t for t, f in d if f < 0.5 * median(x for t, x in d if t < 2040)) - 2036.28, 5, 0.2)

print("   December 2020 in TESS and ZTF: share of the peak left at the times of ZTF (magnitude 16.8 = peak, quiet 20.8)")
d = tess[A, "32"]
peak, n = median(sorted(f for t, f in d if abs(t - 2189.62) < 1)[-5:]), 0
for r in ztf:
    t = float(r["mjd"]) + 0.5 - 57000
    if -1 < t - 2189.62 < 5.4:
        near = [f for x, f in d if abs(x - t) < 0.17]
        v = 10 ** (-0.4 * (float(r["mag"]) - 16.8)) - 10 ** (-0.4 * (20.8 - 16.8))
        n += 1
        check(f"{A}, {t - 2189.62:+.1f} d from the peak, ZTF {r['band']} minus TESS", v - sum(near) / len(near) / peak, 0.0, 0.1)
same("ZTF images compared", n, 3)
g = {s: [(float(r["mjd_tdb"]), float(r["g_mag"])) for r in gaia if r["star"] == s] for s in (A, C, D)}
sky = [float(r["mjd"]) for r in out if r["telescope"] == "SkyMapper"][0]
check("AT 2022iwn, April 2019: days from SkyMapper to Gaia, both bright", min(t for t, m in g[C] if t > sky) - sky, 4.4, 0.1)

print("   Brightest, and rise from the quiet star")
low = {s: min(m for t, m in g[s]) for s in g}
zg = min(float(r["mag"]) for r in ztf if r["band"] == "g")
for s, m, b, rise in ((D, low[D], 16.7, 5.3), (C, low[C], 17.3, 5.0), (A, zg, 16.3, 4.7)):
    check(f"{s}: brightest", m, b, 0.051)
    check(f"{s}: magnitudes above the quiet star", float(stars[s]["quiet_mag"]) - m, rise, 0.05)
check(f"{A}: Gaia passes on 2017-01-10, G", low[A], 17.35, 0.01)


def cover(times, days):
    """Days on which an outburst could have started and still been seen (visible for `days`) at one of the times."""
    total, end = 0.0, -1e9
    for t in sorted(times):
        total += t - max(t - days, end) if t > end else 0
        end = max(end, t)
    return total


def poisson(n, m):
    return sum(math.exp(-m + k * math.log(m) - math.lgamma(k + 1)) for k in range(n + 1))


def limits(n):
    """95% range of the true mean when n events are seen."""
    def root(f):
        a, b = 1e-6, 60.0
        for _ in range(80):
            c = (a + b) / 2
            a, b = (c, b) if f(c) else (a, c)
        return a
    return root(lambda m: 1 - poisson(n - 1, m) < 0.025), root(lambda m: poisson(n, m) > 0.025)


def rate(text, T, n, best, short, long_, tol):
    lo, hi = limits(n)
    check(f"{text}: days per outburst", T / n, best, tol[0])
    check("   shortest", T / hi, short, tol[1])
    check("   longest", T / lo, long_, tol[2])


print("   How often (days between outbursts, with the 95% range)")
visits = {s: [float(r["mjd_tdb"]) for r in table("gaia_visits.csv") if r["star"] == s] for s in (D, C)}
sec = {s: [r for r in table("tess_checked_days.csv") if r["star"] == s] for s in (A, C, D)}
days = {s: sum(float(r["days_checked"]) for r in sec[s]) for s in sec}
found = {s: sum(int(r["outbursts"]) for r in sec[s]) for s in sec}
for s, looks, best, short, long_ in ((D, 55, 28, 13, 76), (C, 56, 29, 13, 78)):
    v = sorted(visits[s])
    same(f"{s}, separate looks by Gaia (more than 3 d apart)", 1 + sum(b - a > 3 for a, b in zip(v, v[1:])), looks)
    rate(f"{s}, Gaia alone, 6 outbursts, each seen for 3 d", cover(v, 3), 6, best, short, long_, (1, 1, 3))
for s, n, q, best, short, long_ in ((D, 4, 283, 70, 28, 260), (C, 2, 136, 70, 19, 560), (A, 2, 215, 108, 30, 890)):
    same(f"{s}, outbursts in the checked TESS days", found[s], n)
    check(f"{s}, checked days in TESS", days[s], q, 1)
    rate(f"{s}, TESS alone", days[s], n, best, short, long_, (2, 1, 12))
for s, best, short, long_ in ((D, 45, 25, 94), (C, 39, 20, 90)):
    rate(f"{s}, TESS and Gaia together", days[s] + cover(visits[s], 3), found[s] + 6, best, short, long_, (1, 1, 3))
span = {"32": (2174.2, 2200.2), "33": (2201.7, 2227.6), "87": (3663.0, 3689.9), "6": (1468.3, 1490.0)}      # overlap with TESS counts once
inside = lambda t: any(a - 0.5 < t + 0.5 - 57000 < b + 0.5 for a, b in span.values())
looks = [float(r["mjd"]) for r in ztf if float(r["limit"]) > 19.3] + [float(r["mjd_tdb"]) for r in gaia if r["star"] == A]
rate(f"{A}, TESS, ZTF and Gaia together, each seen for 4 d", days[A] + cover([t for t in looks if not inside(t)], 4), 6, 90, 41, 245, (3, 2, 8))

print("   The X-ray source beside ZTF19actnsda")
x = (15 * (5 + 53 / 60 + 23.3 / 3600), -(25 + 9 / 60 + 57 / 3600))           # from its name, good to about 1 arcsec
s = (float(stars[A]["ra_deg"]), float(stars[A]["dec_deg"]))
check("distance from the star (arcsec, position from the name)", 3600 * math.hypot((x[0] - s[0]) * math.cos(math.radians(s[1])), x[1] - s[1]), 3.8, 1)
check("chance of an unrelated source within 8.6 arcsec (454 sources within 1.5 degrees)", 454 / (math.pi * 1.5 ** 2) * math.pi * (8.6 / 3600) ** 2, 0.001, 0.0003)

print("\n3. GAIA J0856-7423: the superhumps, TESS sector 93")
S93 = [(float(r["btjd"]), float(r["flux_e_per_s"])) for r in table("gaia_j0856_tess_sector93.csv")]


def straight(lo, hi):
    """Remove a cubic curve; leave out points more than 4.5 robust standard deviations away."""
    d = [(t, f) for t, f in S93 if lo < t < hi]
    m = (lo + hi) / 2
    for _ in range(2):
        X = [[1, t - m, (t - m) ** 2, (t - m) ** 3] for t, f in d]
        c = least_squares(X, [f for t, f in d])
        trend = [sum(a * b for a, b in zip(c, x)) for x in X]
        res = [f - q for (t, f), q in zip(d, trend)]
        lim = 4.5 * 1.4826 * median([abs(x) for x in res])
        kept = [t for t, _ in d], res, sum(trend) / len(trend)
        d = [x for x, y in zip(d, res) if abs(y) < lim]
    return kept


def gain(t, y, f):
    c = [math.cos(TAU * f * x) for x in t]
    s = [math.sin(TAU * f * x) for x in t]
    yc, ys = sum(a * b for a, b in zip(y, c)), sum(a * b for a, b in zip(y, s))
    cc, ss, cs = sum(a * a for a in c), sum(a * a for a in s), sum(a * b for a, b in zip(c, s))
    return (yc * yc * ss + ys * ys * cc - 2 * yc * ys * cs) / (cc * ss - cs * cs) / (sum(v * v for v in y) / len(y))


def wave2(t, y, p):
    X = [[1] + [h(TAU * k * x / p) for k in (1, 2) for h in (math.cos, math.sin)] for x in t]
    c = least_squares(X, y)
    m = [sum(a * b for a, b in zip(c[1:], [h(TAU * k * i / 200) for k in (1, 2) for h in (math.cos, math.sin)])) for i in range(200)]
    return math.hypot(c[1], c[2]), max(m) - min(m)


t, y, level = straight(3852.0, 3854.6)
grid = [(gain(t, y, 3 + 0.02 * i), 3 + 0.02 * i) for i in range(1051)]
best = max(grid)
best = max((gain(t, y, best[1] - 0.05 + 0.002 * i), best[1] - 0.05 + 0.002 * i) for i in range(51))
P = 24 / best[1]
check("best period between 1 and 8 h, found blind (h)", P, 2.132, 0.005)
check("fit improvement (chi-squared)", best[0], 202, 5)
check("highest elsewhere, at half the period, as a share of it", max(x for x, f in grid if abs(f - best[1]) > 1.2) / best[0], 0.12, 0.03)
a, full = wave2(t, y, P / 24)
check("half amplitude (% of the light)", 100 * a / level, 10.6, 0.5)
check("from top to bottom, mean of these days (mag)", 2.5 * math.log10((level + full / 2) / (level - full / 2)), 0.25, 0.01)
m = {r["measurement"]: r for r in table("gaia_j0856_superhump_measurements.csv")}
same("quoted period and error (h), swing once grown (mag)", (m["A"]["period_h"], m["A"]["error_h"], m["A"]["range_mag"]), ("2.132", "0.005", "0.26"))
check("the three measurements: largest distance from 2.132 h", max(abs(float(r["period_h"]) - 2.132) for r in m.values()), 0, 0.003)
t, y, level = straight(3850.8, 3851.9)
check("half amplitude before the wave appeared, days 0.6 to 1.7 (%)", 100 * wave2(t, y, P / 24)[0] / level, 2, 1.5)
t, y, level = straight(3852.15, 3853.0)
check("half amplitude on day 2 to 2.8 (%)", 100 * wave2(t, y, P / 24)[0] / level, 10, 3)
t, y, level = straight(3846.8, 3849.7)
check("quiet days before the outburst: fit improvement at the period", gain(t, y, 24 / P), 1, 1.5)
rise = [t for t, f in S93 if 3850.0 < t < 3850.6 and f > 6]
same("the rise falls on", day(3850.23 + 56999.5), "2025-06-23")
check("a quarter of the top is passed (BTJD)", rise[0], 3850.3, 0.15)
check("days from the rise to the last measurement (5 or more)", S93[-1][0] - 3850.23, 5.5, 0.5)
check("orbit expected, 0.9192 x superhump period + 5.39 min (h)", (0.9192 * 2.132 * 60 + 5.39) / 60, 2.05, 0.01)

print("\n4. ZTF20aavtfxl: the superhumps in TESS")
LZ = {}
for r in table("ztf20aavtfxl_tess_light.csv"):
    LZ.setdefault(int(r["sector"]), []).append((float(r["time_btjd"]), {k: float(v) for k, v in r.items() if k not in ("sector", "time_btjd")}))


def light(sector, a, b, col="star"):
    p = [(t, v[col]) for t, v in LZ[sector] if a < t < b]
    return [x[0] for x in p], [x[1] for x in p]


def wave(t, y, freq):
    """Least-squares sine: share of the scatter explained, half swing, phase of the top (turns), error of the half swing."""
    n = len(t)
    c = [math.cos(TAU * freq * a) for a in t]
    s = [math.sin(TAU * freq * a) for a in t]
    dot = lambda u, v: sum(a * b for a, b in zip(u, v))
    k = solve([[n, sum(c), sum(s)], [sum(c), dot(c, c), dot(c, s)], [sum(s), dot(c, s), dot(s, s)]], [sum(y), dot(y, c), dot(y, s)])
    m = sum(y) / n
    tot = sum((v - m) ** 2 for v in y)
    res = sum((v - k[0] - k[1] * a - k[2] * b) ** 2 for v, a, b in zip(y, c, s))
    return 1 - res / tot, math.hypot(k[1], k[2]), math.atan2(k[2], k[1]) / TAU, math.sqrt(res / (n - 3) * 2 / n)


def flatten(t, y, width=0.5):
    """Remove the slow fading (running median over half a day) and outliers beyond 4 sigma."""
    tr = [median(y[bisect_left(t, a - width / 2):bisect_right(t, a + width / 2)]) for a in t]
    r = [a - b for a, b in zip(y, tr)]
    m = median(r)
    lim = 4 * 1.4826 * median([abs(a - m) for a in r])
    k = [i for i in range(len(r)) if abs(r[i]) < lim]
    return [t[i] for i in k], [r[i] for i in k], median([tr[i] for i in k])


def search(t, y, lo, hi, step):
    u = [a - t[0] for a in t]
    return max((wave(u, y, lo + i * step)[0], lo + i * step) for i in range(int(round((hi - lo) / step)) + 1))


power_, period = {}, {}
for yr, s, a, b, top, P0, share, half, err in (("2020", 24, 1963.0, 1968.1, 23.9, 88.89, 22.8, 5.6, 0.08), ("2024", 77, 3421.0, 3423.6, 48.0, 89.46, 5.1, 5.7, 0.26)):
    t, y, level = flatten(*light(s, a, b))
    p, f = search(t, y, 8, top, 0.04)
    p, f = search(t, y, f - 0.1, f + 0.1, 0.004)
    u = [x - t[0] for x in t]
    _, h, ph, e = wave(u, y, f)
    power_[yr], period[yr] = p, 1440 / f
    check(f"{yr}: strongest wave, found blind (min)", 1440 / f, P0, 0.03)
    check(f"{yr}: against the quoted period", 1440 / f, *{"2020": (89.0, 0.2), "2024": (89.5, 0.3)}[yr])
    check(f"{yr}: share of the scatter it explains (%)", 100 * p, share, 0.2)
    check(f"{yr}: half swing (% of the star; quoted as about 6)", 100 * h / level, half, 0.1)
    random.seed(3)                       # error of the period: move the leftover noise along the time axis and search again
    m = sum(y) / len(y)
    mod = [h * math.cos(TAU * (f * x - ph)) for x in u]
    left = [v - m - q for v, q in zip(y, mod)]
    Q = []
    for _ in range(40):
        k = random.randrange(1, len(y))
        Q.append(1440 / search(t, [q + v for q, v in zip(mod, left[k:] + left[:k])], f - 0.45, f + 0.45, 0.03)[1])
    check(f"{yr}: error of the period from shifted noise (min)", math.sqrt(sum((q - mean(Q)) ** 2 for q in Q) / (len(Q) - 1)), err, 0.05)
    worst = 0
    for c in ("place1", "place2", "place3", "place4"):
        t2, y2, _ = flatten(*light(s, a, b, c))
        worst = max(worst, wave([x - t2[0] for x in t2], y2, f)[0])
    check(f"{yr}: four empty places, most explained at this period (%)", 100 * worst, {"2020": 2.7, "2024": 0.5}[yr], 0.1)
t, y, _ = flatten(*light(77, 3421.0, 3423.6))
check("2024: strongest wave between 42 and 48 min, as a share of the signal", search(t, y, 30, 34.3, 0.02)[0] / power_["2024"], 0.1, 0.1)
t, y, _ = flatten(*light(24, 1963.5, 1970.0))
check("2020, stretch to BTJD 1970 (min)", 1440 / search(t, y, 15.5, 17, 0.004)[1], 89.15, 0.03)
for lab, s, a, b, P1, want in (("2020, first day", 24, 1962.8, 1964.0, 88.9, 3.2), ("2020, days 2 to 4", 24, 1964.0, 1966.75, 88.9, 6.5), ("2024, first day", 77, 3421.0, 3422.3, 89.5, 3.1),
                               ("2024, third day", 77, 3422.3, 3423.6, 89.5, 8.5), ("2022, short outburst", 48, 2629.6, 2632.0, 89.1, 3.0)):
    t, y, lev = flatten(*light(s, a, b))
    check(f"half swing {lab} (%)", 100 * wave([x - t[0] for x in t], y, 1440 / P1)[1] / lev, want, 0.1)
for lab, L, yr, n, most in (("30-minute images", 5.1, "2020", 40, 7.3), ("200-second images", 2.6, "2024", 146, 1.7)):
    z = [float(r["power"]) for r in table("ztf20aavtfxl_quiet_stretches.csv") if float(r["length_days"]) == L]
    same(f"quiet stretches with {lab}", len(z), n)
    check("   strongest wave there (%)", 100 * max(z), most, 0.05)
    check("   as a share of the signal", max(z) / power_[yr], 0.33, 0.02)
for yr, want in (("2020", 87.1), ("2024", 87.6)):
    check(f"{yr}: orbit expected (min; quoted as about 87)", 0.9192 * period[yr] + 5.39, want, 0.1)
check("mean density of a star that fills its room on an 87-minute orbit (g/cm3)", 4 * math.pi ** 2 / (6.674e-11 * 5220 ** 2) / 0.462 ** 3 / (4 * math.pi / 3) / 1000, 53, 1)

print("   Its outbursts")
z = sorted((float(r["mjd_utc_mid"]), r) for r in images)
B = 56999.5
same("ZTF images, nights", (len(z), len({int(t) for t, r in z})), (675, 594))
al = [float(r["mag_ab"]) - float(r["alert_mag"]) for t, r in z if r["alert_mag"] and r["mag_ab"]]
same("images that also gave an alert", len(al), 52)
check("   median difference (mag)", median(al), 0.01, 0.01)
start = {}
for first, a, b, nights, brightest in (("2018-11-21", 58436, 58482, 2, "r 17.32"), ("2020-04-22", 58950, 58982, 16, "g 17.31"), ("2021-03-24", 59294, 59300, 1, "g 19.00"), ("2021-04-02", 59303, 59323, 12, "g 17.81"),
                                       ("2022-02-18", 59628, 59639, 2, "g 17.45"), ("2023-03-17", 59996, 60030, 1, "g 18.77"), ("2024-04-19", 60418, 60437, 4, "g 17.42"), ("2025-01-18", 60691, 60707, 1, "g 18.45")):
    d = [(t, r) for t, r in z if a <= t <= b and r["mag_ab"]]
    q = min(d, key=lambda v: float(v[1]["mag_ab"]))[1]
    same(f"{first}: nights in ZTF, brightest", (len({int(t) for t, r in d}), q["band"] + " " + q["mag_ab"]), (nights, brightest))
    start[first] = (d[0][0], d[-1][0], max([t for t, r in z if a <= t < d[0][0]] or [0]), min(t for t, r in z if d[-1][0] < t <= b))


def bright(sector, a, b, level):
    """First and last quarter of a day with more than `level` electrons per second."""
    k = {}
    for t, v in zip(*light(sector, a, b)):
        k.setdefault(math.floor(4 * t), []).append(v)
    k = [i / 4 for i, v in sorted(k.items()) if len(v) > 2 and mean(v) > level]
    return k[0], k[-1] + 0.25


a, b = bright(24, 1961.0, 1981.0, 2)
same("2020 begins in TESS on", day(a + B), "2020-04-22")
check("2020: length (days)", b - a, 16, 1.5)
a, b = bright(48, 2628.5, 2634.0, 0.8)
same("2022 begins in TESS on (late that day; half way up at 3 h on the 19th)", day(a + B), "2022-02-18")
check("2022: length (days)", b - a, 3.5, 0.3)
a, b = bright(77, 3419.0, 3423.6, 1.5)[0], bright(78, 3434.2, 3437.0, 3)[1]
same("2024 begins in TESS on", day(a + B), "2024-04-19")
check("2024: length (days)", b - a, 15, 0.8)
f = start["2018-11-21"]
check("2018: days between the two images (14 or more)", f[1] - f[0], 14, 0.05)
f = start["2021-03-24"]
check("March 2021: days between the images before and after (4 at most)", f[3] - f[2], 4, 0.05)
f = start["2021-04-02"]
check("April 2021: shortest length (days)", f[1] - f[0], 11, 0.05)
check("April 2021: longest length (days)", f[3] - f[2], 13, 0.15)
check("March to April 2021: days between the two outbursts", start["2021-04-02"][0] - start["2021-03-24"][0], 9, 0.2)
f = start["2025-01-18"]
check("January 2025: days between the images before and after (under 4)", f[3] - f[2], 4, 0.05)
s = [58443.12, 1962.51 + B, 59306.48, 3420.62 + B]
for a, b, want in zip(s, s[1:], (520, 345, 1113)):
    check("days between long outbursts", b - a, want, 1.5)
watched = {int(t) for t, r in z if r["mag_ab"] or float(r["limit_3sigma"]) > 19}
sectors = table("ztf20aavtfxl_tess_sectors.csv")
same("TESS sectors, usable", (len(sectors), sum(r["outburst"] != "not usable" for r in sectors)), (42, 40))
for r in sectors:
    if r["outburst"] == "not usable":
        continue
    a, b = float(r["start_btjd"]) + B, float(r["end_btjd"]) + B
    watched |= set(range(int(a), 60407)) | set(range(60417, int(b) + 1)) if r["sector"] == "77" else set(range(int(a), int(b) + 1))
g = sorted(watched | set(range(58443, 58458)))                # the outburst of 2018: bright at both ends
gaps = [b - a - 1 for a, b in zip(g, g[1:]) if b - a - 1 >= 12]
same("stretches of 12 days or more without images: number, shortest, longest, sum, of all days", (len(gaps), min(gaps), max(gaps), sum(gaps), g[-1] - g[0]), (11, 13, 63, 311, 2876))

print("   Size and distance")
quiet, top = float(stars[Z]["quiet_mag"]), min(float(r["mag_ab"]) for t, r in z if r["mag_ab"] and r["band"] == "g")
check("brightest g", top, 17.3, 0.02)
check("times brighter than the quiet star", 10 ** (0.4 * (quiet - top)), 280, 3)
v = lambda g_, r_: g_ - 0.5784 * (g_ - r_) - 0.0038
for lab, V, c, want in (("peak of 2020", v(17.31, 17.75), 0.4, 12000), ("plateau of 2020", v(18.04, 18.14), -0.5, 10000), ("peak of 2018, usual colour", v(17.32 - 0.44, 17.32), 0.4, 10000)):
    d = 10 ** ((V - 3.1 * 0.036 + c) / 5) * 3.2616
    check(f"distance from the {lab} (light-years)", d, want, 300)
    check("   above the disc (light-years; quoted as some 6,000)", d * math.sin(math.radians(32.4)), 6000, 750)

print("\n5. J114358: the superhumps in TESS")
K = 0.0643                                                    # days; the clock against which j114358_hump_times.csv counts
humps, times = table("j114358_tess_humps.csv"), table("j114358_hump_times.csv")


def power(t, y, w, f, harmonics):
    """Share of the variance that a wave of frequency f (with overtones) explains."""
    s = 2 * harmonics + 1
    M, b, yy = [[0.0] * s for _ in range(s)], [0.0] * s, 0.0
    for ti, yi, wi in zip(t, y, w):
        x = [1.0]
        for h in range(1, harmonics + 1):
            a = TAU * f * h * ti
            x += [math.cos(a), math.sin(a)]
        for i in range(s):
            v = wi * x[i]
            b[i] += v * yi
            for j in range(i, s):
                M[i][j] += v * x[j]
        yy += wi * yi * yi
    for i in range(s):
        for j in range(i):
            M[i][j] = M[j][i]
    c = solve(M, b)
    return (sum(u * v for u, v in zip(c, b)) - b[0] ** 2 / M[0][0]) / (yy - b[0] ** 2 / M[0][0])


def outburst(year, low=0.0, high=1e9, start=0.0, step=1):
    t, y, w = [], [], []
    for r in humps:
        a, f, l = (float(r[k]) for k in ("bjd_minus_2457000", "flux_e_per_s", "level_e_per_s"))
        if r["outburst"] == year and low < l < high and a > start:
            t.append(a), y.append(f / l - 1), w.append(l * l)
    s = sum(w)
    return [a - t[0] for a in t][::step], y[::step], [v / s for v in w][::step]


def best_period(year, **k):
    d = outburst(year, **k)
    grid = [15.45 + .004 * i for i in range(51)]
    p = [power(*d, f, 2) for f in grid]
    i = max(range(1, len(grid) - 1), key=lambda j: p[j])
    return 1 / (grid[i] + .004 * .5 * (p[i - 1] - p[i + 1]) / (p[i - 1] - 2 * p[i] + p[i + 1])), p[i]


def drift_period(year, a, b):
    """Period between two times, from how the humps run late (slope of a weighted line)."""
    r = [x for x in times if x["outburst"] == year and a <= float(x["bjd_minus_2457000"]) < b]
    x = [float(v["bjd_minus_2457000"]) - a for v in r]
    y = [float(v["late_by_cycles"]) for v in r]
    w = [1 / (float(v["late_error"]) ** 2 + 1e-4) for v in r]
    s, mx, my = sum(w), sum(i * j for i, j in zip(w, x)) / sum(w), sum(i * j for i, j in zip(w, y)) / sum(w)
    return 1 / (1 / K - sum(k * (i - mx) * (j - my) for i, j, k in zip(x, y, w)) / sum(k * (i - mx) ** 2 for i, k in zip(x, w)))


for year, want in (("2023", 0.06425), ("2026", 0.06431)):
    p, share = best_period(year)
    check(f"{year}: mean period (days; quoted as 0.0643)", p, want, 0.00002)
    check(f"{year}: share of the short-term variation it explains", share, 0.5, 0.1)
check("same stretch of the fade, 2023 (days)", best_period("2023", low=45, high=105, start=3083)[0], 0.06432, 0.00002)
check("same stretch of the fade, 2026 (days)", best_period("2026", low=45, high=105)[0], 0.06428, 0.00002)
check("0.0643 days in minutes", K * 1440, 92.6, 0.05)
for what, year, x, y, want in (
        ("2023, first day", "2023", 3081.6, 3082.9, 0.0648), ("2023, days 2 to 5", "2023", 3083.0, 3086.3, 0.0640), ("2023, days 5 to 9", "2023", 3086.5, 3089.5, 0.0645), ("2023, last four days", "2023", 3090.0, 3094.4, 0.0640),
        ("2026, first three days seen", "2026", 4046, 4048.9, 0.0642), ("2026, next four days", "2026", 4048.9, 4052.6, 0.0645), ("2026, last three days", "2026", 4052.6, 4055.8, 0.0641)):
    check(f"period {what} (days)", drift_period(year, x, y), want, 0.00006)
q = [float(r["period_d"]) * 1440 for r in table("j114358_local_periods.csv")]
check("short windows: shortest period (min)", min(q), 92.1, 0.1)
check("short windows: longest period (min)", max(q), 93.5, 0.1)
h = {y: [(float(r["bjd_minus_2457000"]), 100 * float(r["half_swing"])) for r in times if r["outburst"] == y] for y in ("2023", "2026")}
check("half swing 2023, near the top (%)", mean(v for t, v in h["2023"] if 3082.4 < t < 3083.4), 11, 0.5)
check("half swing 2026, first day seen (%)", mean(v for t, v in h["2026"] if 4046 < t < 4047), 13, 0.5)
check("half swing 2023, a week later (%)", mean(v for t, v in h["2023"] if 3088 < t < 3090.3), 4.6, 0.5)
c = [(r["place"], float(r["half_swing_e_per_s"])) for r in table("j114358_controls.csv")]
check("at the star, the weaker year (electrons per second)", min(v for p, v in c if p == "star"), 4.8, 0.1)
same("empty places", sum(p == "empty" for p, v in c), 32)
check("   the highest, as a share of the star", max(v for p, v in c if p == "empty") / min(v for p, v in c if p == "star"), 0.09, 0.01)
for wrong, s, want in ((432 - 1 / K, 207, 3.7), (432 + 1 / K, 193, 3.5)):       # images every 200 s = 432 per day
    check(f"a true period of {s} s would be damped to (%)", 100 * abs(math.sin(math.pi * wrong / 432) / (math.pi * wrong / 432)), want, 0.1)

print("   Its outbursts")
hours = {s: [(float(r["bjd_minus_2457000"]), float(r["flux_e_per_s"])) for r in table("j114358_tess_hourly.csv") if r["sector"] == s] for s in ("11", "65", "99")}
quiet = median(f for t, f in hours["65"] if 3079.8 < t < 3080.6)
top = median(f for t, f in hours["65"] if 3082.5 < t < 3083.3) - quiet
begin = next(t for t, f in hours["65"] if t > 3080.5 and f - quiet > .1 * top)
end = next(t for t, f in hours["65"] if t > 3094 and f < 5)
same("2023 begins on", day(begin + B), "2023-05-16")
check("2023: length (days)", end - begin, 14.5, 0.3)
mag = lambda f: 20.44 - 2.5 * math.log10(f) - .18             # .18: light outside the narrow source model
check("2023: top (TESS magnitude, uncertain by 0.15)", mag(top), 15.0, 0.1)
same("2026: first image, last bright one", (day(hours["99"][0][0] + B), day([t for t, f in hours["99"] if t < 4060 and f > 10][-1] + B)), ("2026-01-05", "2026-01-15"))
check("2026: first images (TESS magnitude)", mag(median(f for t, f in hours["99"] if t < 4046.4)), 15.3, 0.1)
top = max(f for t, f in hours["11"] if 1614.5 < t < 1616)
k = [t for t, f in hours["11"] if 1614 < t < 1619 and f > .1 * top]
same("2019 begins on", day(k[0] + B), "2019-05-11")
check("2019: top (TESS magnitude)", mag(top), 15.6, 0.1)
check("2019: hours above a tenth of the top (days)", len(k) / 24, 3.3, 0.3)
G = [float(r["G"]) for _, r in ep if r["G"]]
same("Gaia passes", len(ep), 92)
check("Gaia: typical G", median(G), 19.7, 0.05)
check("Gaia: brightest G (27 November 2014)", min(G), 15.12, 0.01)
k = [t for t, r in ep if day(t) == "2014-11-27"]
check("   hours between its two passes", 24 * (k[1] - k[0]), 1.8, 0.05)
r = [r for t, r in ep if day(t) == "2015-08-18"]
same("Gaia on 18 August 2015: passes, G, BP, RP", (len(r), r[0]["G"], round(float(r[0]["BP"]), 2), round(float(r[0]["RP"]), 2)), (1, "", 15.29, 14.95))
same("Gaia: passes brighter than 16", sum(float(r["G"] or r["BP"] or 99) < 16 for _, r in ep), 3)

print("   Distance, brightness, orbit (estimates)")
d = 1000 / (float(stars[J]["parallax_mas"]) + .05)
check("distance (parsecs)", d, 550, 10)
check("distance (light-years)", d * 3.2616, 1800, 40)
top = 15.0 - 5 * math.log10(d / 10)
check("top of 2023, absolute magnitude without dust", top, 6.3, 0.05)
check("   with 0.4 magnitudes of dust", top - 0.4, 5.9, 0.05)
check("orbit from the usual relation (min)", .9192 * K * 1440 + 5.39, 90.5, 0.05)


def precession(q):
    """Speed of the leaning disc at the 3:1 resonance, in units of the orbital speed (Kato and Osaki 2013)."""
    r, n = 3 ** (-2 / 3) * (1 + q) ** (-1 / 3), 2000
    b = 2 / n * sum(math.cos(p) / (1 - 2 * r * math.cos(p) + r * r) ** 1.5 for p in ((i + .5) * math.pi / n for i in range(n)))
    return q / math.sqrt(1 + q) * .25 * math.sqrt(r) * b


for q, want in ((.05, 91.5), (.10, 90.0), (.15, 88.6)):
    check(f"orbit from the first day, companion {q} times the white dwarf (min)", .0648 * 1440 * (1 - precession(q)), want, 0.1)
for left, p in ((47.46, .06425), (47.45, .06431)):
    check("orbit if the leftover signal is hump + twice the orbit (min)", 2880 / (left - 1 / p), 90.3, 0.1)

if "--blind" in sys.argv:
    print("   Blind search, 5 to 60 cycles per day, one wave")
    for year, want in (("2023", 15.56), ("2026", 15.55)):
        d = outburst(year, step=3)
        grid = [5 + .02 * i for i in range(2751)]
        p = [power(*d, f, 1) for f in grid]
        check(f"{year}: strongest (cycles per day)", grid[p.index(max(p))], want, 0.03)

print("\nALL CHECKS PASS" if not bad else f"\n{len(bad)} FAILED: " + "; ".join(bad))
sys.exit(bool(bad))
