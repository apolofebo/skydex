"""Recomputes the numbers quoted in the entry from the tables in j194314/ and j083402/. Python standard library only, well under a minute.
python3 verify.py      compares every number with the tables and with the text of the entry; stops with an error if one differs"""
import csv, math, os, re, sys
from operator import mul
H = os.path.dirname(os.path.abspath(__file__)); ID = 'two-rr-lyrae-second-beat-led-for-a-while'; BAD, QUOTES = [], []
def ok(good, what): print('  ok ' if good else '  BAD', what); BAD.extend([] if good else [what])
def says(*text): QUOTES.extend(text)

def j194314():
    """PS1-3PI J194314.20+014633.2: usual beat 0.3125 days, second beat ("visitor") 0.3212 days"""
    SCALE = {'zg': 1.0, 'zr': 1.43, '_c': 1.08, '_o': 1.52, 'G': 1.25, 'g': 1.0, 'r': 1.40, 'i': 1.75, 'z': 1.90, 'y': 1.95}
    year = lambda t: 2000 + (t - 51544.5) / 365.25
    dot = lambda a, b: sum(map(mul, a, b))
    table = lambda n: list(csv.DictReader(open(os.path.join(H, 'j194314', n))))
    def median(x): x = sorted(x); n = len(x); return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2

    def load(name, star=None):
        """time, magnitude against the median of its series, scaled to green light; weight; series"""
        R = [(float(r['time']), float(r['mag']), float(r['err']), r['series']) for r in table(name + '.csv') if star is None or r['star'] == star]; M = {s: median([r[1] for r in R if r[3] == s]) for s in {r[3] for r in R}}; o = []
        for t, m, e, s in R:
            k = next((v for q, v in SCALE.items() if len(q) > 1 and q in s), SCALE.get(s, 1.0)); m -= M[s]
            if abs(m) < .8: o.append((t, m * k, 1 / ((e * k) ** 2 + .025 ** 2), s))
        return o
    DATA = {n: load(n) for n in ('ztf', 'atlas', 'gaia_dr4', 'panstarrs')}
    part = lambda n, a, b: [r for r in DATA[n] if float(a) <= year(r[0]) < float(b)]

    def solve(A, b):
        n = len(b); M = [list(A[i]) + [b[i]] for i in range(n)]
        for i in range(n):
            p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
            for r in range(i + 1, n):
                f = M[r][i] / M[i][i]
                if f: M[r] = [x - f * y for x, y in zip(M[r], M[i])]
        x = [0.] * n
        for i in reversed(range(n)): x[i] = (M[i][n] - dot(M[i][i + 1:n], x[i + 1:])) / M[i][i]
        return x

    def fit(R, F):
        """least squares of the waves F (beats per day) with one zero point per series; full heights and leftovers"""
        t0 = sum(r[0] for r in R) / len(R); S = sorted({r[3] for r in R}); X = [[float(r[3] == s) for r in R] for s in S]
        for f in F: a = [2 * math.pi * f * (r[0] - t0) for r in R]; X += [[math.cos(q) for q in a], [math.sin(q) for q in a]]
        y, w = [r[1] for r in R], [r[2] for r in R]; WX = [list(map(mul, c, w)) for c in X]; c = solve([[dot(a, b) for b in X] for a in WX], [dot(a, y) for a in WX]); k = len(S)
        return [2 * math.hypot(c[k + 2 * j], c[k + 2 * j + 1]) for j in range(len(F))], [v - dot(c, col) for v, col in zip(y, zip(*X))]
    def waves(pu, pv, rich, mirror=False): u, v = 1 / pu, 1 / pv; return [u, v] + ([2 * u, 2 * v, u + v] if rich else []) + ([2 * u - v, 2 * v - u] if mirror else [])
    def clipped(R, F): r = fit(R, F)[1]; lim = 5 * 1.4826 * median([abs(x) for x in r]); return [q for q, x in zip(R, r) if abs(x) < lim]

    def blind(R, f1=1.5, f2=6.):
        """strongest single wave with a free mean per series, period between 0.17 and 0.67 days"""
        T = max(r[0] for r in R) - min(r[0] for r in R); D = []; W = sum(r[2] for r in R); t0 = R[0][0]; best = (0, 0); f = f1
        for s in {r[3] for r in R}: q = [r for r in R if r[3] == s]; m = sum(r[1] * r[2] for r in q) / sum(r[2] for r in q); D += [(2 * math.pi * (r[0] - t0), r[1] - m, r[2] / W) for r in q]
        X, WY, WW = [d[0] for d in D], [d[1] * d[2] for d in D], [d[2] for d in D]
        while f < f2:
            c, s = [math.cos(f * x) for x in X], [math.sin(f * x) for x in X]; cw = list(map(mul, c, WW)); C, S, cc, cs = sum(cw), dot(s, WW), dot(c, cw), dot(s, cw); a, b, g = cc - C * C, (1 - cc) - S * S, cs - C * S; yc, ys = dot(c, WY), dot(s, WY); best = max(best, ((yc * yc * b + ys * ys * a - 2 * yc * ys * g) / (a * b - g * g), f)); f += .15 / T
        return 1 / best[1]

    print('1. Strongest period of each survey alone, no period assumed')
    for n in ('ztf', 'atlas'):
        for a, want in ((2018.1, '0.321'), (2025.1, '0.312')): p = blind(part(n, a, a + 1)); ok(f'{p:.6f}'.startswith(want), f'{n} {int(a)}: {p:.5f} days, table {next(r["strongest_period"] for r in table("blind.csv") if r["telescope"] == n and float(r["start"]) == a)}')
    print('2. Both beats, season by season, at the periods of seasons.csv; then with the two mirrored waves')
    S, MI = {}, {(r['telescope'], r['start']): r for r in table('mirror.csv')}
    for r in table('seasons.csv'):
        q = part(r['telescope'], r['start'], r['end']); rich = len(q) >= 100; F = waves(float(r['usual_period']), float(r['visitor_period']), rich); q = clipped(q, F); A = fit(q, F)[0]; B = fit(q, waves(float(r['usual_period']), float(r['visitor_period']), rich, True))[0]; m = MI[r['telescope'], r['start']]; S[r['telescope'], r['start'][:4]] = r
        good = abs(A[0] - float(r['usual'])) < .006 and abs(A[1] - float(r['visitor'])) < .006 and abs(len(q) - int(r['points'])) <= 1; few = r['telescope'] in ('gaia_dr4', 'panstarrs') or r['start'] == '2016.1'
        ok(good and (few or max(abs(B[0] - float(m['usual'])), abs(B[1] - float(m['visitor']))) < .01), f"{r['telescope']:9s} {r['start']}: {A[0]:.3f} {A[1]:.3f} (table {r['usual']} {r['visitor']}); with mirrored waves {B[0]:.3f} {B[1]:.3f} (table {m['usual']} {m['visitor']})")
    print('3. Who leads')
    g = lambda n, y, k: float(S[n, y][k])
    for n in ('ztf', 'atlas'):
        m = MI[n, '2018.1']; ok(g(n, '2018', 'visitor') - g(n, '2018', 'usual') > .1 and float(m['lead']) > 5 * float(m['lead_err']), f"{n} 2018: visitor ahead by {m['lead']} +/- {m['lead_err']} mag with the mirrored waves")
        for y in ('2019', '2020'): ok(abs(float(MI[n, y + '.1']['lead'])) < 2 * float(MI[n, y + '.1']['lead_err']), f'{n} {y}: a tie')
        for y in range(2021, 2026): ok(g(n, str(y), 'usual') > 2 * g(n, str(y), 'visitor'), f'{n} {y}: usual beat more than twice as strong')
    ok(abs(float(MI['atlas', '2017.1']['lead'])) < 2 * float(MI['atlas', '2017.1']['lead_err']), 'atlas 2017: a tie')
    ok(all(max(float(m['at_03042']), float(m['at_03304'])) < .035 for (n, a), m in MI.items() if n in ('ztf', 'atlas') and a > '2017'), 'mirrored waves below 0.035 mag in every season since 2017')
    ok(all(max(float(MI[n, '2018.1'][k]) for k in ('at_03042', 'at_03304')) <= .02 for n in ('ztf', 'atlas')), 'mirrored waves of 2018 at most 0.02 mag')
    ok(all(max(abs(float(m['usual']) - float(m['usual_plain'])), abs(float(m['visitor']) - float(m['visitor_plain']))) <= .0101 for (n, a), m in MI.items() if n in ('ztf', 'atlas') and a > '2017'), 'mirrored waves change no swing since 2017 by more than 0.01 mag')
    print('4. TESS')
    for r in table('tess_waves.csv'):
        R = [(float(q['time']), float(q['flat']), 1., 'T') for q in table('tess.csv') if q['sector'] == r['sector']]; A = fit(R, waves(float(r['usual_period']), float(r['visitor_period']), True, True))[0]
        ok(abs(A[0] - float(r['usual'])) < .06 * A[0] and abs(A[1] / A[0] - float(r['ratio'])) < .03 and abs(A[4] - float(r['sum_wave'])) < .1, f"sector {r['sector']}: {A[0]:.2f} {A[1]:.2f} e/s, ratio {A[1] / A[0]:.2f} (table {r['ratio']} +/- {r['ratio_err']}), sum wave {A[4]:.2f} (table {r['sum_wave']}, chance {r['chance95']})")
        ok(abs(float(r['strongest_free']) - .3125) < .0003 and abs(float(r['second_free']) - .3212) < .0003, f"sector {r['sector']}: free search finds {r['strongest_free']} and {r['second_free']} days")
    print('5. Before 2018, sampling, comparison stars')
    A = {(r['telescope'], r['start']): r for r in table('arrival.csv')}
    for k in (('gaia_dr4', '2014.5'), ('atlas', '2015.5'), ('atlas', '2016.1')): ok(A[k]['other_ranges_better'] == '0', f"{k[0]} from {k[1]}: visitor better than all {A[k]['other_ranges']} other ranges")
    ok(int(A['panstarrs', '2009']['other_ranges_better']) > 5, 'Pan-STARRS: visitor not detected'); ok(all(int(r['looks_as_weak_as_seen']) <= .05 * int(r['trials']) for r in table('limits.csv') if float(r['planted']) >= .2), 'Pan-STARRS: a steady visitor of 0.2 mag would have shown')
    Z = [r for r in table('sampling.csv') if float(r['usual_in']) > .4]; ok(sum(int(r['trials']) for r in Z) == 1200 and all(r['lead_of_0p10_or_more'] == '0' for r in Z), '1,200 artificial stars with a strong usual beat: none shows the lead of 2018')
    ok(max(max(float(r['at_usual']), float(r['at_visitor'])) for r in table('comparison.csv')) < .02, 'two comparison stars below 0.02 mag in every season')
    n = len(table('atlas.csv')); ok(3900 < n < 3930, f'{n} ATLAS images')
    print('6. Sentences about J194314'); B2 = lambda n, y, k: f'{g(n, y, k):.2f}'; L = lambda n: f"{float(MI[n, '2018.1']['lead']):.2f} ± {float(MI[n, '2018.1']['lead_err']):.2f}"; ratio = [g(n, '2018', 'visitor') / g(n, '2018', 'usual') for n in ('ztf', 'atlas')]
    ok(B2('atlas', '2018', 'usual') == B2('ztf', '2018', 'usual') and all(B2(n, '2018', 'usual_err') == '0.01' for n in ('ztf', 'atlas')), 'usual beat in 2018 the same in both')
    second = f"{B2('ztf', '2018', 'visitor')} ± {B2('ztf', '2018', 'visitor_err')}", f"{B2('atlas', '2018', 'visitor')} ± {B2('atlas', '2018', 'visitor_err')} mag"
    says(f"In 2018 the second beat swung by {second[0]} (ZTF) and {second[1]} (ATLAS), the usual one by {B2('ztf', '2018', 'usual')} mag in both", f"{second[0]} and {second[1]} against {B2('ztf', '2018', 'usual')} mag in both", '2017 (ATLAS alone), 2019 and 2020 are ties'); ok(('ztf', '2017') not in S, 'no ZTF data in 2017')
    says(f"by 2025 the second beat had {B2('ztf', '2025', 'visitor')} and {B2('atlas', '2025', 'visitor')} mag against {B2('ztf', '2025', 'usual')} and {B2('atlas', '2025', 'usual')} mag", f"leaves a lead of {L('ztf')} and {L('atlas')} mag", 'None of 1,200 artificial stars', f'{n:,} ATLAS images', f'{ratio[0]:.1f} to {ratio[1]:.1f} times the usual beat in J194314 in 2018')
    gap = [1 / (1 / float(r['usual_period']) - 1 / float(r['visitor_period'])) for (q, _), r in S.items() if q in ('ztf', 'atlas')]; ok(f'{min(gap):.1f} to {max(gap):.1f}' == '11.5 to 11.7', f'spacing: one cycle in {min(gap):.2f} to {max(gap):.2f} days'); says(f'a cycle of {sum(gap) / len(gap):.1f} days', '11.5 to 11.7 days')
    p = [sum(float(r[k]) for (q, _), r in S.items() if q in ('ztf', 'atlas')) / len(gap) for k in ('usual_period', 'visitor_period')]; says(f'| {p[0]:.4f} days | {p[1]:.4f} days | 2018 |', f'every {24 * p[0]:.2f} and'); T = [r['mean_year'][:4] for r in table('tess_waves.csv')]; says(f'TESS finds both beats in {T[0]} and {T[1]}')
    big = {r['sector']: float(r['sum_wave']) > float(r['chance_max']) for r in table('tess_waves.csv')}; ok(big == {'54': False, '81': True}, 'sum wave above every other place in 2024, not in 2022'); says('(in J194314 clearly in 2024)')
    N = {math.floor(float(r['time']) - .2) for r in table('panstarrs.csv')}; ok(len(N) == 22, f'Pan-STARRS: {len(N)} nights'); says('Pan-STARRS has just 22 nights'); Y = [year(r[0]) for r in DATA['panstarrs']]; ok((int(min(Y)), int(max(Y))) == (2009, 2013), f'   {min(Y):.1f} to {max(Y):.1f}'); says('Pan-STARRS (2009 to 2013)', 'late 2014 and 2015')
    says(f'{p[0]:.4f} days', f'{p[1]:.4f} days', 'led in 2018 by', f"{second[0]} mag (ZTF) and {second[1]} (ATLAS) against {B2('ztf', '2018', 'usual')} mag in both; equal in 2019 and 2020", f"{B2('ztf', '2025', 'visitor')} and {B2('atlas', '2025', 'visitor')} mag against {B2('ztf', '2025', 'usual')} and {B2('atlas', '2025', 'usual')} mag", 'the usual beat has led since 2021')

