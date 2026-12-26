#!/usr/bin/env python3
"""Recomputes the numbers quoted for five eclipsing stars from the tables in this folder and compares them with the text of the entry.
Standard library, about ten seconds.

  python3 findings/code/five-binaries-eclipses-changed-century/verify.py

Depth: how much fainter the star is at the middle of an eclipse than its usual (median) brightness. For four stars the shape of both
eclipses is the one TESS sees today (eclipse_shape.csv); only the depths, the zero level and a small shift of the clock are fitted, for
every span of years anew; on plates the median of up to three neighbour stars on the same plate is subtracted first, and errors come
from redrawing whole eclipses, because plates of one night share their errors. AN Puppis has its own function, an_puppis().
Writes depth_per_era.csv."""
import csv
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
bad = 0


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


def check(what, value, low, high, digits=2):
    global bad
    ok = low <= value <= high
    bad += not ok
    print(f"  {'ok  ' if ok else 'FAIL'} {what}: {value:.{digits}f}")


def median(v):
    v = sorted(v)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def lost(mag):
    return 100 * (1 - 10 ** (-0.4 * mag))


def read(shape, phase):
    """Value of a tabulated eclipse shape (250 steps, 0 = middle of the main eclipse) by linear interpolation."""
    x = (phase + 0.498) * 250
    i = min(max(int(math.floor(x)), 0), 248)
    return shape[i] + (shape[i + 1] - shape[i]) * min(max(x - i, 0), 1)


def solve(m, y):
    """Three equations, three unknowns."""
    m = [r[:] + [b] for r, b in zip(m, y)]
    for i in range(3):
        p = max(range(i, 3), key=lambda k: abs(m[k][i]))
        m[i], m[p] = m[p], m[i]
        if abs(m[i][i]) < 1e-9:
            return None
        for k in range(3):
            if k != i:
                f = m[k][i] / m[i][i]
                m[k] = [a - f * b for a, b in zip(m[k], m[i])]
    return [m[i][3] / m[i][i] for i in range(3)]


def formal(rows, q, zero):
    """Formal error of both depths for the final weights of a fit."""
    s = [0.0] * 6
    for a, b, m, e in rows:
        g = 1 / (1 + ((m - q[0] * a - q[1] * b - zero) / e / 2.5) ** 2) / e ** 2
        s[0] += g * a * a; s[1] += g * a * b; s[2] += g * a; s[3] += g * b * b; s[4] += g * b; s[5] += g
    m = [[s[0], s[1], s[2]], [s[1], s[3], s[4]], [s[2], s[4], s[5]]]
    return [math.sqrt(max(solve(m, [i == 0, i == 1, i == 2])[i], 0)) for i in (0, 1)]


def fit(rows, rounds=6):
    """rows: (main shape, second shape, dimming, error). Returns (misfit, main depth, second depth); outliers weigh less."""
    w = [1.0] * len(rows)
    q = None
    for _ in range(rounds):
        s = [0.0] * 9
        for (a, b, m, e), u in zip(rows, w):
            g = (u / e) ** 2
            s[0] += g * a * a; s[1] += g * a * b; s[2] += g * a; s[3] += g * b * b; s[4] += g * b
            s[5] += g; s[6] += g * a * m; s[7] += g * b * m; s[8] += g * m
        if s[3] < 1e-6:
            s[3] = 1e9
        q = solve([[s[0], s[1], s[2]], [s[1], s[3], s[4]], [s[2], s[4], s[5]]], [s[6], s[7], s[8]])
        if q is None:
            return None
        r = [(m - q[0] * a - q[1] * b - q[2]) / e for a, b, m, e in rows]
        w = [1 / math.sqrt(1 + (z / 2.5) ** 2) for z in r]
    return sum(math.log1p((z / 2.5) ** 2) for z in r), q[0], q[1], q[2]


stars = {r["star"]: r for r in table("stars.csv")}
shapes = {}
for r in table("eclipse_shape.csv"):
    shapes.setdefault(r["star"], ([], []))
    shapes[r["star"]][0].append(float(r["main"]))
    shapes[r["star"]][1].append(float(r["second"]))


