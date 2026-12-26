#!/usr/bin/env python3
"""Recomputes the quoted numbers from the tables beside this file (standard library, about ten seconds)."""
import csv
import math
import random
import statistics as st
import sys
from bisect import bisect_left, insort
from pathlib import Path

HERE = Path(__file__).resolve().parent
PERIOD, ECLIPSE = 0.08699791, 4020.04064   # days; BTJD(TDB) = BJD - 2457000
EXPOSURE = {5: 1800, 32: 600, 98: 200, 109: 200, 110: 200}
OUTBURSTS = {5: [(1461.4, 1465)], 32: [(2173, 2181.8), (2193.0, 2196.8)], 98: [],
             109: [(4321.0, 4336.8), (4338.7, 4341.8)], 110: []}
bad = []


def check(what, value, quoted, tol, fmt="%.3f"):
    ok = abs(value - quoted) <= tol
    print(("ok   " if ok else "FAIL ") + what + ": " + fmt % value + "  (quoted " + fmt % quoted + ")")
    if not ok:
        bad.append(what)


def table(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def solve(A, b):
    """Solve A x = b; returns x and the inverse of A."""
    n = len(b)
    M = [list(A[i]) + [b[i]] + [float(i == j) for j in range(n)] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        d = M[i][i]
        M[i] = [v / d for v in M[i]]
        for r in range(n):
            if r != i and M[r][i]:
                q = M[r][i]
                M[r] = [v - q * w for v, w in zip(M[r], M[i])]
    return [m[n] for m in M], [m[n + 1:] for m in M]


def running_median(y, n):
    h, w = n // 2, sorted([y[0]] * (n // 2) + y[:n - n // 2])
    pad = [y[0]] * h + y + [y[-1]] * h
    out = [w[h]]
    for i in range(1, len(y)):
        del w[bisect_left(w, pad[i - 1])]
        insort(w, pad[i + n - 1])
        out.append(w[h])
    return out


def quiet(name, events):
    """Light between the outbursts, slow changes (0.6 days) taken out."""
    T = [(float(r["btjd_tdb"]), float(r["flux_small"])) for r in table(name)]
    T = [p for p in T if not any(a < p[0] < b for a, b in events)]
    n = int(0.6 / st.median(b[0] - a[0] for a, b in zip(T, T[1:]))) | 1
    parts, out = [[T[0]]], []
    for a, b in zip(T, T[1:]):
        if b[0] - a[0] > 0.3:
            parts.append([])
        parts[-1].append(b)
    for p in parts:
        if len(p) > n:
            y = [v for _, v in p]
            out += [(t, v - m) for (t, _), v, m in zip(p, y, running_median(y, n))]
    med = st.median(v for _, v in out)
    sd = 1.4826 * st.median(abs(v - med) for _, v in out)
    out = [(t, v) for t, v in out if -6 * sd < v < 4 * sd]
    med = st.median(v for _, v in out)
    return [(t, v - med) for t, v in out], sd


def phase(t):
    return ((t - ECLIPSE) / PERIOD + 0.5) % 1 - 0.5


def dip(points, sd, width=0.06):
    """Mean light at mid-eclipse minus the light on both sides, and its significance."""
    a = [v for p, v in points if abs(p) < width / 2]
    b = [v for p, v in points if width / 2 + 0.02 < abs(p) < 0.2]
    d, e = st.fmean(a) - st.fmean(b), sd * math.sqrt(1 / len(a) + 1 / len(b))
    return d, d / e


# ---------------------------------------------------------------- TESS: clock and eclipse
Q = {s: quiet("tess_sector%03d.csv" % s, OUTBURSTS[s]) for s in OUTBURSTS}
Q["comparison star"] = quiet("comparison_star_sector098.csv", [])
check("orbit (minutes)", PERIOD * 1440, 125.277, 0.0005, "%.4f")
F = {s: [(phase(t), v) for t, v in q[0]] for s, q in Q.items()}
for s, least in ((98, 16), (110, 8)):
    x = -dip(F[s], Q[s][1])[1]
    print(("ok   " if x > least else "FAIL ") + "eclipse in sector %d: %.1f sigma (quoted: more than %d)" % (s, x, least))
    if x <= least:
        bad.append("eclipse in sector %d" % s)
print("     comparison star at the same phase: %.1f sigma" % dip(F["comparison star"], Q["comparison star"][1])[1])

rng = random.Random(2)      # shuffled cycles: every cycle gets its own random phase; best of 50 phases
worst = 0
for s in (98, 110):
    nb = 100
    cyc = [(int((t - ECLIPSE) // PERIOD), (t - ECLIPSE) / PERIOD % 1, v) for t, v in Q[s][0]]
    for _ in range(60):
        sh, N, S = {}, [0] * nb, [0.0] * nb
        for c, p, v in cyc:
            if c not in sh:
                sh[c] = rng.random()
            k = int((p + sh[c]) % 1 * nb) % nb
            N[k] += 1
            S[k] += v
        for c in range(0, nb, 2):
            i = [(c + j) % nb for j in range(-3, 3)]
            o = [(c + j) % nb for j in list(range(-20, -5)) + list(range(5, 20))]
            n1, n2 = sum(N[j] for j in i), sum(N[j] for j in o)
            d = sum(S[j] for j in i) / n1 - sum(S[j] for j in o) / n2
            worst = max(worst, -d / Q[s][1] / math.sqrt(1 / n1 + 1 / n2))
print(("ok   " if worst < 5.0 else "FAIL ") + "deepest dip in 120 sets of shuffled cycles: %.1f sigma (quoted: at most 4.4 in 400 sets per sector)" % worst)
if worst >= 5.0:
    bad.append("shuffled cycles")


def binned(points, nb):
    N, S = [0] * nb, [0.0] * nb
    for p, v in points:
        k = int((p + 0.5) * nb) % nb
        N[k] += 1
        S[k] += v
    return [((k + 0.5) / nb - 0.5, S[k] / N[k], N[k]) for k in range(nb) if N[k]]


def eclipse_fit(points, sd, exposure):
    """Smooth wave (4 harmonics) plus a dip with sloping sides, both blurred by the exposure."""
    ex, B = exposure / 86400 / PERIOD, binned(points, 400)
    base = [[1.0] + [math.sin(math.pi * k * ex) / (math.pi * k * ex) * g(2 * math.pi * k * p) for k in range(1, 5) for g in (math.cos, math.sin)] for p, _, _ in B]

    def fit(cols):
        n = len(cols[0])
        A = [[sum(c[i] * c[j] * w for c, (_, _, w) in zip(cols, B)) for j in range(n)] for i in range(n)]
        b = [sum(c[i] * y * w for c, (_, y, w) in zip(cols, B)) for i in range(n)]
        x, inv = solve(A, b)
        chi = sum(w * (y - sum(u * v for u, v in zip(c, x))) ** 2 for c, (_, y, w) in zip(cols, B)) / sd ** 2
        return chi, x, inv

    def shape(p, w, c):
        s = 0.0
        for i in range(9):
            x = abs((p + ((i + 0.5) / 9 - 0.5) * ex - c + 0.5) % 1 - 0.5)
            s -= min(1.0, max(0.0, (w / 2 + 0.125 * w - x) / (0.25 * w)))
        return s / 9

    smooth = fit(base)[0]
    best = None
    W = [0.03 + 0.002 * i for i in range(36)]
    prof = {}
    for w in W:
        for c in (-0.012, -0.009, -0.006, -0.003, 0.0, 0.003, 0.006, 0.009):
            r = fit([b + [shape(p, w, c)] for b, (p, _, _) in zip(base, B)])
            prof[w] = min(prof.get(w, 1e99), r[0])
            if best is None or r[0] < best[0]:
                best = (r[0], w, c, r[1][-1], sd * math.sqrt(r[2][-1][-1]))
    inside = [w for w in W if prof[w] < best[0] + 1]
    return smooth - best[0], best[1], (max(inside) - min(inside) + 0.002) / 2, best[3], best[4]


gain, w, ew, d, ed = eclipse_fit(F[98], Q[98][1], 200)
star = st.median(float(r["flux_small"]) for r in table("tess_sector098.csv"))
check("eclipse width at half depth (minutes)", w * PERIOD * 1440, 7.5, 0.5, "%.1f")
check("light hidden, share of the G star (per cent)", 100 * d / star, 0.10, 0.01, "%.3f")
print("     width error about %.1f minutes, depth %.1f +- %.1f electrons per second, gain in chi-squared over a smooth wave %.0f" % (ew * PERIOD * 1440, d, ed, gain))

# ephemeris: shift of the mean waveform (sectors 98 and 110) in each data set
K = range(1, 7)


def wave(B, sm):
    return [[sm[k] * g(2 * math.pi * k * p) for k in K for g in (math.cos, math.sin)] for p, _, _ in B]


def sinc(x):
    return math.sin(math.pi * x) / (math.pi * x)


BB = [(p, y, n / Q[s][1] ** 2) for s in (98, 110) for p, y, n in binned(F[s], 300)]
H = wave(BB, {k: 1.0 for k in K})
coef = solve([[sum(h[i] * h[j] * n for h, (_, _, n) in zip(H, BB)) for j in range(12)] for i in range(12)],
             [sum(h[i] * y * n for h, (_, y, n) in zip(H, BB)) for i in range(12)])[0]
O = []
for s, part in ((5, ""), (32, ""), (98, "a"), (98, "b"), (109, ""), (110, "")):
    pts = [(t, v) for t, v in Q[s][0] if not part or (t < 4017) == (part == "a")]
    B = binned([(phase(t), v) for t, v in pts], 300)
    sm = {k: sinc(k * EXPOSURE[s] / 86400 / PERIOD) / sinc(k * 200 / 86400 / PERIOD) for k in K}
    G = [-0.15 + 0.002 * i for i in range(151)]
    chi = []
    for g in G:
        M = [sum(c * h for c, h in zip(coef, row)) for row in wave([(p - g, 0, 0) for p, _, _ in B], sm)]
        a = max(0.0, sum(m * y * n for m, (_, y, n) in zip(M, B)) / sum(m * m * n for m, (_, _, n) in zip(M, B)))
        chi.append(sum(n * (y - a * m) ** 2 for m, (_, y, n) in zip(M, B)) / Q[s][1] ** 2)
    j = min(range(6, len(G) - 6), key=lambda i: chi[i])
    X = [(G[i] - G[j], chi[i]) for i in range(j - 6, j + 7)]
    P = [[sum(x ** (a + b) for x, _ in X) for b in range(3)] for a in range(3)]
    c0, c1, c2 = solve(P, [sum(y * x ** a for x, y in X) for a in range(3)])[0]
    n = round((st.fmean(t for t, _ in pts) - ECLIPSE) / PERIOD)
    O.append((n, G[j] - c1 / 2 / c2, math.hypot(1 / math.sqrt(c2), 0.004)))
A = [[sum(n ** (a + b) / e ** 2 for n, _, e in O) for b in range(2)] for a in range(2)]
(b0, b1), inv = solve(A, [sum(n ** a * o / e ** 2 for n, o, e in O) for a in range(2)])
check("eclipse, BTJD(TDB)", ECLIPSE + b0 * PERIOD, 4020.04064, 0.00027, "%.5f")
check("period (days)", PERIOD * (1 + b1), 0.08699791, 0.00000002, "%.8f")
check("error of the period (1e-8 days)", 1e8 * PERIOD * math.sqrt(inv[1][1]), 2, 0.6, "%.1f")
print("     six data sets from 2018 to 2026 fit one clock: chi-squared %.1f for 4" % sum(((o - b0 - b1 * n) / e) ** 2 for n, o, e in O))


# ---------------------------------------------------------------- TESS: superhumps
def superhump(s, a, b, lo, hi):
    T = [(float(r["btjd_tdb"]), float(r["flux_large"])) for r in table("tess_sector%03d.csv" % s)]
    T = [p for p in T if a < p[0] < b]
    n = int(0.35 / st.median(y[0] - x[0] for x, y in zip(T, T[1:]))) | 1
    m = running_median([v for _, v in T], n)
    h = (n // 2 | 1) // 2
    m = [st.fmean(m[max(0, i - h):i + h + 1]) for i in range(len(m))]
    y = [v - q for (_, v), q in zip(T, m)]
    med = st.median(y)
    cut = 5 * 1.4826 * st.median(abs(v - med) for v in y)
    T, y = zip(*[(p, v) for p, v in zip(T, y) if abs(v) < cut])
    best = (0, 0)
    for i in range(int((hi - lo) / 0.002) + 1):
        f = lo + 0.002 * i
        c = sum(v * math.cos(2 * math.pi * f * (t - a)) for (t, _), v in zip(T, y))
        d = sum(v * math.sin(2 * math.pi * f * (t - a)) for (t, _), v in zip(T, y))
        best = max(best, (c * c + d * d, f))
    return best[1]


for what, s, a, b, q in (("November 2020", 32, 2174.2, 2180.6, 11.029), ("October 2026, start", 109, 4322.6, 4326.0, 10.75), ("October 2026, later", 109, 4326.0, 4329.7, 11.010)):
    f = superhump(s, a, b, 10.55, 11.4)
    check("superhumps, " + what + " (per day)", f, q, 0.012)
    print("     longer than the orbit by %.1f per cent" % (100 * (1 / PERIOD / f - 1)))


# ---------------------------------------------------------------- TESS: the eclipse inside the long outbursts
def eclipse_in_outburst(s, a, b, f, calm, period=PERIOD, centre=-0.02, width=0.15):
    """Slow trend, superhumps (4 harmonics, drifting strength) and one dip on the clock, fitted together."""
    T = [(float(r["btjd_tdb"]), float(r["flux_large"])) for r in table("tess_sector%03d.csv" % s)]
    q = st.median(v for t, v in T if calm[0] < t < calm[1])
    T = [p for p in T if a < p[0] < b]
    ex, rows = EXPOSURE[s] / 86400 / period, []
    for t, _ in T:
        x = 2 * (t - a) / (b - a) - 1
        row = [x ** i for i in range(6)]
        for k in range(1, 5):
            for g in (math.cos, math.sin):
                h = g(2 * math.pi * k * f * (t - a))
                row += [h, h * x, h * x * x]
        d = 0.0
        for i in range(9):
            y = abs(((t - ECLIPSE) / period + ((i + 0.5) / 9 - 0.5) * ex - centre + 0.5) % 1 - 0.5)
            d -= min(1.0, max(0.0, (width / 2 + 0.125 * width - y) / (0.25 * width))) / 9
        rows.append(row + [d])
    keep, n = list(range(len(T))), len(rows[0])
    for _ in range(3):
        A, c = [[0.0] * n for _ in range(n)], [0.0] * n
        for j in keep:
            r, v = rows[j], T[j][1] - q
            for i in range(n):
                c[i] += r[i] * v
                for m in range(i, n):
                    A[i][m] += r[i] * r[m]
        for i in range(n):
            for m in range(i):
                A[i][m] = A[m][i]
        x, inv = solve(A, c)
        res = [p[1] - q - sum(u * w for u, w in zip(row, x)) for p, row in zip(T, rows)]
        sd = 1.4826 * st.median(abs(res[j]) for j in keep)
        keep = [j for j in range(len(T)) if abs(res[j]) < 4 * sd]
    return x[-1] / sd / math.sqrt(inv[-1][-1]), 100 * x[-1] / (st.median(T[j][1] for j in keep) - q)


found = []
for s, a, b, f, calm in ((32, 2174.2, 2177.5, 11.029, (2183, 2192)), (32, 2177.5, 2180.6, 11.029, (2183, 2192)), (109, 4322.8, 4326.0, 10.75, (4342, 4346)),
                         (109, 4326.0, 4329.7, 11.010, (4342, 4346)), (109, 4329.7, 4333.0, 11.010, (4342, 4346))):
    found.append(eclipse_in_outburst(s, a, b, f, calm))
    other = max(eclipse_in_outburst(s, a, b, f, calm, PERIOD * k, c)[0] for k in (0.9, 1.13) for c in (-0.3, 0.0, 0.3))
    print("     eclipse inside the outburst, sector %d, day %.0f to %.0f: %.1f sigma, %.1f per cent of the extra light (other clocks: at most %.1f sigma)" % (s, a, b, *found[-1], other))
check("eclipse inside the outbursts, weakest stretch (sigma)", min(x for x, _ in found), 12, 1, "%.1f")
check("eclipse inside the outbursts, strongest stretch (sigma)", max(x for x, _ in found), 28, 1, "%.1f")
check("eclipse inside the outbursts, least share (per cent)", min(x for _, x in found), 6, 0.5, "%.1f")
check("eclipse inside the outbursts, largest share (per cent)", max(x for _, x in found), 8, 0.5, "%.1f")

for r in table("tess_controls.csv"):
    print("     sector %s: power of the clock %s, strongest wave in 16 stars %s (at %s per day), in 24 empty places %s" % tuple(r[k] for k in ("sector", "power_at_orbit", "strongest_power_of_16_stars", "star_cycles_per_day", "strongest_power_of_24_places")))

# ---------------------------------------------------------------- ASAS-SN and Gaia: outbursts
N = [(float(r["bjd"]), float(r["brightening_mag"]), int(r["images"])) for r in table("asassn_nights.csv")]
hot = [p for p in N if p[1] > 0.045 and p[2] >= 2]
events = [[hot[0]]]
for a, b in zip(hot, hot[1:]):
    if b[0] - a[0] > 6:
        events.append([])
    events[-1].append(b)
check("brightenings in ASAS-SN", len(events), 46, 0, "%d")
print("     from %.0f to %.0f (BJD), height %.2f to %.2f mag" % (events[0][0][0], events[-1][-1][0], min(max(p[1] for p in e) for e in events), max(max(p[1] for p in e) for e in events)))
for when, a, b in (("December 2018", 1462, 1465), ("November 2020", 2174.2, 2180.6), ("October 2026", 4321, 4336)):
    e = [e for e in events if any(a - 1 < p[0] - 2457000 < b + 1 for p in e)]
    check("TESS outburst of " + when + " also in ASAS-SN", len(e), 1, 0, "%d")
G = [(float(r["bjd"]), float(r["g_mag"]), r["bp_mag"]) for r in table("gaia_brightness.csv")]
g0, b0_ = st.median(g[1] for g in G), st.median(float(g[2]) for g in G if g[2])
up = []
for t, g, b in G:
    if (g < g0 - 0.008 or (b and g0 - g < -0.003 and float(b) < b0_ - 0.04)) and not (up and t - up[-1] < 2):
        up.append(t)
print("     Gaia: extra light at BJD " + ", ".join("%.1f" % t for t in up))
check("outbursts caught by Gaia", len(up), 4, 0, "%d")
check("of these also in ASAS-SN within 3 days", sum(any(abs(p[0] - t) < 3 for p in hot) for t in up), 3, 0, "%d")
check("largest brightening in Gaia (mag)", g0 - min(g[1] for g in G), 0.11, 0.01, "%.2f")

# ---------------------------------------------------------------- where the light is
S = [[float(v) for v in r.values()] for r in table("gaia_scans.csv")]


def place(ve, vn):
    A, b, R = [[0.0, 0.0], [0.0, 0.0]], [0.0, 0.0], []
    for psi, yr, w_, e in S:
        u = (math.sin(math.radians(psi)), math.cos(math.radians(psi)))
        w_ -= (ve * u[0] + vn * u[1]) * (yr - 2016.4)
        R.append((u, w_, e))
        for i in range(2):
            b[i] += u[i] * w_ / e ** 2
            for j in range(2):
                A[i][j] += u[i] * u[j] / e ** 2
    x, _ = solve(A, b)
    return x, sum(((u[0] * x[0] + u[1] * x[1] - w_) / e) ** 2 for u, w_, e in R)


PM = (0.0389, -0.0119)      # own motion of the G star, arcsec per year (Gaia DR4)
(E0, N0), c_with = place(0, 0)
_, c_still = place(-PM[0], -PM[1])
check("Gaia offset east (arcsec)", E0, -0.25, 0.01, "%.2f")
check("Gaia offset north (arcsec)", N0, 0.27, 0.01, "%.2f")
check("Gaia separation (arcsec)", math.hypot(E0, N0), 0.37, 0.01, "%.2f")
check("Gaia alone prefers a motionless star by (chi-squared)", c_with - c_still, 4.9, 0.1, "%.1f")
S_all, S = S, [x for x in S if x[1] != 2017.18]
check("Gaia separation without the scan of March 2017 (arcsec)", math.hypot(*place(0, 0)[0]), 0.26, 0.01, "%.2f")
S = S_all
R = [{k: (v if k in ("survey", "band") else float(v)) for k, v in r.items()} for r in table("offsets.csv")]


def mean(rows, c):
    w_ = [1 / r[c + "_error"] ** 2 for r in rows]
    return sum(r[c + "_arcsec"] * q for r, q in zip(rows, w_)) / sum(w_), 2 / math.sqrt(sum(w_))   # errors doubled


for band, quoted in (("g", (-0.24, 0.06, 0.34, 0.06)), ("r", (-0.16, 0.06, 0.13, 0.12))):
    z = [r for r in R if r["survey"] == "ZTF" and r["band"] == band]
    v = mean(z, "east") + mean(z, "north")
    for what, x, q in zip(("east", "error", "north", "error"), v, quoted):
        check("ZTF %s, %s (arcsec)" % (band, what), x, q, 0.0101, "%.3f")


def chi2(rows, ve, vn):
    tot = 0.0
    for c, v in (("east", ve), ("north", vn)):
        P = [(r[c + "_arcsec"] - v * (r["mean_year"] - 2016.4), r[c + "_error"] * (2 if r["survey"] == "ZTF" else 1)) for r in rows]
        m = sum(y / e ** 2 for y, e in P) / sum(1 / e ** 2 for _, e in P)
        tot += sum(((y - m) / e) ** 2 for y, e in P)
    return tot


check("both move alike, Gaia and ZTF (chi-squared)", chi2(R, 0, 0), 7.6, 0.1, "%.1f")
check("motionless background star (chi-squared)", chi2(R, -PM[0], -PM[1]), 39.7, 0.4, "%.1f")


def ztf_images(band):
    """Second ZTF measurement: position of the star in each image against its brightness, season by season; the air's
    refraction is one more term, images more than 3.5 sigma off are left out. Returns the offset of the extra light."""
    T = [r for r in table("ztf_image_positions.csv") if r["band"] == band]
    calm = st.median(float(r["flux_ratio"]) for r in T if r["state"] == "quiet")
    P = []
    for r in T:
        f = max(0.0, float(r["flux_ratio"]) / calm - 1) if r["state"] == "outburst" else 0.0
        P.append((f, int((float(r["jd"]) - 2458300) // 365.25), r))
    P = [p for p in P if p[2]["state"] == "quiet" or p[0] >= 0.03]
    years = sorted({p[1] for p in P if p[0]} & {p[1] for p in P if not p[0]})
    P = [p for p in P if p[1] in years]
    out = []
    for c in ("east", "north"):
        Y = [float(p[2][c + "_arcsec"]) for p in P]
        X = [[p[0] / (1 + p[0])] + [float(p[1] == y) for y in years] + [float(p[2]["refraction_" + c]) - (0.0 if c == "east" else 1.0)] for p in P]
        keep = [j for j in range(len(P)) if abs(Y[j]) < 0.5]
        for _ in range(4):
            n = len(X[0])
            x, inv = solve([[sum(X[j][a] * X[j][b] for j in keep) for b in range(n)] for a in range(n)], [sum(X[j][a] * Y[j] for j in keep) for a in range(n)])
            res = [y - sum(u * v for u, v in zip(row, x)) for y, row in zip(Y, X)]
            sd, used = 1.4826 * st.median(abs(res[j]) for j in keep), keep
            keep = [j for j in keep if abs(res[j]) < 3.5 * sd]
        s2 = sum(res[j] ** 2 for j in used) / (len(used) - n)
        out += [x[0], math.sqrt(inv[0][0] * s2)]
    return out, len(T), sum(r["state"] == "outburst" for r in T)


for band, quoted in (("g", (-0.24, 0.04, 0.32, 0.05)), ("r", (-0.25, 0.06, 0.23, 0.09))):
    v, n_all, n_hot = ztf_images(band)
    print("     second fit, ZTF %s: %d images, %d in outburst" % (band, n_all, n_hot))
    for what, x, q in zip(("east", "error", "north", "error"), v, quoted):
        check("ZTF %s, second fit, %s (arcsec)" % (band, what), x, q, 0.0051, "%.3f")


def chi2_free_scale(ve, vn):
    """The same, but every ZTF offset may be off by one common factor."""
    best = 1e99
    for i in range(61):
        for j in range(61):
            e0, n0, my, mm, yy = -0.40 + 0.005 * i, 0.10 + 0.005 * j, 0.0, 0.0, 0.0
            tot = 0.0
            for r in R:
                dt = r["mean_year"] - 2016.4
                for c, m in (("east", e0 + ve * dt), ("north", n0 + vn * dt)):
                    e = r[c + "_error"] * (2 if r["survey"] == "ZTF" else 1)
                    if r["survey"] == "ZTF":
                        my, mm, yy = my + m * r[c + "_arcsec"] / e ** 2, mm + m * m / e ** 2, yy + (r[c + "_arcsec"] / e) ** 2
                    else:
                        tot += ((r[c + "_arcsec"] - m) / e) ** 2
            best = min(best, tot + yy - my * my / mm)
    return best


print("     with the Gaia scan of March 2017 and a free scale for ZTF: both move alike %.1f, motionless %.1f" % (chi2_free_scale(0, 0), chi2_free_scale(-PM[0], -PM[1])))


def three_scans(ve, vn, scales=(1.0,), with_ztf=True):
    """Gaia without the scan of March 2017 and ZTF in one fit; returns chi-squared, east, north (at 2016.4)."""
    best = (1e99, 0, 0)
    for k in scales:
        rows = []
        for psi, yr, w_, e in S:
            if yr != 2017.18:
                a, b = math.sin(math.radians(psi)), math.cos(math.radians(psi))
                rows.append((a / e, b / e, (w_ - (a * ve + b * vn) * (yr - 2016.4)) / e))
        for r in R:
            if with_ztf and r["survey"] == "ZTF":
                dt = r["mean_year"] - 2016.4
                e = 2 * r["east_error"]
                rows.append((k / e, 0.0, (r["east_arcsec"] - k * ve * dt) / e))
                e = 2 * r["north_error"]
                rows.append((0.0, k / e, (r["north_arcsec"] - k * vn * dt) / e))
        x, _ = solve([[sum(p[i] * p[j] for p in rows) for j in (0, 1)] for i in (0, 1)], [sum(p[i] * p[2] for p in rows) for i in (0, 1)])
        best = min(best, (sum((p[0] * x[0] + p[1] * x[1] - p[2]) ** 2 for p in rows), x[0], x[1]))
    return best


FREE = [0.3 + 0.01 * i for i in range(221)]
_, e3, n3 = three_scans(0, 0, with_ztf=False)
check("Gaia, three scans, east (arcsec)", e3, -0.17, 0.0101, "%.3f")
check("Gaia, three scans, north (arcsec)", n3, 0.20, 0.0101, "%.3f")
check("three scans and ZTF, both move alike (chi-squared)", three_scans(0, 0)[0], 8.3, 0.1, "%.1f")
check("three scans and ZTF, motionless background star (chi-squared)", three_scans(-PM[0], -PM[1])[0], 30.0, 0.1, "%.1f")
check("the same with a free scale, both move alike (chi-squared)", three_scans(0, 0, FREE)[0], 6.8, 0.1, "%.1f")
check("the same with a free scale, motionless (chi-squared)", three_scans(-PM[0], -PM[1], FREE)[0], 13.4, 0.1, "%.1f")
check("Gaia, three scans alone: difference in chi-squared", three_scans(0, 0, with_ztf=False)[0] - three_scans(-PM[0], -PM[1], with_ztf=False)[0], 0, 0.3, "%.1f")
_, e4, n4 = three_scans(-PM[0], -PM[1], with_ztf=False)
check("background star at the end of 2026, from three scans (arcsec)", math.hypot(e4 - PM[0] * 10.58, n4 - PM[1] * 10.58), 0.72, 0.01, "%.2f")
two = [ztf_images(b)[0] for b in "gr"]
check("ZTF, second fit, separation from both bands (arcsec)", math.hypot(*(sum(v[i] / v[i + 1] ** 2 for v in two) / sum(1 / v[i + 1] ** 2 for v in two) for i in (0, 2))), 0.39, 0.01, "%.2f")
g_, r_ = ([mean([r for r in R if r["survey"] == "ZTF" and r["band"] == b], c) for c in ("east", "north")] for b in "gr")
print("     ZTF g against r: chi-squared %.1f for 2" % sum((x[0] - y[0]) ** 2 / (x[1] ** 2 + y[1] ** 2) for x, y in zip(g_, r_)))
Z = [r for r in R if r["survey"] == "ZTF"]
check("ZTF alone prefers the pair by (chi-squared)", chi2(Z, -PM[0], -PM[1]) - chi2(Z, 0, 0), 3.7, 0.15, "%.1f")
check("background star at the end of 2026 (arcsec)", math.hypot(-0.25 - PM[0] * (2026.98 - 2016.4), 0.27 - PM[1] * (2026.98 - 2016.4)), 0.77, 0.01, "%.2f")

# ---------------------------------------------------------------- distance and chance
plx, bias, eplx = 3.0631, -0.0638, 0.012      # Gaia DR4, mas
D = 1000 / (plx - bias)
check("distance of the G star (pc)", D, 319.8, 0.1, "%.1f")
check("its error (pc)", D * eplx / (plx - bias), 1.2, 0.05, "%.1f")
check("separation on the sky if both belong together, 0.3 arcsec (au)", D * 0.3, 95, 1.5, "%.0f")
check("separation on the sky if both belong together, 0.4 arcsec (au)", D * 0.4, 130, 2.5, "%.0f")


def chance(latitude):
    """Cataclysmic variables within 0.45 arcsec of one star: 4.8e-6 per cubic parsec, scale height 280 pc, to 1.5 kpc."""
    n, step = 0.0, 0.5
    for i in range(3000):
        r = (i + 0.5) * step
        n += 4.8e-6 * math.exp(-r * math.sin(math.radians(latitude)) / 280) * r * r * step
    return n * math.pi * math.radians(0.45 / 3600) ** 2


check("chance per star of a cataclysmic variable within 0.45 arcsec (1e-8)", 1e8 * chance(32.9), 1.1, 0.15, "%.1f")
C = [(float(r["abs_latitude_from"]), int(r["stars"])) for r in table("bright_star_counts.csv")]
check("Gaia stars at least this bright (million)", sum(n for _, n in C) / 1e6, 2.65, 0.01, "%.2f")
check("chance cases expected among them", sum(n * chance(b + 5) for b, n in C), 0.1, 0.02, "%.2f")
U = sorted((float(r["fuv_mag"]), r["gaia_dr3"]) for r in table("galex_sunlike_stars.csv") if r["fuv_mag"])
check("GALEX: similar stars", len(table("galex_sunlike_stars.csv")), 90, 0, "%d")
check("GALEX far ultraviolet, this star", U[0][0] if U[0][1] == "3184318611867438720" else 99, 17.7, 0.05, "%.1f")
check("GALEX far ultraviolet, next brightest", U[1][0], 21.2, 0.05, "%.1f")
for what, f, m, a, q in (("superoutburst October 2026, ASAS-SN g", 0.275, 12.35, 0.18, 6.05), ("normal outburst December 2020, TESS", 160 / 4400, 11.327, 0.09, 7.31)):
    check("absolute magnitude, " + what, m - 2.5 * math.log10(f) - 5 * math.log10(D / 10) - a, q, 0.05, "%.2f")

print("\n%s" % ("ALL QUOTED NUMBERS REPRODUCED" if not bad else "MISMATCH: " + "; ".join(bad)))
sys.exit(1 if bad else 0)