def j083402():
    """CSS J083402.0+342405: usual beat ("main") 0.3442 days, second beat ("side") 0.3523 days"""
    GREEN = {'zr': 1 / .72, ' V': 1 / .84}; REF = 59215.; MAIN, SIDE = 1 / .34424, 1 / .35232; MIRROR, FAR = 2 * MAIN - SIDE, 2 * SIDE - MAIN
    year = lambda t: 2000 + (t - 51544.5) / 365.25
    season = lambda t: (lambda s: f'{s - 1}/{s % 100:02d}')(math.floor(year(t) + .42))
    dot = lambda a, b: sum(map(mul, a, b))
    table = lambda n: list(csv.DictReader(open(os.path.join(H, 'j083402', n + '.csv'))))
    F = lambda r, k: float(r[k])
    def median(x): x = sorted(x); n = len(x); return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2
    def check(what, value, quoted):
        d = len(quoted.split('.')[1]) if '.' in quoted else 0; ok(f'{value:.{d}f}' == quoted, f'{what}: {value:.{d + 2}f}, quoted {quoted}')

    def load(name, keep, star=None, survey=None, floor=.03):
        """time, brightness against the median of its series (scaled to green light), weight, series; series with fewer than five points are left out"""
        G = {}
        for r in table(name):
            if (star is None or (r['gaia_dr3'] == star and r['survey'] == survey)) and keep(float(r['time'])): G.setdefault(r['series'], []).append((float(r['time']), float(r['mag']), float(r['err'])))
        o = []
        for s, q in G.items():
            if len(q) >= 5: M = median([x[1] for x in q]); k = next((v for g, v in GREEN.items() if g in s), 1.); o += [(t, (m - M) * k, 1 / ((e * k) ** 2 + floor ** 2), s) for t, m, e in q]
        return o

    def solve(A, b):
        n = len(b); M = [list(A[i]) + [b[i]] for i in range(n)]
        for i in range(n):
            p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
            for r in range(i + 1, n):
                f = M[r][i] / M[i][i]
                if f: M[r] = [x - f * y for x, y in zip(M[r], M[i])]
        x = [0.] * n
        for i in reversed(range(n)): x[i] = (M[i][n] - dot(M[i][i + 1:n], x[i + 1:])) / M[i][i]
        return x

    def fit(R, waves, drift=0):
        """least squares of all waves [(beats per day, harmonics)] together with one zero point (or a polynomial) per series: heights, phases, leftovers"""
        S = sorted({r[3] for r in R}); X = []
        for s in S:
            c = [r[0] for r in R if r[3] == s]; c = sum(c) / len(c); X += [[((r[0] - c) / 7) ** p if r[3] == s else 0. for r in R] for p in range(drift + 1)]
        k = len(X)
        for f, h in waves:
            for j in range(1, h + 1): p = [2 * math.pi * j * f * (r[0] - REF) for r in R]; X += [list(map(math.cos, p)), list(map(math.sin, p))]
        y, w = [r[1] for r in R], [r[2] for r in R]; WX = [list(map(mul, c, w)) for c in X]; n = len(X); A = [[0.] * n for _ in X]
        for i in range(n):
            for j in range(i, n): A[i][j] = A[j][i] = dot(WX[i], X[j])
        c = solve(A, [dot(q, y) for q in WX]); left = [v - dot(c, col) for v, col in zip(y, zip(*X))]; o = []
        for f, h in waves: o.append((2 * math.hypot(c[k], c[k + 1]), math.atan2(-c[k + 1], c[k]) / 2 / math.pi % 1)); k += 2 * h
        return [a for a, _ in o], [p for _, p in o], left
    def clipped(R, waves, drift=0): z = [abs(x) * math.sqrt(r[2]) for x, r in zip(fit(R, waves, drift)[2], R)]; lim = 4.5 * 1.4826 * median(z); return [q for q, x in zip(R, z) if x < lim]

    def blind(R, f1=2.5, f2=3.334):
        """strongest single wave between 0.30 and 0.40 days, any beat unknown; the mean of every series is taken out first"""
        B = {}
        for r in R: B.setdefault(r[3], []).append(r)
        D = []; W = sum(r[2] for r in R)
        for q in B.values(): m = sum(r[1] * r[2] for r in q) / sum(r[2] for r in q); D += [(r[0] - REF, r[1] - m, r[2] / W) for r in q]
        t = [d[0] for d in D]; w = [d[2] for d in D]; wy = [d[1] * d[2] for d in D]; T = max(t) - min(t); best = (0, 0); f = f1
        while f < f2:
            a = [2 * math.pi * f * x for x in t]; c = list(map(math.cos, a)); s = list(map(math.sin, a)); C, Z, Yc, Ys = dot(w, c), dot(w, s), dot(wy, c), dot(wy, s); wc = list(map(mul, w, c)); cc = dot(wc, c) - C * C; cs = dot(wc, s) - C * Z; ss = 1 - dot(wc, c) - Z * Z
            best = max(best, ((Yc * Yc * ss + Ys * Ys * cc - 2 * Yc * Ys * cs) / (cc * ss - cs * cs), f)); f += .15 / T
        return 1 / best[1]

    S = {(r['survey'], r['season']): r for r in table('seasons')}; YEARS = [f'{y}/{(y + 1) % 100:02d}' for y in range(2013, 2026)]; LED = ('2018/19', '2019/20', '2020/21'); OPEN = .002 * .3483 ** 2
    print('1. Every season of each survey alone: strongest period between 0.30 and 0.40 days, and all waves together')
    shift = 0.
    for (n, y), r in S.items():
        R = load(n, lambda t: season(t) == y); q = .35232 if y in LED else .34424; p = blind(R); ok(abs(p - q) < .0003 and abs(F(r, 'strongest_period') - q) < .0003, f'{n} {y}: strongest {p:.4f} days, seasons.csv {F(r, "strongest_period"):.4f}, quoted {q:.4f}')
        w = [(1 / F(r, 'main_period'), 2), (1 / F(r, 'side_period'), 1), (MIRROR, 1), (FAR, 1)]; R = clipped(R, w); A = fit(R, w)[0]; B = fit(R, w[:2])[0]; ph = fit(R, [(MAIN, 2), (SIDE, 1), (MIRROR, 1), (FAR, 1)])[1]; near = lambda a, b: abs((a - b + .5) % 1 - .5)
        ok(abs(len(R) - int(r['points'])) <= 2 and all(abs(a - F(r, k)) < .006 for a, k in zip(A, ('main', 'side', 'mirror'))) and near(ph[0], F(r, 'main_phase')) < .03 and (F(r, 'side') < .1 or near(ph[1], F(r, 'side_phase')) < .03), '     %3d points: main beat %.3f, side beat %.3f, mirror wave %.3f mag' % (len(R), *A[:3]))
        ok((A[1] > A[0]) == (B[1] > B[0]) == (y in LED), '     same order without the mirror waves: %.3f, %.3f mag' % tuple(B)); shift = max(shift, abs(F(r, 'main') - F(r, 'main_without_mirrors')), abs(F(r, 'side') - F(r, 'side_without_mirrors')))
    check('largest shift of a swing when the mirror waves are left out', shift, '0.01')

    print('2. The table and the claim')
    cell = lambda r, k: '–' if r is None else f'{F(r, k):.2f} ± {max(.01, round(F(r, k + "_err"), 2)):.2f}' + (' *' if k == ('side' if F(r, 'side') < F(r, 'main') else 'main') and F(r, k) < F(r, 'chance95_of_weaker') else '')
    for n, y, m, s in (('asassn', '2018/19', '0.06', '0.25'), ('ztf', '2018/19', '0.09', '0.22'), ('asassn', '2022/23', '0.49', '0.04'), ('ztf', '2022/23', '0.44', '0.04'), ('asassn', '2017/18', '0.21', '0.18')): check(f'{n} {y}, main beat', F(S[n, y], 'main'), m); check(f'{n} {y}, side beat', F(S[n, y], 'side'), s)

    for n, q in (('asassn', '4.1'), ('ztf', '2.6')): check(f'{n} 2018/19, side over main', F(S[n, '2018/19'], 'side') / F(S[n, '2018/19'], 'main'), q)

    v = [F(S[n, y], k) for n in ('asassn', 'ztf') for y in YEARS[9:] for k in ('side', 'mirror')]; ok(max(v) < .06, 'side beat and mirror wave since 2022/23: %.3f to %.3f mag' % (min(v), max(v)))
    check('main beat, ASAS-SN 2024/25', F(S['asassn', '2024/25'], 'main'), '0.25'); check('main beat, ASAS-SN 2025/26', F(S['asassn', '2025/26'], 'main'), '0.32')
    print('3. Equal strength, timing, cycle')
    for n, a, b, q, e in (('asassn', '2017/18', '2018/19', '2018.2', '0.1'), ('asassn', '2020/21', '2021/22', '2021.27', '0.04'), ('ztf', '2020/21', '2021/22', '2021.17', '0.02')):
        a, b = S[n, a], S[n, b]; d = [F(r, 'side') - F(r, 'main') for r in (a, b)]; g = (d[1] - d[0]) / (F(b, 'mean_year') - F(a, 'mean_year')); t = F(a, 'mean_year') - d[0] / g; x = (t - F(a, 'mean_year')) / (F(b, 'mean_year') - F(a, 'mean_year')); s = math.hypot((1 - x) * math.hypot(F(a, 'main_err'), F(a, 'side_err')), x * math.hypot(F(b, 'main_err'), F(b, 'side_err'))) / abs(g); check(f'{n}: both beats equal', t, q); check('   error', s, e)

    D = [(1440 * abs((F(S['ztf', y], k + '_phase') - F(S['asassn', y], k + '_phase') + .5) % 1 - .5) / f, y, k) for y in YEARS[5:] for k, f in (('main', MAIN), ('side', SIDE)) if min(F(S[n, y], k) for n in ('ztf', 'asassn')) > .1]; check('largest difference in the time of the peaks, minutes (%s, %s beat; %d cases)' % (*max(D)[1:], len(D)), max(D)[0], '17')
    check('cycle, days', 1 / (MAIN - SIDE), '15.0'); check('mirror wave, days', 1 / MIRROR, '0.3365'); check('main beat, hours', 24 / MAIN, '8.26'); check('side beat, hours', 24 / SIDE, '8.46')
    Z = {k: [F(S['ztf', y], k) for y in ('2019/20', '2020/21')] for k in ('mirror', 'mirror_err')}; check('mirror wave, ZTF 2019/20 and 2020/21', sum(Z['mirror']) / 2, '0.035'); ok(all(int(S[n, y]['places_above_mirror']) == 0 for n in ('ztf', 'asassn') for y in ('2019/20', '2020/21')), '   none of 200 other places is as strong, in either survey and season'); ok(all(.03 < F(S[n, y], 'mirror') < .045 for n in ('ztf', 'asassn') for y in ('2019/20', '2020/21')), '   0.03 to 0.04 mag in both')
    print('4. Artificial stars, steady stars, factors')
    T = table('tests'); n = sum(2 * int(r['trials_each']) for r in T); wrong = [(int(r['steady_main_leads_read_wrong']) + int(r['steady_side_leads_read_wrong']), r['survey'], r['season']) for r in T]; check('artificial stars with steady beats', n, '8400'); check('wrong beat leads in', sum(x[0] for x in wrong), '1'); ok(max(wrong)[1:] == ('asassn', '2013/14') and S['asassn', '2013/14']['points'] == '54', f'   in {max(wrong)[1:]}, 54 points')
    Q = table('steady_stars'); big = 0.
    for r in Q: R = load('steady_light', lambda t: season(t) == r['season'], r['gaia_dr3'], r['survey']); w = [(MAIN, 2), (SIDE, 1), (MIRROR, 1), (FAR, 1)]; a = fit(clipped(R, w), w)[0]; big = max(big, a[0], a[1]); BAD.extend([] if abs(a[0] - F(r, 'at_main_period')) < .004 and abs(a[1] - F(r, 'at_side_period')) < .004 else [f'steady star {r}'])
    ok(len(Q) == 42, f'two steady stars, {len(Q)} season fits'); check('   largest swing at either period', big, '0.05')
    f = {r['survey']: r for r in table('factors')}; check('red over green light', F(f['ztf'], 'ratio'), '0.72'); check('V over green light, from the red one (V = g - 0.58 (g - r))', 1 - .58 * (1 - F(f['ztf'], 'ratio')), '0.84')
    print('5. TESS, January 2022'); r = table('tess_fit')[0]; w = [(MAIN, 3), (SIDE, 2), (MIRROR, 1), (FAR, 1)]; R = clipped(load('tess', lambda t: True, floor=.005), w, 3); A = fit(R, w + [(MAIN + SIDE, 1)], 3)[0]
    ok(all(abs(a - F(r, k)) < .004 for a, k in zip(A, ('main', 'side', 'mirror', 'far'))), '%d measurements: main %.3f, side %.3f, mirror %.3f, far side %.3f, sum wave %.4f' % (len(R), *A)); check('side over main', F(r, 'side_over_main'), '0.35')
    for n, q in (('asassn', '0.35'), ('ztf', '0.33')): check(f'{n} 2021/22, side over main', F(S[n, '2021/22'], 'side') / F(S[n, '2021/22'], 'main'), q)
    u = {(x['survey'], x['season']): x for x in table('sum_wave')}['tess', '2021/22']; ok(u['places_above'] == '0' and abs(F(u, 'sum_wave') - A[4]) < .002, f'sum wave {u["sum_wave"]}, none of {u["places"]} other places as strong (95 per cent below {u["elsewhere95"]})'); ok(F(r, 'highest_wave_455_to_470') < .003, f'no wave between 0.455 and 0.470 days above {r["highest_wave_455_to_470"]}')
    print('6. Earlier years, Gaia'); E = {(r['survey'], r['years']): r for r in table('earlier')}
    for key, a, b, h, m, s in ((('catalina', '2005/06 and 2006/07'), 2005.5, 2007.6, 2, '0.37', None), (('catalina', '2008/09'), 2008.58, 2009.58, 1, '0.09', '0.02'), (('catalina', '2012/13'), 2012.58, 2013.58, 1, '0.02', '0.05'), (('gaia_dr4', '2018 to 2019'), 2018, 2020.1, 1, '0.06', '0.16')):
        r = E[key]; R = load(key[0], lambda t: a <= year(t) < b, floor=.02); g = min((sum(x * x * q[2] for x, q in zip(fit(R, [(MAIN + d, h), (SIDE, 1), (MIRROR, 1)])[2], R)), d) for d in ([k * .0001 for k in range(-7, 8)] if key[0] == 'catalina' else [0]))[1]; w = [(MAIN + g, h), (SIDE, 1), (MIRROR, 1)]; A = fit(clipped(R, w), w)[0]
        ok(abs(A[0] - F(r, 'main')) < .008 and abs(A[1] - F(r, 'side')) < .008, f'{key[0]} {key[1]}: main {A[0]:.3f}, side {A[1]:.3f} mag; earlier.csv {r["main"]} ± {r["main_err"]}, {r["side"]} ± {r["side_err"]}'); check('   quoted, main', F(r, 'main'), m)
        if s: check('   quoted, side', F(r, 'side'), s)
        else: ok(F(r, 'side') < .03, '   side beat below 0.03 mag')
    ok(abs(F(E['gaia_dr4', '2018 to 2019'], 'strongest_period') - .35232) < .0003, "Gaia's strongest period in 2018 and 2019: " + E['gaia_dr4', '2018 to 2019']['strongest_period']); ok(max(F(r, 'side') for k, r in E.items() if k[0] == 'catalina') < .06, 'Catalina, side beat below 0.06 mag in every season')
    print('7. Sizes')
    for n, q in (('asassn', '2369'), ('ztf', '1446'), ('catalina', '460'), ('gaia_dr4', '55')): check(f'{n}.csv, rows', len(table(n)), q)
    print('8. Sentences about J083402'); B2 = lambda n, y, k: f'{F(S[n, y], k):.2f}'
    says(f"The second beat had {B2('asassn', '2018/19', 'side')} (ASAS-SN) and {B2('ztf', '2018/19', 'side')} mag (ZTF) against {B2('asassn', '2018/19', 'main')} and {B2('ztf', '2018/19', 'main')} mag in 2018/19, {B2('ztf', '2022/23', 'side')} mag in both (in ASAS-SN within the noise) against {B2('asassn', '2022/23', 'main')} and {B2('ztf', '2022/23', 'main')} mag in 2022/23")
    says(f"in 2018/19 with {B2('asassn', '2018/19', 'side')} against {B2('asassn', '2018/19', 'main')} mag and {B2('ztf', '2018/19', 'side')} against {B2('ztf', '2018/19', 'main')} mag", f"from {B2('asassn', '2017/18', 'main')} against {B2('asassn', '2017/18', 'side')} mag in 2017/18", '4.1 (ASAS-SN) and 2.6 times (ZTF) in J083402 in 2018/19')
    low = [y for y in YEARS if min(F(S['asassn', y], 'main'), F(S['asassn', y], 'side')) < F(S['asassn', y], 'chance95_of_weaker')]; says(f'not stand above the noise of ASAS-SN in {low[0]}, {low[1]} and {low[2]}'); ok(len(low) == 3 and all(F(S['ztf', y], 'side') > F(S['ztf', y], 'chance95_of_weaker') for y in YEARS[7:]), 'second beat within the noise in three seasons of ASAS-SN, in none of ZTF')
    ok(B2('asassn', '2022/23', 'side') == B2('ztf', '2022/23', 'side'), 'side beat in 2022/23 the same in both'); ok(all(F(S[n, y], 'main') > 2 * F(S[n, y], 'side') for n in ('asassn', 'ztf') for y in YEARS[8:]), 'usual beat more than twice as strong since 2021/22'); says('has led again since 2021/22')
    says('It took the lead in 2018.2 ± 0.1 (ASAS-SN alone) and lost it in 2021.27 ± 0.04 (ASAS-SN) and 2021.17 ± 0.02 (ZTF)', '0.37 mag in 2005 to 2007 and 0.02 mag in 2012/13, the second less than 0.06 mag', 'Among 8,400 artificial stars with unchanging beats the wrong one led once', 'at most 0.05 mag at either period', '2,369 ASAS-SN measurements', 'modulated every 15.0 days')
    says(f'| {1 / MAIN:.4f} days | {1 / SIDE:.4f} days | {LED[0]} to {LED[2]} |', f'{24 / MAIN:.2f} hours', 'TESS saw both beats in January 2022', 'until 2018 ASAS-SN'); ok(max(year(float(r['time'])) for r in table('asassn') if ' V' in r['series']) < 2019, 'ASAS-SN in V until 2018'); check('V scale, uncertainty in per cent: 0.84 against 0.72', 100 * (.84 / .72 - 1), '17'); says('uncertain by 17%')
    says(f'{1 / MAIN:.4f} days', f'{1 / SIDE:.4f} days', f'from {LED[0]} to {LED[2]}', f"2018/19: {B2('asassn', '2018/19', 'side')} against {B2('asassn', '2018/19', 'main')} mag (ASAS-SN), {B2('ztf', '2018/19', 'side')} against {B2('ztf', '2018/19', 'main')} mag (ZTF)", f"{B2('ztf', '2022/23', 'side')} mag against {B2('asassn', '2022/23', 'main')} and {B2('ztf', '2022/23', 'main')} mag", 'in 15.0 days')
    ok(min(float(r['time']) for r in table('ztf') if season(float(r['time'])) == '2018/19') < 58500 and ('ztf', '2017/18') not in S, 'no season of ZTF before 2018/19 that could show the takeover')