def an_puppis():
    """AN Puppis was measured with its own method (README): on plates an eclipse is a smooth dip, depth x (1 - (h/4.8)^2)^2.4, with h
    the hours from its middle, and no neighbour stars are subtracted; ASAS-3 and Gaia use the shape seen by TESS."""
    PERIOD, T0 = 2.668238, 59240.519          # days; middle of a main eclipse in January 2021, BJD_TDB - 2400000.5
    LONG = PERIOD * 24
    found = {}

    def mean(v):
        return sum(v) / len(v)

    def spread(v):
        """Robust standard deviation."""
        m = median(v)
        return 1.48 * median([abs(x - m) for x in v])

    def wrap(h):
        return (h + LONG / 2) % LONG - LONG / 2

    def dip(h, half=4.8, power=2.4):
        return max(1 - (h / half) ** 2, 0) ** power

    print("1a. AN Puppis on photographic plates, main eclipse as a smooth dip")
    plates = table("an_pup_plates.csv")

    def fit(hours, mags, noise, shifts, shape=dip):
        """Depth of the main eclipse for the best shift in time. Outliers weigh less."""
        best = None
        for s in shifts:
            v = [(shape(x), m) for x, m in ((wrap(h - s), m) for h, m in zip(hours, mags)) if abs(x) < 4.8]
            n = sum(a > 0.4 for a, _ in v)
            if n < 2:
                continue
            w = [1.0] * len(v)
            for _ in range(8):
                q = sum(c * a * m for c, (a, m) in zip(w, v)) / sum(c * a * a for c, (a, m) in zip(w, v))
                w = [1 / (1 + ((m - q * a) / (2.5 * noise)) ** 2) for a, m in v]
            gain = sum(math.log1p((m / (2.5 * noise)) ** 2) - math.log1p(((m - q * a) / (2.5 * noise)) ** 2) for a, m in v)
            if best is None or gain > best[0]:
                best = (gain, s, q, n)
        return best

    SHIFTS = [0.1 * k - 3 for k in range(46)]             # hours, -3 to +1.5
    FEW = [0.5 * k - 1 for k in range(5)]
    old = {}

    def era(name, use, shifts=SHIFTS, survey="Harvard plates", keep=True):
        hours = [float(p["hours_from_main_eclipse"]) for p in use]
        raw = [float(p["magnitudes_fainter_than_normal"]) for p in use]
        zero = median(raw)
        mags = [m - zero for m in raw]
        noise = spread(mags)
        _, s, d, n = fit(hours, mags, noise, shifts)
        other = [f[2] for f in (fit([h + 8 + 0.24 * k for h in hours], mags, noise, FEW) for k in range(80)) if f]      # +8 to +27 hours, away from the main eclipse
        other += [f[2] for f in (fit([h - 8 - 0.24 * k for h in hours], mags, noise, FEW) for k in range(80)) if f]
        rng = random.Random(1)
        again = []
        for _ in range(60):
            k = [rng.randrange(len(hours)) for _ in hours]
            f = fit([hours[i] for i in k], [mags[i] for i in k], noise, shifts[::2] if len(shifts) > 20 else shifts)
            if f:
                again.append(f)
        # error: the largest of resampled plates, scatter at other times of the orbit and scatter over the plates near the middle, plus the effect of a wider or narrower dip
        wide = [fit(hours, mags, noise, [s], lambda h, u=u: dip(h, u))[2] for u in (4.3, 5.4)]
        ed = math.hypot(max(spread([f[2] for f in again]), spread(other) if len(other) > 20 else 0, 1.25 * noise / math.sqrt(n)), abs(wide[0] - wide[1]) / 2)
        es = max(spread([f[1] for f in again]), 0.1)
        second = fit([h - LONG / 2 for h in hours], mags, noise, [s])
        near = [m for h, m in zip(hours, mags) if abs(wrap(h - s)) < 1]
        old[name] = (d, ed, s, es, n, second[2] if second else float("nan"), median(near) if near else float("nan"))
        if keep:
            found[survey, name] = (d, ed, old[name][5], n)
        print(f"  {survey} {name}: {len(use)} plates, {n} near mid-eclipse, scatter {noise:.2f}; depth {d:.2f} +- {ed:.2f} mag = {lost(d):.0f} % of the light; "
              f"eclipse {s:+.1f} +- {es:.1f} h against the modern clock; plates within 1 h of the middle: {old[name][6]:.2f} mag; second eclipse {old[name][5]:.2f}")

    H = [p for p in plates if p["collection"] == "Harvard"]
    B = [p for p in plates if p["collection"] == "Bamberg"]
    cut = lambda rows, a, b: [p for p in rows if a <= float(p["year"]) < b]
    for name, a, b in (("1890-1904", 1889, 1905), ("1905-1919", 1905, 1920), ("1920-1931", 1920, 1932), ("1932-1938", 1932, 1939), ("1939-1945", 1939, 1946), ("1946-1954", 1946, 1955)):
        era(name, cut(H, a, b))
    era("1890-1919", cut(H, 1889, 1920), keep=False)
    era("1920-1938", cut(H, 1920, 1939), keep=False)
    era("1939-1954", cut(H, 1939, 1955), keep=False)
    era("1972-1989", cut(H, 1970, 1993))
    near = [p for p in cut(H, 1970, 1993) if abs(wrap(float(p["hours_from_main_eclipse"]) - old["1972-1989"][2])) < 2.5]
    print(f"  1972-1989: plates within 2.5 h of mid-eclipse run from {min(float(p['year']) for p in near):.1f} to {max(float(p['year']) for p in near):.1f}, series {sorted({p['series'] for p in near})}")
    era("1963-1969", cut(B, 1963, 1970), shifts=[0.25 * k - 1 for k in range(9)], survey="Bamberg plates")
    SIX = ("1890-1904", "1905-1919", "1920-1931", "1932-1938", "1939-1945", "1946-1954")
    w = [1 / old[k][1] ** 2 for k in SIX]
    early = sum(a * old[k][0] for a, k in zip(w, SIX)) / sum(w)
    eearly = mean([old[k][1] for k in SIX])          # the spans share the error of the eclipse shape, so it is not divided by their number
    fall = early - old["1972-1989"][0]
    print(f"  1890-1954 on average {early:.3f} +- {eearly:.3f} mag; smallest and largest {min(old[k][0] for k in SIX):.2f}, {max(old[k][0] for k in SIX):.2f}")
    check("Harvard plates alone: fall between 1890-1954 and 1972-1989, in mag", fall, 0.35, 0.60)
    check("  the same in units of its error", fall / math.hypot(eearly, old["1972-1989"][1]), 4, 20, 1)
    x = [1897.4, 1912.5, 1926.0, 1935.5, 1942.5, 1950.0]          # middle of the six spans
    xm = sum(a * c for a, c in zip(w, x)) / sum(w)
    sxx = sum(a * (c - xm) ** 2 for a, c in zip(w, x))
    b = sum(a * (c - xm) * old[k][0] for a, c, k in zip(w, x, SIX)) / sxx
    check("change within 1890-1954, mag in 50 years", 50 * b, -0.25, 0.05)
    print(f"       +- {50 / math.sqrt(sxx):.2f}")
    check("Bamberg plates 1963-1969, depth", old["1963-1969"][0], 0.55, 0.95)

    four = [p for p in cut(B, 1963, 1970) if abs(wrap(float(p["hours_from_main_eclipse"]) + 0.6)) < 2.5]
    zero = median([float(p["magnitudes_fainter_than_normal"]) for p in cut(B, 1963, 1970)])
    print("  Bamberg plates near mid-eclipse (year, hours, mag): " + "; ".join(f"{p['year']}, {float(p['hours_from_main_eclipse']):+.1f}, {float(p['magnitudes_fainter_than_normal']) - zero:.2f}" for p in four))

    print("1b. AN Puppis in TESS")
    folded = table("an_pup_tess_folded.csv")
    SECTORS = ["7", "34", "88", "108", "109", "110", "111"]
    tess = {}
    shape_points = {}

    def mid_and_length(col, sector):
        rows = [(float(r["hours_from_middle_of_main_eclipse"]), float(r[col])) for r in folded if r["sector"] == sector and r[col]]
        d = median([m for h, m in rows if abs(h) < 0.5])
        d2 = median([m for h, m in rows if abs(h) > LONG / 2 - 0.5])
        side = median([m for h, m in rows if 6.5 < abs(h) < 8])
        side2 = median([m for h, m in rows if 6.5 < LONG / 2 - abs(h) < 8])
        # in units of light, against the level just outside the eclipse: hours between the two points at half depth
        f = [(h, 10 ** (-0.4 * (m - side))) for h, m in rows if abs(h) < 7]
        low = 10 ** (-0.4 * (d - side))
        half = (1 + low) / 2
        ends = []
        for sign in (-1, 1):
            v = sorted((abs(h), y) for h, y in f if h * sign > 0 and 1.5 < abs(h) < 4.5)
            n = len(v)
            xm, ym = mean([a for a, _ in v if True]), None
            close = [(a, y) for a, y in v if abs(y - half) < 0.35 * (1 - low)]
            xm, ym = mean([a for a, _ in close]), mean([y for _, y in close])
            slope = sum((a - xm) * (y - ym) for a, y in close) / sum((a - xm) ** 2 for a, y in close)
            ends.append(xm + (half - ym) / slope)
        return d, d2, 100 * (1 - low), 100 * (1 - 10 ** (-0.4 * (d2 - side2))), sum(ends)

    for s in SECTORS:
        year = next(r["year"] for r in folded if r["sector"] == s)
        a = mid_and_length("magnitudes_fainter_than_normal", s)
        c = mid_and_length("same_in_wider_aperture", s)
        tess[s] = a + c + (float(year),)
        found["TESS", f"TESS S{s}"] = (a[0], 0.003, a[1], "")
        print(f"  sector {s} ({year}): main eclipse {a[0]:.3f} mag = {lost(a[0]):.1f} % below normal (wider aperture {c[0]:.3f}); second {a[1]:.3f} mag; "
              f"against the level just outside: {a[2]:.1f} % and {a[3]:.1f} %; length at half depth {a[4]:.2f} h (wider aperture {c[4]:.2f})")
    late = ["108", "109", "110", "111"]
    end = mean([tess[s][0] for s in late])
    check("TESS main eclipse 2019, mag", tess["7"][0], 0.31, 0.33, 3)
    check("TESS main eclipse late 2026, mean of four sectors, mag", end, 0.255, 0.272, 3)
    check("light lost in 2019, percent of the red light (quoted 26)", lost(tess["7"][0]), 25.5, 26.5, 1)
    check("light lost in late 2026 (quoted 22)", lost(end), 21.5, 22.5, 1)
    check("  scatter of the four sectors", spread([tess[s][0] for s in late]), 0, 0.005, 4)
    check("loss of depth 2019 to 2026, percent of the depth", 100 * (1 - end / tess["7"][0]), 14, 22, 1)
    check("second eclipse 2019 and late 2026, mag", tess["7"][1], 0.07, 0.09, 3)
    check("  ", mean([tess[s][1] for s in late]), 0.055, 0.067, 3)
    check("length at half depth 2019, hours", tess["7"][4], 5.8, 6.2)
    check("length at half depth late 2026", mean([tess[s][4] for s in late]), 5.8, 6.2)
    check("  change, percent (no clear change)", 100 * (mean([tess[s][4] for s in late]) / tess["7"][4] - 1), -3, 3, 1)
    bright = {r["sector"]: float(r["electrons_per_second"]) for r in table("an_pup_tess_brightness.csv")}
    check("brightness of the star in the widest aperture, late 2026 over 2019", mean([bright[s] for s in late]) / bright["7"], 0.95, 1.05, 3)
    check("  largest over smallest of all sectors", max(bright.values()) / min(bright.values()), 1.0, 1.08, 3)
    for k, which in ((2, "main"), (3, "second")):
        check(f"light that would have to be added since 2019 to make the {which} eclipse look this shallow, percent", 100 * (tess["7"][k] / mean([tess[s][k] for s in late]) - 1), 15, 35, 0)

    print("1c. AN Puppis, eclipse times in TESS (minutes later than the clock)")
    times = table("an_pup_tess_eclipses.csv")
    for which in ("main", "second"):
        row = []
        for s in SECTORS:
            v = [(float(r["minutes_late"]), float(r["error"])) for r in times if r["sector"] == s and r["eclipse"] == which]
            w = [1 / (q * q + 0.7 ** 2) for _, q in v]
            row.append((s, sum(a * m for a, (m, _) in zip(w, v)) / sum(w), 1 / math.sqrt(sum(w))))
        print(f"  {which}: " + "; ".join(f"S{s} {m:+.1f} +- {q:.1f}" for s, m, q in row))
        check(f"{which} eclipse, 2019 to September 2026, minutes later", row[3][1] - row[0][1], 9, 18, 1)
        check(f"{which} eclipse, September to December 2026, minutes earlier", row[3][1] - row[6][1], 0.5, 4.5, 1)
    pts = [(float(r["eclipse_number"]) + (0.5 if r["eclipse"] == "second" else 0), float(r["minutes_late"]), math.hypot(float(r["error"]), 0.7), r["eclipse"], r["sector"]) for r in times]

    def solve(A, y):
        n = len(y)
        M = [row[:] + [v] for row, v in zip(A, y)]
        for i in range(n):
            p = max(range(i, n), key=lambda k: abs(M[k][i]))
            M[i], M[p] = M[p], M[i]
            for k in range(n):
                if k != i:
                    f = M[k][i] / M[i][i]
                    M[k] = [a - f * c for a, c in zip(M[k], M[i])]
        return [M[i][n] / M[i][i] for i in range(n)]

    def chi(columns):
        X = [[f(p) / p[2] for f in columns] for p in pts]
        y = [p[1] / p[2] for p in pts]
        A = [[sum(r[i] * r[j] for r in X) for j in range(len(columns))] for i in range(len(columns))]
        q = solve(A, [sum(r[i] * v for r, v in zip(X, y)) for i in range(len(columns))])
        return sum((v - sum(a * c for a, c in zip(r, q))) ** 2 for r, v in zip(X, y))

    one, sec, num = (lambda p: 1.0), (lambda p: float(p[3] == "second")), (lambda p: p[0] / 100)
    steady = chi([one, sec, num])
    free = chi([sec] + [(lambda p, s=s: float(p[4] == s)) for s in SECTORS])
    print(f"  {len(pts)} eclipses: steady clock with a free period chi-square {steady:.0f}; own shift for every sector {free:.0f}")
    check("steady clock, chi-square", steady, 300, 480, 0)
    print("  AN Pup and the nearby binary V610 Pup, measured alike: minutes against the best steady clock, sector by sector")
    clock = table("an_pup_tess_clock_check.csv")
    for star, low, high in (("AN Pup", 2, 4), ("V610 Pup", 0, 0.8)):
        worst = 0
        for which in ("main", "second"):
            rows = [(float(r["mjd_middle_of_sector"]), float(r["minutes_late"]), 1 / (float(r["error"]) ** 2 + 0.3 ** 2)) for r in clock if r["star"] == star and r["eclipse"] == which]
            total = sum(q for _, _, q in rows)
            tm, mm = sum(t * q for t, _, q in rows) / total, sum(m * q for _, m, q in rows) / total
            slope = sum(q * (t - tm) * (m - mm) for t, m, q in rows) / sum(q * (t - tm) ** 2 for t, _, q in rows)
            left = [m - mm - slope * (t - tm) for t, m, _ in rows]
            worst = max(worst, max(abs(x) for x in left))
            print(f"  {star}, {which}: " + ", ".join(f"{x:+.1f}" for x in left))
        check(f"{star}, largest distance from a steady clock, minutes", worst, low, high, 1)

    print("1d. AN Puppis in ASAS-3 and Gaia, with the shape seen by TESS")
    prof = {}
    for r in folded:
        if r["sector"] in ("7", "34"):
            prof.setdefault(r["hours_from_middle_of_main_eclipse"], []).append(float(r["magnitudes_fainter_than_normal"]))
    xs = sorted((float(k), mean(v)) for k, v in prof.items())
    top = median([m for h, m in xs if abs(h) < 0.5])

    def shape(h):
        """TESS brightness curve of 2019 and 2021, 1 at mid-eclipse, 0 at the median."""
        i = min(max(int((h - xs[0][0]) / 0.25), 0), len(xs) - 2)
        while i < len(xs) - 2 and xs[i + 1][0] < h:
            i += 1
        while i > 0 and xs[i][0] > h:
            i -= 1
        (a, u), (c, v) = xs[i], xs[i + 1]
        return (u + (v - u) * min(max((h - a) / (c - a), 0), 1)) / top

    def whole(rows, shifts):
        best = None
        for s in shifts:
            v = [(shape(wrap(float(r["hours_from_main_eclipse"]) - s)), float(r["magnitudes_fainter_than_normal"])) for r in rows]
            noise = 0.02
            w = [1.0] * len(v)
            for _ in range(12):
                a11, a12, a22 = sum(c * a * a for c, (a, _) in zip(w, v)), sum(c * a for c, (a, _) in zip(w, v)), sum(w)
                b1, b2 = sum(c * a * m for c, (a, m) in zip(w, v)), sum(c * m for c, (_, m) in zip(w, v))
                q = (b1 * a22 - b2 * a12) / (a11 * a22 - a12 ** 2)
                z = (b2 - q * a12) / a22
                r_ = [m - q * a - z for a, m in v]
                noise = max(spread(r_), 0.005)
                w = [1 / (1 + (x / (2.5 * noise)) ** 2) for x in r_]
            cost = sum(math.log1p((x / 0.06) ** 2) for x in r_)
            if best is None or cost < best[0]:
                best = (cost, s, q, noise * math.sqrt(a22 / (a11 * a22 - a12 ** 2)), sum(a > 0.5 for a, _ in v), noise)
        return best

    light = table("an_pup_visible_light.csv")
    fine = [0.05 * k - 0.6 for k in range(25)]
    seen = {}
    for name, survey, band, a, b in (("2000-2003", "ASAS-3", "V", 2000, 2003.5), ("2003-2006", "ASAS-3", "V", 2003.5, 2006.5), ("2006-2009", "ASAS-3", "V", 2006.5, 2011),
                                     ("2000-2009", "ASAS-3", "V", 2000, 2011), ("2014-2017 G", "Gaia", "G", 2014, 2018), ("2014-2017 BP", "Gaia", "BP", 2014, 2018), ("2014-2017 RP", "Gaia", "RP", 2014, 2018)):
        use = [r for r in light if r["survey"] == survey and r["band"] == band and a <= float(r["year"]) < b]
        _, s, d, q, n, noise = whole(use, fine)
        q = max(q, 0.01)
        seen[name] = (d, q)
        if name not in ("2000-2009",):
            found[survey, name] = (d, q, float("nan"), n)
        print(f"  {survey} {name}: {len(use)} points, {n} in the deeper half; depth {d:.3f} +- {q:.3f} mag = {lost(d):.0f} %; shift {s:+.2f} h; scatter {noise:.3f}")
    check("ASAS-3 alone, 2000-2003 minus 2006-2009, in units of its error", (seen["2000-2003"][0] - seen["2006-2009"][0]) / math.hypot(seen["2000-2003"][1], seen["2006-2009"][1]), 0, 4, 1)
    g = {r["band"]: float(r["magnitudes_fainter_than_normal"]) for r in light if r["survey"] == "Gaia" and abs(float(r["hours_from_main_eclipse"])) < 1}
    print(f"  Gaia, one moment near mid-eclipse in January 2016: G {g['G']:.3f}, BP {g['BP']:.3f}, RP {g['RP']:.3f}")
    check("BP minus RP depth at that moment, mag", g["BP"] - g["RP"], -0.03, 0.05, 3)

    print("1e. 96 other binaries measured like AN Puppis")
    stars = table("an_pup_comparison_stars.csv")
    ratio = {r["star"]: float(r["depth_mag_1970_1992"]) / float(r["depth_mag_1885_1954"]) for r in stars}
    rest = sorted(v for k, v in ratio.items() if k != "AN Pup")
    print(f"  {len(rest)} other binaries on Harvard plates: depth after 1970 over depth before 1955, median {median(rest):.2f}, central two thirds {rest[int(.16 * len(rest))]:.2f} to {rest[int(.84 * len(rest))]:.2f}, "
          f"lowest {rest[0]:.2f}; AN Pup {ratio['AN Pup']:.2f}")
    check("other binaries with a ratio as low as AN Pup", sum(v <= ratio["AN Pup"] for v in rest), 0, 0, 0)
    check("median ratio of the others", median(rest), 0.95, 1.05)
    kept = {r["star"]: max(float(r["gaia_dr4_brightness_range_mag"]), float(r["gaia_dr4_main_eclipse_mag"] or 0)) / float(r["depth_mag_1885_1954"]) for r in stars}
    now = [v for k, v in kept.items() if k != "AN Pup"]
    check("Gaia DR4 over plates before 1955: lowest of the 96 others", min(now), 0.69, 0.75)
    check("  median of the others", median(now), 1.0, 1.2)
    check("  AN Pup", kept["AN Pup"], 0.28, 0.35)
    for r in stars:
        if r["depth_mag_tess"]:
            print(f"  {r['star']}: TESS {float(r['depth_mag_tess']):.2f} mag, plates before 1955 {float(r['depth_mag_1885_1954']):.2f}; ratio {float(r['depth_mag_tess']) / float(r['depth_mag_1885_1954']):.2f}"
                  + (f"; share of the light in the centre {r['share_of_light_in_centre']}" if r["share_of_light_in_centre"] else ""))
    clean = [float(r["depth_mag_tess"]) / float(r["depth_mag_1885_1954"]) for r in stars if r["depth_mag_tess"] and r["share_of_light_in_centre"] and float(r["share_of_light_in_centre"]) >= 0.6]
    check("uncrowded ones, TESS over old plates: lowest", min(clean), 0.85, 1.0)
    check("  highest", max(clean), 1.0, 1.15)
    return found


def shifts(width, step=0.005):
    n = int(round(width / step))
    return [k * step for k in range(-n, n + 1)]


def dips(times, star, clock, shift):
    p = float(stars[star]["period_d"])
    out = []
    for t in times:
        x = (t - clock) / p - shift
        n = math.floor(x + 0.5)
        out.append((n, read(shapes[star][0], x - n), read(shapes[star][1], x - n)))
    return out


eras = {}
out = []
FIRST = "AN Pup"
found = an_puppis()
spans = {"1890-1904": (1889, 1905), "1905-1919": (1905, 1920), "1920-1931": (1920, 1932), "1932-1938": (1932, 1939), "1939-1945": (1939, 1946), "1946-1954": (1946, 1955), "1972-1989": (1970, 1993)}
for name, (lo, hi) in spans.items():
    d, e, second, n = found["Harvard plates", name]
    eras[FIRST, lo] = (d, e, second, float("nan"), hi)
    out.append((FIRST, "Harvard plates (blue)", lo, hi, f"{d:.3f}", f"{e:.3f}", f"{second:.3f}", "", "", "", n))
print("1f. AN Puppis: the values in other_surveys.csv are the ones found here")
names = {"Bamberg plates": ["1963-1969"], "ASAS-3": ["2000-2003", "2003-2006", "2006-2009"]}
for r in table("other_surveys.csv"):
    if r["star"] == FIRST:
        k = ("TESS", r["source"]) if r["source"].startswith("TESS") else (r["source"], names[r["source"]].pop(0))
        check(f"  {r['source']} {r['year']}, table minus fit", float(r["main"]) - found[k][0], -0.0006, 0.0006, 4)
        check("    its error", float(r["main_err"]) - found[k][1], -0.0006, 0.0006, 4)
        if r["second"]:
            check("    second eclipse", float(r["second"]) - found[k][2], -0.0006, 0.0006, 4)