j194314(); j083402()
E = next((p for p in (os.path.join(H, '..', '..', ID + '.md'), os.path.join(H, ID + '.md')) if os.path.exists(p)), None)
if E:
    print('9. The text of the entry'); _, front, body = open(E, encoding='utf-8').read().split('---', 2); flat = lambda t: re.sub(r'\s+', ' ', t); front, body = flat(front), flat(body)
    for q in dict.fromkeys(QUOTES): ok(q in body or q in front, 'text: ' + q)
    CITED = ('(Sesar et al. 2017, arXiv:1611.08596)', '(Drake et al. 2014)', 'arXiv:1812.05409', 'arXiv:2609.30881', 'arXiv:1504.06215', '607 such stars', "catalogue of 2020", 'cluster M3', 'PS1-3PI J194314.20+014633.2', 'CSS J083402.0+342405', 'PS1-3PI J194314.20+014633.2 (295.8092, +1.7759; the coordinates of this entry)', 'CSS J083402.0+342405 (128.5088, +34.4014)', 'J194314', 'J083402')
    for q in CITED: ok(q in body, 'cited: ' + q)
    claim = re.search(r'claim: "(.*?)" claim_type', front)[1]
    for name, t in (('text', body), ('claim', claim)):
        for q in sorted(QUOTES + list(CITED), key=len, reverse=True): t = t.replace(q, ' ')
        left = re.findall(r'\S*\d\S*', t); ok(not left, f'every number of the {name} is covered {left or ""}')
else: print('9. Text of the entry not found next to this folder: not compared')
print('ALL NUMBERS AGREE' if not BAD else f'{len(BAD)} DIFFER: {BAD}'); sys.exit(bool(BAD))