print("1. The other four on Harvard plates, one fit for every span of years (main / second eclipse, magnitudes)")
rng = random.Random(3)
plates = {}
for r in table("plates.csv"):
    plates.setdefault(r["star"], []).append((float(r["year"]), float(r["mjd"]), float(r["dimming"]) - float(r["neighbours"]), float(r["error"])))
for s, info in stars.items():
    if s == FIRST:
        continue
    clock = float(info["clock_plates_mjd"])
    for span in info["plate_spans"].split():
        lo, hi = map(int, span.split("-"))
        e = [p for p in plates[s] if lo <= p[0] < hi]
        zero = median([p[2] for p in e])
        times = [p[1] for p in e]
        best = None
        for z in shifts(float(info["clock_shift_allowed"])):
            d = dips(times, s, clock, z)
            if sum(a for _, a, _ in d) < 0.7:
                continue
            f = fit([(a, b, p[2] - zero, p[3]) for (_, a, b), p in zip(d, e)])
            if f and (best is None or f[0] < best[0]):
                best = (*f, z, d)
        _, main, second, level, z, d = best
        floor = formal([(a, b, p[2] - zero, p[3]) for (_, a, b), p in zip(d, e)], (main, second), level)
        groups = {}
        for (n, a, b), p in zip(d, e):
            groups.setdefault(n, []).append((a, b, p[2] - zero, p[3]))
        keys = list(groups)
        tries = []
        for _ in range(300):
            f = fit([x for k in rng.choices(keys, k=len(keys)) for x in groups[k]], 4)
            if f:
                tries.append(f[1:3])
        err = []
        for j in (0, 1):
            v = sorted(t[j] for t in tries)
            err.append(max((v[int(0.84 * len(v))] - v[int(0.16 * len(v))]) / 2, floor[j]))
        n_main = len({n for n, a, _ in d if a > 0.5})
        n_second = len({n for n, _, b in d if b > 0.5})
        eras[s, lo] = (main, err[0], second, err[1], hi)
        out.append((s, "Harvard plates (blue)", lo, hi, f"{main:.3f}", f"{err[0]:.3f}", f"{second:.3f}", f"{err[1]:.3f}", n_main, n_second, ""))
        print(f"  {s:20s} {lo}-{hi}  {main:5.2f} +- {err[0]:.2f}  / {second:5.2f} +- {err[1]:.2f}   {n_main} and {n_second} eclipses seen, clock {z:+.3f}")


def mean(star, lo, hi, second=False):
    """Weighted mean of the spans between two years; the error grows if they disagree. The spans of AN Puppis share the error of the
    assumed eclipse shape, so there the mean error of the spans is kept."""
    v = [(e[2], e[3]) if second else (e[0], e[1]) for (s, a), e in eras.items() if s == star and a >= lo and e[4] <= hi]
    w = [1 / e ** 2 for _, e in v]
    m = sum(x * g for (x, _), g in zip(v, w)) / sum(w)
    if star == FIRST:
        return m, sum(e for _, e in v) / len(v)
    chi = sum(((x - m) / e) ** 2 for x, e in v) / max(len(v) - 1, 1)
    return m, math.sqrt(max(chi, 1) / sum(w))


print("   only sharp plates, which separate stars 44 arcseconds apart, all years before 1955 together")
sharp = {}
for r in table("plates.csv"):
    if r["plates"] == "sharp" and float(r["year"]) < 1955:
        sharp.setdefault(r["star"], []).append((float(r["mjd"]), float(r["dimming"]), float(r["error"])))
for s, low, high in (("ASAS J065416-0751.8", 0.12, 0.28),):
    e = sharp[s]
    zero = median([p[1] for p in e])
    best = None
    for z in shifts(float(stars[s]["clock_shift_allowed"])):
        f = fit([(a, b, p[1] - zero, p[2]) for (_, a, b), p in zip(dips([p[0] for p in e], s, float(stars[s]["clock_plates_mjd"]), z), e)])
        if f and (best is None or f[0] < best[0]):
            best = f
    check(f"  {s}, main eclipse on {len(e)} sharp plates", best[1], low, high)


print("2. Gaia, 2014 to 2017 (DR3 visits), the same shape in three colours")
gaia = {}
visits = table("gaia_visits.csv")
for band in ("BP", "G", "RP"):
    d, e, _, n = found["Gaia", f"2014-2017 {band}"]
    gaia[FIRST, band] = (d, float("nan"))
    out.append((FIRST, f"Gaia {band}", 2014, 2017, f"{d:.3f}", f"{e:.3f}", "", "", "", "", n))
for s, info in stars.items():
    if s == FIRST:
        continue
    for band in ("BP", "G", "RP"):
        v = [(float(r["mjd"]), float(r[band])) for r in visits if r["star"] == s and r[band]]
        zero = median([m for _, m in v])
        best = None
        for z in shifts(0.02, 0.0025):
            d = dips([t for t, _ in v], s, float(info["clock_today_mjd"]), z)
            f = fit([(a, b, m - zero, 0.012) for (_, a, b), (_, m) in zip(d, v)])
            if f and (best is None or f[0] < best[0]):
                best = f
        gaia[s, band] = best[1:3]
        out.append((s, f"Gaia {band}", 2014, 2017, f"{best[1]:.3f}", "", f"{best[2]:.3f}", "", "", "", ""))
    print(f"  {s:20s} main: blue {gaia[s, 'BP'][0]:.2f}, G {gaia[s, 'G'][0]:.2f}, red {gaia[s, 'RP'][0]:.2f}   second: blue {gaia[s, 'BP'][1]:.2f}")
with open(HERE / "depth_per_era.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows([("star", "source", "from", "to", "main", "main_error", "second", "second_error", "main_eclipses", "second_eclipses", "main_plates"), *out])

print("3. The table of the entry: plates before 1940, plates 1965-1993, Gaia in blue light")
TABLE = {"AN Pup": (1.13, 0.08, 0.64, 0.05, 0.36), "DN Cep": (0.97, 0.10, 0.45, 0.05, 0.34), "CW Vel": (1.05, 0.09, 1.39, 0.07, 2.04),
         "V1216 Sco": (0.21, 0.02, 0.34, 0.04, 0.44), "ASAS J065416-0751.8": (0.23, 0.04, 0.31, 0.08, 0.72)}
SHARE = {"AN Pup": ((65, 3), (44, 2), 28), "DN Cep": ((59, 4), (34, 3), 27), "CW Vel": ((62, 3), (72, 2), 85),
         "V1216 Sco": ((17, 1), (27, 3), 33), "ASAS J065416-0751.8": ((19, 3), (25, 6), 49)}
for s, (a, ea, b, eb, g) in TABLE.items():
    x, y, z = mean(s, 1885, 1940), mean(s, 1965, 1993), gaia[s, "BP"][0]
    print(f"  {s}: {x[0]:.2f} +- {x[1]:.2f}, {y[0]:.2f} +- {y[1]:.2f}, {z:.2f};  light lost {lost(x[0]):.0f}%, {lost(y[0]):.0f}%, {lost(z):.0f}%, ratio {lost(z) / lost(x[0]):.2f}")
    for what, (d, e), (p, q) in (("before 1940", x, SHARE[s][0]), ("1965-1993", y, SHARE[s][1])):
        check(f"  light lost {what}, percent (quoted {p} +- {q})", lost(d), p - 0.7, p + 0.7, 1)
        check("    its error", 92.1 * 10 ** (-0.4 * d) * e, q - 0.8, q + 0.8, 1)
    check(f"  light lost in Gaia, percent (quoted {SHARE[s][2]})", lost(z), SHARE[s][2] - 0.6, SHARE[s][2] + 0.6, 1)
    check("  before 1940, magnitudes", x[0], a - 0.03, a + 0.03)
    check("  its error", x[1], ea - 0.035, ea + 0.035)
    check("  1965-1993", y[0], b - 0.04, b + 0.04)
    check("  Gaia, blue", z, g - 0.01, g + 0.01)
    extra = lost(max(x[0], z)) / lost(min(x[0], z)) - 1
    check("  extra light needed instead of a real change (mag)", 2.5 * math.log10(1 + extra), 0.3, 1.1)
print("   second eclipse, before 1940 on plates and in Gaia (blue)")
for s in ("V1216 Sco", "ASAS J065416-0751.8"):
    x = mean(s, 1885, 1940, True)
    print(f"  {s}: {x[0]:.2f} +- {x[1]:.2f}, today {gaia[s, 'BP'][1]:.2f}")
    check("  growth of the second eclipse in errors", (gaia[s, "BP"][1] - x[0]) / x[1], 3, 20, 1)
check("largest difference between blue and red depth, without CW Vel", max(abs(gaia[s, "BP"][0] - gaia[s, "RP"][0]) for s in stars if s != "CW Vel"), 0.025, 0.035, 3)
change = [abs(mean(s, 1885, 1940)[0] - gaia[s, "BP"][0]) for s in stars]
check("smallest change of a main eclipse, mag", min(change), 0.15, 0.25)
check("largest", max(change), 0.95, 1.05)
check("the same for CW Vel", gaia["CW Vel", "BP"][0] - gaia["CW Vel", "RP"][0], 0.25, 0.37)

print("4. Comparison stars: other known binaries, plates before 1955 against Gaia")
comp = table("comparison_stars.csv")
val = {r["name"]: r for r in comp}
odd, worst = set(), 0
for s, far_out, among in (("AN Pup", 0, 344), ("DN Cep", 1, 1012), ("CW Vel", 0, 19), ("V1216 Sco", 2, 276), ("ASAS J065416-0751.8", 3, 1147), ("V2806 Ori", 27, 1248)):      # V2806 Ori: left out for this reason
    me = val[s]
    g, m, p, n = (float(me[k]) for k in ("gaia_depth", "G", "period_d", "n_plates"))
    k = [(float(r["plate_depth"]) / float(r["gaia_depth"]), r["name"]) for r in comp if r["name"] != s and g / 1.5 <= float(r["gaia_depth"]) <= g * 1.5
         and abs(float(r["G"]) - m) < 1.2 and p / 2.5 <= float(r["period_d"]) <= p * 2.5 and float(r["n_plates"]) >= 0.4 * n]
    mine = float(me["plate_depth"]) / g
    names = [n for x, n in k if (x > mine if mine > 1 else x < mine)]
    print(f"  {s}: ratio {mine:.2f}; {len(names)} of {len(k)} comparison stars are further out ({100 * len(names) / len(k):.1f}%), their median {median([x for x, _ in k]):.2f}")
    check("  number further out", len(names), far_out, far_out, 0)
    check("  comparison stars", len(k), among, among, 0)
    if s in stars:
        check("  their share in percent (quoted: at most 0.7)", 100 * len(names) / len(k), 0, 0.749, 2)
        odd |= set(names)
        worst = max(worst, 100 * len(names) / len(k))
print("  further out than one of the five:", ", ".join(sorted(odd)))
check("their number", len(odd), 6, 6, 0)
deep = sorted((float(r["plate_depth"]) / float(r["gaia_depth"]), r["name"]) for r in comp if r["name"] != "CW Vel" and float(r["gaia_depth"]) >= 1.3
              and abs(float(r["G"]) - 9.3) < 2 and float(r["period_d"]) > 0.9 and float(r["n_plates"]) >= 0.3 * 1769)
print(f"  CW Vel, wider: {len(deep)} binaries with eclipses of 1.3 mag or more, within 2 mag of its brightness; lowest: {deep[0][1]} {deep[0][0]:.2f}, {deep[1][1]} {deep[1][0]:.2f}")
check("  lower than CW Vel (V0654 Cas, which changed itself)", sum(x < 1.01 / 1.94 for x, _ in deep), 1, 1, 0)

print("4a. What these shares mean for all 3,505 stars, and the growth after allowing for the usual ratio of plates to Gaia")
ratio = median([float(r["plate_depth"]) / float(r["gaia_depth"]) for r in comp])
check("usual ratio", ratio, 0.85, 0.865)
for s, share, low, high in (("V1216 Sco", 2 / 276, 23, 27), ("ASAS J065416-0751.8", 3 / 1147, 8, 11)):
    check(f"  stars like {s} expected by that share", share * len(comp), low, high, 0)
grown = [lost(gaia[s, "BP"][0]) / lost(mean(s, 1885, 1940)[0] / ratio) for s in stars if s not in (FIRST, "DN Cep")]
plain = [SHARE[s][2] / SHARE[s][0][0] for s in stars if s not in (FIRST, "DN Cep")]
check("smallest growth from the rounded percentages of the table", min(plain), 1.35, 1.449)
check("largest", max(plain), 2.55, 2.649)
check("smallest growth of a main eclipse, corrected", min(grown), 1.2, 1.3)
check("largest growth", max(grown), 2.1, 2.3)
late = mean("CW Vel", 1965, 1993)[0] / gaia["CW Vel", "BP"][0]
once = lost(gaia["CW Vel", "BP"][0]) / lost(mean("CW Vel", 1885, 1940)[0] / late)
check("growth of CW Vel if Harvard plates underrate it at all times as they do in 1965-1993", once, 1.05, 1.149)
for s in (FIRST, "DN Cep"):
    check(f"light lost by {s} today, as a share of the old value (quoted: less than half)", lost(gaia[s, "BP"][0]) / lost(mean(s, 1885, 1940)[0]), 0.3, 0.49)

print("4b. Other binaries on the very same plates, depth to 1940 over Gaia depth (simple fit; not done for AN Puppis)")
same = {}
for r in table("same_plate_neighbours.csv"):
    same.setdefault(r["plates_of"], {})[r["star"]] = float(r["plate_depth_to_1940"]) / float(r["gaia_depth"])
for s, v in same.items():
    rest = [x for k, x in v.items() if k != s]
    print(f"  {s}: {v[s]:.2f}, {len(rest)} others {min(rest):.2f} to {max(rest):.2f}")
    check("  others as far off in the same direction", sum(x >= v[s] if v[s] > 1 else x <= v[s] for x in rest), 0, 0, 0)
check("other binaries", sum(len(v) - 1 for v in same.values()), 72, 72, 0)

print("4c. Second reduction of the plates against the table of the entry, percent of light lost (AN Puppis: README)")
far = 0
for r in table("second_fit.csv"):
    if r["first_year"] != "1940":
        a, b = lost(float(r["main"])), lost(mean(r["star"], int(r["first_year"]), int(r["last_year"]))[0])
        far = max(far, abs(a - b))
        print(f"  {r['star']} {r['first_year']}-{r['last_year']}: {a:.0f} and {b:.0f}")
check("largest difference in percentage points (quoted 9)", far, 8.5, 9.5, 1)

print("5. Brightness between eclipses, blue light, against neighbours on the same plates")
nb = table("normal_brightness.csv")
for s in stars:
    if s == FIRST:
        continue          # its plates were not compared with neighbours; see its brightness in TESS above
    v = [float(r["blue_mag"]) for r in nb if r["star"] == s]
    check(f"  {s}, largest difference between spans (mag)", max(v) - min(v), 0, 0.18)

print("6. Outer orbits in Gaia DR4 and shares")
orbits = {r["name"]: r for r in table("outer_orbits.csv")}
check("searched stars with an outer orbit from positions, of 5,352 with a Gaia DR4 number", len(orbits), 416, 416, 0)
check("their share in percent", 100 * len(orbits) / 5352, 7.7, 7.9, 1)
have = [s for s in stars if s in orbits]
print("  among the five:", ", ".join(f"{s} {float(orbits[s]['period']):.0f} d" for s in have))
check("number among the five", len(have), 4, 4, 0)
check("chance of four or more out of five at that share, in percent", 100 * sum(math.comb(5, k) * 0.0777 ** k * 0.9223 ** (5 - k) for k in (4, 5)), 0, 0.025, 3)
check("changed by about 0.3 mag or more, per 1,000 of 5,405", 1000 * 8 / 5405, 1.45, 1.55, 2)
check("its counting error", 1000 * math.sqrt(8) / 5405, 0.45, 0.55, 2)
check("Kepler: 43 of 2,878, per 1,000", 1000 * 43 / 2878, 14.8, 15.1, 1)
check("OGLE, Large Magellanic Cloud: 13 + 38 of 26,121, per 1,000", 1000 * 51 / 26121, 1.9, 2.0, 2)
check("OGLE, Small Magellanic Cloud: 21 of 6,138, per 1,000", 1000 * 21 / 6138, 3.4, 3.5, 2)
print("7. The text of the entry must hold exactly these numbers")
entry = HERE.parents[1] / f"{HERE.name}.md"
if entry.exists():
    text = entry.read_text(encoding="utf-8")

    def says(part, times=1):
        global bad
        ok = text.count(part) == times
        bad += not ok
        print(f"  {'ok  ' if ok else 'FAIL'} {part}")

    long = {"AN Pup": "AN Puppis"}
    for s, info in stars.items():
        (a, ea), (b, eb), g = SHARE[s]
        orbit = f"{float(orbits[s]['period']):,.0f}" if s in orbits else "none"
        says(f"| {long.get(s, s)} ({float(info['period_d']):.3f}) | {a} ± {ea}% | {b} ± {eb}%{' (12 plates)' if s == FIRST else ''} | {g}% | {orbit} |")
        says(f'value: "{a} ± {ea}% {"of the light " if s == FIRST else ""}before 1940, {g}% today"')
    a, d = SHARE["AN Pup"], SHARE["DN Cep"]
    says(f"AN Puppis lost {a[0][0]}% of its blue light before 1940, {a[2]}% today, DN Cep {d[0][0]}% and {d[2]}%;")
    for verb in ("lose", "take"):
        says(f"now {verb} {min(plain):.1f} to {max(plain):.1f} times as much")
    tess = {r["source"]: float(r["main"]) for r in table("other_surveys.csv") if r["star"] == FIRST and r["source"].startswith("TESS")}
    end = sum(tess[f"TESS S{k}"] for k in (108, 109, 110, 111)) / 4
    says(f"{lost(tess['TESS S7']):.0f}% of the red light lost in 2019, {lost(end):.0f}% in late 2026")
    says(f"{lost(tess['TESS S7']):.0f}% of the red light in 2019, {lost(end):.0f}% in late 2026")
    alike = {r["star"]: max(float(r["gaia_dr4_brightness_range_mag"]), float(r["gaia_dr4_main_eclipse_mag"] or 0)) / float(r["depth_mag_1885_1954"]) for r in table("an_pup_comparison_stars.csv")}
    mine = alike.pop(FIRST)
    says(f"AN Puppis kept {100 * mine:.0f}% of its old depth in magnitudes, the {len(alike)} similar binaries at least {100 * min(alike.values()):.0f}%")
    says(f"differs by up to {far:.0f} percentage points, and none of {sum(len(v) - 1 for v in same.values())} binaries on the same plates")
    two = max(abs(gaia[s, "BP"][0] - gaia[s, "RP"][0]) for s in stars if s != "CW Vel")
    says(f"differ by at most {two:.2f} mag (CW Vel: {gaia['CW Vel', 'BP'][0] - gaia['CW Vel', 'RP'][0]:.2f}, deeper in blue); the changes are {min(change):.1f} to {max(change):.1f} mag")
    says(f"but only for {100 * len(orbits) / 5352:.0f}% of all stars searched")
    says(f"make eclipses {100 * (1 - ratio):.0f}% shallower than Gaia does; allowing for this, the deepening ones grew {min(grown):.1f}- to {max(grown):.1f}-fold, CW Vel perhaps only {once:.1f}-fold")
    says(f"At most {worst:.1f}% of comparison stars differ as much: four blended with neighbours, one that changed itself, one unexplained.")
    says("43 of 2,878 binaries")
    says(f"Eight of the 5,405 stars changed by about 0.3 mag or more, at least {8000 / 5405:.1f} ± {1000 * math.sqrt(8) / 5405:.1f} per 1,000")
else:
    print("  entry not found beside this folder, skipped")
print("all checks passed" if not bad else f"{bad} checks FAILED")
sys.exit(bool(bad))
