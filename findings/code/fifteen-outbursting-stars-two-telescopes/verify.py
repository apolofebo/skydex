"""Recomputes the numbers quoted in the entry from the tables in this folder. Standard library only, a few seconds. Usage: python3 -I -B verify.py
Parts: 0 the table of fifteen stars; 1 KMT-2017-BLG-1653 and CX154 (files ml_*); 2 WZ Sagittae stars and candidates (wz_*); 3 five dwarf novae and J143705.3-415945 (dn_*)."""
import csv, json, math, os, statistics as st, sys, datetime as dt
from datetime import date, datetime

D = os.path.dirname(os.path.abspath(__file__)) + '/'; BAD = []
def num(v):
    try: return float(v)
    except ValueError: return v
def raw(n): return list(csv.DictReader(open(D + n, encoding='utf-8')))
def tab(n): return [{k: num(v) for k, v in r.items()} for r in raw(n)]
def median(x): return st.median(list(x))
def ok(what, value, low, high=None):
    good = value == low if high is None else low <= value <= high; print(('ok   ' if good else 'FAIL ') + what + ':', round(value, 4) if isinstance(value, float) else value, '' if good else f'  expected {low} to {high}'); good or BAD.append(what)
def check(what, got, lo, hi):
    good = lo <= got <= hi; print(('ok   ' if good else 'FAIL ') + f'{what}: {got:.6g}' + ('' if good else f'   expected {lo:.6g} to {hi:.6g}')); good or BAD.append(what)
def near(what, got, want, tol): check(what, got, want - tol, want + tol)


def solve(M):
    n = len(M)
    for a in range(n):
        p = max(range(a, n), key=lambda k: abs(M[k][a])); M[a], M[p] = M[p], M[a]
        for b in range(a + 1, n):
            w = M[b][a] / M[a][a]
            if w: M[b] = [u - w * v for u, v in zip(M[b], M[a])]
    x = [0.] * n
    for a in range(n - 1, -1, -1): x[a] = (M[a][n] - sum(M[a][b] * x[b] for b in range(a + 1, n))) / M[a][a]
    return x


def lsq(cols, y, w):
    """weighted least squares; cols = list of columns, w = 1/error; returns coefficients and chi2"""
    c = [[a * b for a, b in zip(q, w)] for q in cols]; z = [a * b for a, b in zip(y, w)]; n = len(c); M = [[0.] * (n + 1) for _ in range(n)]
    for a in range(n):
        for b in range(a, n): M[a][b] = M[b][a] = sum(map(float.__mul__, c[a], c[b]))
        M[a][n] = sum(map(float.__mul__, c[a], z))
    x = solve(M); zz = sum(v * v for v in z); return x, zz - sum(x[a] * sum(map(float.__mul__, c[a], z)) for a in range(n))


def trend(t, y, w, step):
    """smooth curve: cubic spline with a knot every `step` days, outliers left out; returns curve and mask"""
    n = max(round((t[-1] - t[0]) / step), 1); h = (t[-1] - t[0]) / n; B = [[] for _ in range(n + 3)]
    for v in t:
        u = (v - t[0]) / h; i = min(int(u), n - 1); u -= i; b = ((1 - u) ** 3 / 6, (3 * u ** 3 - 6 * u * u + 4) / 6, (-3 * u ** 3 + 3 * u * u + 3 * u + 1) / 6, u ** 3 / 6)
        for j in range(n + 3): B[j].append(b[j - i] if 0 <= j - i < 4 else 0.)
    keep = [True] * len(t)
    for _ in range(3):
        used = [j for j in range(n + 3) if sum(b for b, k in zip(B[j], keep) if k) > .3]
        x, _c = lsq([B[j] for j in used], y, [a if k else 0. for a, k in zip(w, keep)]); s = [sum(x[i] * B[j][m] for i, j in enumerate(used)) for m in range(len(t))]
        r = [(a - b) * c for a, b, c in zip(y, s, w)]; m = median([abs(v) for v in r]) * 1.4826; keep = [abs(v) < 4.5 * m for v in r]
    return s, keep


def wave(t, r, w, f, nh, t0):
    c = [[1.] * len(t), [v - t0 for v in t]] + [[g(2 * math.pi * f * h * (v - t0)) for v in t] for h in range(1, nh + 1) for g in (math.cos, math.sin)]; return lsq(c, r, w)


def period_minutes(rows, a, b, step, nh, lo, hi):
    """best period (minutes) of a wave with nh harmonics between lo and hi minutes, and the gain in chi2 over no wave, noise scaled to 1"""
    q = [x for x in rows if a < x['btjd'] < b]; t = [x['btjd'] for x in q]; y = [x['flux_e_s'] for x in q]; w = [1 / x['err_e_s'] for x in q]; s, k = trend(t, y, w, step)
    t, r, w, s = zip(*[(a_, b_ - c_, d_, c_) for a_, b_, c_, d_, e_ in zip(t, y, s, w, k) if e_]); t0 = sum(t) / len(t); c0 = lsq([[1.] * len(t), [v - t0 for v in t]], r, w)[1]
    G = [1440 / hi + i * (1440 / lo - 1440 / hi) / 120 for i in range(121)]; ch = [wave(t, r, w, f, nh, t0)[1] for f in G]; i = min(max(ch.index(min(ch)), 1), 119); d = G[1] - G[0]
    f = G[i] + d / 2 * (ch[i - 1] - ch[i + 1]) / (ch[i - 1] - 2 * ch[i] + ch[i + 1]); x, c = wave(t, r, w, f, nh, t0); return 1440 / f, (c0 - c) / c * (len(t) - 4), (t, r, w, s, x, f, t0)


def period_hours(rows, a, b, step, nh, lo, hi):
    """best period (hours) of a wave with nh harmonics between lo and hi hours; also the gain in chi2 over no wave, noise scaled to 1"""
    q = [x for x in rows if a < x['btjd'] < b]; t = [x['btjd'] for x in q]; y = [x['flux_e_s'] for x in q]; w = [1.] * len(q); s, k = trend(t, y, w, step)
    t, r, w, s = zip(*[(a_, b_ - c_, d_, c_) for a_, b_, c_, d_, e_ in zip(t, y, s, w, k) if e_]); t0 = sum(t) / len(t); c0 = lsq([[1.] * len(t), [v - t0 for v in t]], r, w)[1]
    G = [24 / hi + i * (24 / lo - 24 / hi) / 80 for i in range(81)]; ch = [wave(t, r, w, f, nh, t0)[1] for f in G]; i = min(max(ch.index(min(ch)), 1), 79); d = G[1] - G[0]
    f = G[i] + d / 2 * (ch[i - 1] - ch[i + 1]) / (ch[i - 1] - 2 * ch[i] + ch[i + 1]); c = wave(t, r, w, f, nh, t0)[1]; return 24 / f, (c0 - c) / c * (len(t) - 4)


def bins(q, step, least):
    B = {}
    for x in q: B.setdefault(math.floor(x['btjd'] / step), []).append(x)
    return [(sum(x['btjd'] for x in v) / len(v), sum(x['flux_e_s'] for x in v) / len(v)) for _, v in sorted(B.items()) if len(v) >= least]


def part0():
    print('0. The table of fifteen stars against the tables of the three groups')
    F = raw('fifteen_stars.csv'); M = {r['star']: r for r in raw('ml_stars.csv')}; W = {r['star']: r for r in raw('wz_stars.csv')}; N = {r['star']: r for r in raw('dn_stars.csv')}; Q = {**M, **W, **N}
    ok('stars', len(F), 15); ok('the same names as in the tables of the groups', {r['star'] for r in F} == set(Q), True); ok('stars seen in outburst by at least two telescopes', sum(len(r['telescopes'].split(';')) > 1 for r in F), 15)
    T = [r['type'] for r in F]; ok('dwarf novae, SU Ursae Majoris stars among them', sum('dwarf nova' == t or 'SU Ursae' in t for t in T), 5); ok('SU Ursae Majoris stars', sum('SU Ursae' in t for t in T), 3); ok('WZ Sagittae stars and candidates', sum('WZ Sagittae' in t for t in T), 8); ok('of these with a period, called likely', [bool(r['period_1']) for r in F if 'likely WZ' in r['type']], [True] * 4)
    f = lambda s: float(s.strip('>')) if s.strip('>').replace('.', '', 1).isdigit() else s
    for r in F:
        q = Q[r['star']]; rise = q.get('rise_mag') or q.get('amplitude_mag'); P = [q.get(k) or '' for k in (('superhump_1_h', 'superhump_1_err_h', 'superhump_2_h', 'superhump_2_err_h') if r['star'] in N else ('period_min', 'period_err_min', 'later_period_min', 'later_period_err_min'))]
        if r['star'] == 'AT 2019box': P[2:] = '', ''        # its later wave is only a hint and not quoted
        same = abs(float(r['ra_deg']) - float(q['ra_deg'])) < 1.1e-5 and abs(float(r['dec_deg']) - float(q['dec_deg'])) < 1.1e-5 and f(r['rise_mag']) == f(rise) and [num(x) for x in P] == [num(r[k]) for k in ('period_1', 'period_1_err', 'period_2', 'period_2_err')]
        when = q.get('start_utc') or q.get('top_utc_date'); same &= when is None or when[:10] in r['outburst_utc']; same &= 'type_confidence' not in q or set(q['type_confidence'].split(' to ')) == set(r['grade_of_type'].split(' to ')); ok(f"{r['star']}: position, date, rise, period and grade as in the table of its group", bool(same), True)


def part1():
    print('\n1. KMT-2017-BLG-1653 and CX154'); R = raw; med = median; day = lambda h: (dt.datetime(2000, 1, 1, 12) + dt.timedelta(days=h - 1545)).strftime('%Y-%m-%d')      # h = JD - 2450000
    # KMT-2017-BLG-1653, outburst 1: OGLE-II
    o = [(float(r['hjd_minus_2450000']), float(r['difference_flux']), float(r['i_mag_with_reference_star'])) for r in R('ml_kmt1653_ogle2.csv')]
    q = [r for r in o if r[0] < 1060 or r[0] > 1200]; b, top = med(r[1] for r in q), max(o, key=lambda r: r[1])
    up = [r[0] for r in o if 1060 < r[0] < 1140 and r[1] - b > .1 * (top[1] - b)]
    ok('1998: first night above a tenth of the top', day(up[0]), '1998-09-21'); ok('1998: last such night', day(up[-1]), '1998-11-03'); ok('1998: length in days', up[-1] - up[0], 42, 44)
    ok('1998: extra light at the top, I', -2.5 * math.log10(10 ** (-.4 * top[2]) - 10 ** (-.4 * med(r[2] for r in q))), 17.25, 17.35)

    # outbursts 2 and 3: VVV, star and three neighbours
    v = R('ml_kmt1653_vvv_ks.csv'); K = {n: [(float(r['mjd']), float(r['ks_mag'])) for r in v if r['object'] == n] for n in ('star', 'neighbour1', 'neighbour2', 'neighbour3')}
    quiet = {n: med(m for t, m in K[n] if 55990 < t < 56105 or 56360 < t < 56870 or t > 57000) for n in K}
    at = lambda n, a, z: med(m for t, m in K[n] if a < t < z)
    ok('VVV: quiet Ks', quiet['star'], 16.47, 16.49); ok('2012: Ks near the top', at('star', 56134, 56160), 15.89, 15.91)
    nights = {}
    for t, m in K['star']: nights.setdefault(int(t), []).append(m)
    br = [t for t, m in nights.items() if 56105 < t < 56200 and med(m) < 16.25]; ok('2012: days between first and last night brighter than Ks 16.25 (about 50)', max(br) - min(br), 45, 55); print('     from', day(min(br) - 49999.5), 'to', day(max(br) - 49999.5))
    ok('2014, 1 September: Ks', at('star', 56895, 56905), 16.13, 16.15); ok('2014, 9 October: Ks', at('star', 56935, 56945), 15.81, 15.83)
    for t in (56901, 56939): print('     night near MJD', t, day(t - 49999.5))
    ok('largest change of a neighbour, 2012 and 2014', max(abs(at(n, a, z) - quiet[n]) for n in K if n != 'star' for a, z in ((56134, 56160), (56895, 56905), (56935, 56945))), 0, .205)

    # outburst 4: KMTNet and Gaia; outburst 5: KMTNet
    def kmt(f, s): return [(float(r['hjd_minus_2450000']), float(r['difference_flux']), float(r['i_mag_median'] or 'nan')) for r in R(f) if r['telescope_field'] == s]
    def course(w, cut):
        q = [r for r in w if r[0] < cut]; b = med(r[1] for r in q); p = max(w, key=lambda r: r[1]); up = [r[0] for r in w if r[0] > cut and r[1] - b > .1 * (p[1] - b)]
        return med(r[2] for r in q if r[2] == r[2]), p, up
    c = course(kmt('ml_kmt1653_kmtnet_2017.csv', 'C01'), 7930); s = course(kmt('ml_kmt1653_kmtnet_2017.csv', 'S01'), 7930)
    ok('2017: quiet I (Chile)', c[0], 19.45, 19.55); ok('2017: top I (South Africa)', s[1][2], 16.55, 16.65); ok('2017: rise in magnitudes', s[0] - s[1][2], 2.85, 2.95)
    ok('2017: first night above a tenth of the top', day(c[2][0]), '2017-07-24'); ok('2017: last such night', day(c[2][-1]), '2017-09-12'); ok('2017: length in days', c[2][-1] - c[2][0], 40, 60)
    g = [(day(float(r['jd_tcb_minus_2450000'])), float(r['g_mag'])) for r in R('ml_kmt1653_gaia_dr4.csv')]
    ok('Gaia: quiet G, February 2017', g[0][1], 20.0, 20.05); ok('Gaia: dates on the way up', sorted({d for d, m in g if '2017-08' in d}), ['2017-08-06', '2017-08-16']); ok('Gaia: brightest G', min(m for d, m in g), 18.25, 18.35)
    w = kmt('ml_kmt1653_kmtnet_2021.csv', 'C01'); ok('2021: last night', day(w[-1][0]), '2021-10-24'); ok('2021: I on that night', w[-1][2], 17.45, 17.55); ok('2021: brightest night is the last', max(w, key=lambda r: r[1])[0], w[-1][0])
    t = [6146, 6920, 7984, 9512]; ok('years between outbursts, smallest', (t[1] - t[0]) / 365.25, 2, 2.5); ok('years between outbursts, largest', (t[3] - t[2]) / 365.25, 3.8, 4.4)

    # CX154
    o = [(float(r['hjd_minus_2450000']), float(r['i_mag'])) for r in R('ml_cx154_ogle.csv')]; q = [m for t, m in o if t < 8680]; p = min(o, key=lambda r: r[1])
    ok('CX154: first OGLE night', day(o[0][0])[:4], '2016'); ok('CX154: quiet I', med(q), 20.065, 20.075); ok('CX154: top I', p[1], 16.315, 16.325); ok('CX154: date of the top', day(p[0]), '2019-09-16')
    h = [m for t, m in o if 8704 < t < 8724.2]; ok('CX154: I during the halt', med(h), 17.6, 17.8); ok('CX154: change during the halt', max(h) - min(h), 0, .35); ok('CX154: length of the halt', max(t for t, m in o if 8704 < t < 8724.2) - min(t for t, m in o if t > 8704), 18, 22)
    ok('CX154: first night brighter than I 19.5', day(min(t for t, m in o if t > 8680 and m < 19.5)), '2019-07-25')
    for f in ('C14', 'S14', 'A14'):
        k = course(kmt('ml_cx154_kmtnet_2019.csv', f), 8670); ok('CX154: date of the top, KMTNet ' + f, day(k[1][0]), '2019-09-15', '2019-09-16'); a = kmt('ml_cx154_kmtnet_2019.csv', f)
        half = lambda x, y: med(r[2] for r in a if x < r[0] < y and r[2] == r[2]); ok('CX154: brightening during the halt and after it, KMTNet ' + f, half(8706, 8712) - half(8716, 8722) < .3 < half(8716, 8722) - half(8738, 8744), True); ok('CX154: fading at the end, KMTNet ' + f, a[-1][2] - k[1][2], 1, 1.6)
    x = [r for r in R('ml_cx154_swift.csv') if r['start_ut'] < '2020']; n = sum(int(r['counts_within_47arcsec']) for r in x); back = sum(int(r['counts_60_to_300arcsec']) for r in x) * 47 ** 2 / (300 ** 2 - 60 ** 2)
    ok('Swift: visits', len(x), 6); ok('Swift: seconds', sum(int(r['exposure_s']) for r in x), 689); ok('Swift: photons', n, 3); ok('Swift: background expected (about 1)', back, .5, 1.4)

    # lens fits: the best curves of lens_test.json against the measurements
    L = json.load(open(D + 'ml_lens_test.json')); a, z = L['KMT-2017-BLG-1653, 2017'], L['CX154, 2019']
    A = lambda u: (u * u + 2) / (u * math.sqrt(u * u + 4))
    def misfit(series, f, quiet, event):
        out = []
        for w, cap in series:
            q = [r[1] for r in w if quiet[0] < r[0] < quiet[1]]; b = med(q); y = [(t, A(math.hypot(f['u0'], (t - f['t0']) / f['tE_days'])) - 1, v - b, e) for t, v, e in w]
            s = max(1, 1.4826 * med(abs(v / e) for t, m, v, e in y if quiet[0] < t < quiet[1])); y = [(t, m, v, math.hypot(e * s, .02 * max(v, 0))) for t, m, v, e in y]
            W = sum(e ** -2 for t, m, v, e in y); M, V = sum(m / e ** 2 for t, m, v, e in y) / W, sum(v / e ** 2 for t, m, v, e in y) / W
            k = min(cap, sum((m - M) * (v - V) / e ** 2 for t, m, v, e in y) / sum((m - M) ** 2 / e ** 2 for t, m, v, e in y)); c = V - k * M
            i = [r for r in y if event[0] < r[0] < event[1]]; g = max(r[2] for r in i); out += [abs(2.5 * math.log10(v / max(k * m + c, 1))) for t, m, v, e in i if v > .1 * g]
        return med(out)
    def series(f, fields, quiet):
        o = []
        for n in fields:
            r = [x for x in R(f) if x['telescope_field'] == n]; m = med(float(x['i_mag_median']) for x in r if x['i_mag_median'] and quiet[0] < float(x['hjd_minus_2450000']) < quiet[1])
            o.append(([(float(x['hjd_minus_2450000']), float(x['difference_flux']), float(x['error'])) for x in r], 1.2 * 10 ** (.4 * (28 - m))))
        return o
    ok('2017: typical misfit of the best single lens', misfit(series('ml_kmt1653_kmtnet_2017.csv', ('C01', 'C42', 'S01', 'S42'), (7800, 7930)), a, (7800, 7930), (7940, 8020)), .235, .245)
    g = [(float(r['hjd_minus_2450000']), 10 ** (.4 * (28 - float(r['i_mag']))), float(r['error'])) for r in R('ml_cx154_ogle.csv') if float(r['hjd_minus_2450000']) > 8500]
    gm = med(-2.5 * math.log10(r[1]) + 28 for r in g if r[0] < 8670)
    ok('CX154: typical misfit of the best single lens', misfit(series('ml_cx154_kmtnet_2019.csv', ('C14', 'S14', 'A14'), (8500, 8670)) + [([(t, f, f * e * .921) for t, f, e in g], 1.2 * 10 ** (.4 * (28 - gm)))], z, (8500, 8670), (8685, 8780)), .285, .295)
    ok('2017: scatter from night to night (fit file)', a['night_to_night_scatter_mag'], .075, .085); ok('2017: misfit over scatter, about three', a['median_misfit_mag'] / a['night_to_night_scatter_mag'], 2.7, 3.4); ok('CX154: scatter from night to night (fit file)', z['night_to_night_scatter_mag'], .045, .055)
    q = json.load(open(D + 'results.json', encoding='utf-8'))['microlensing_lists']; ok('entries of microlensing lists compared (results.json)', q['entries_of_microlensing_lists_compared'], 64504)
    g = q['kmt1653_new_light_minus_gaia_dr4_position_mas']; ok('1998, 2012 and 2014: largest distance of the light from the Gaia star in arcsec (results.json)', max([q['kmt1653_ogle2_offset_after_local_correction_arcsec']['value']] + [math.hypot(g[k]['east'][0], g[k]['north'][0]) / 1000 for k in g if k[0] == '2']), 0, .2)


def part2():
    print('\n2. WZ Sagittae stars and candidates')
    S = {r['star']: r for r in tab('wz_stars.csv')}; atl = tab('wz_atlas_nights.csv')
    T = {'J200349.9-713648': 'wz_tess_j200349.csv', 'AT 2019rj': 'wz_tess_at2019rj.csv', 'AT 2025hop': 'wz_tess_at2025hop.csv', 'AT 2019box': 'wz_tess_at2019box.csv', 'J180613.2-680513': 'wz_tess_j180613.csv', 'AT 2019sbx': 'wz_tess_at2019sbx.csv', 'J054133.0+345246': 'wz_tess_j054133.csv'}; T = {k: tab(v) for k, v in T.items()}

    print('   2.1 Start (first of two points in a row above 3 times the quiet scatter), top, amplitude')
    for n, (a, b, k) in {'J200349.9-713648': (4198.4, 4201.7, 9), 'AT 2019rj': (1481, 1484.2, 1), 'AT 2025hop': (3778, 3779.6, 6), 'AT 2019box': (1544.3, 1546.1, 1), 'J180613.2-680513': (3843.9, 3845.7, 1), 'AT 2019sbx': (1753, 1756.4, 1), 'J054133.0+345246': (2541, 2546.3, 3)}.items():
        q = [x for x in T[n] if x['btjd'] > a]; q = [x for x in q if x['btjd'] <= S[n]['top_btjd'] + .5]
        if n[0] == 'J' and k > 1: q = [x for x in q if x['sky_e_s_px'] < 4000]
        m = len(q) // k * k; t = [sum(x['btjd'] for x in q[i:i + k]) / k for i in range(0, m, k)]; y = [sum(x['flux_e_s'] for x in q[i:i + k]) / k for i in range(0, m, k)]
        pre = [v for u, v in zip(t, y) if u < b]; z = median(pre); s = 1.4826 * median([abs(v - z) for v in pre]); s = max(s, (sum((v - z) ** 2 for v in pre) / len(pre)) ** .5 if n in ('AT 2019sbx', 'J180613.2-680513') else 0)
        i = next(i for i in range(len(t) - 1) if t[i] > b and y[i] - z > 3 * s and y[i + 1] - z > 3 * s); near(f'{n}: start, BTJD (noise {s:.2f} e-/s)', t[i], S[n]['start_btjd'], .03)
        h = .1; f = max(median([v for u, v in zip(t, y) if abs(u - c) <= h] or [0]) for c in t if c > b) - z; near(f'{n}: magnitude at the top', 20.44 - 2.5 * math.log10(f), S[n]['top_tess_mag'], .15)
    for n, r in S.items():
        if isinstance(r['quiet_mag_ab'], float): near(f'{n}: amplitude, {r["quiet_filter"]} against the top (TESS magnitude + 0.36 = AB)', r['quiet_mag_ab'] - r['top_tess_mag'] - .36, r['amplitude_mag'], .06)

    print('   2.2 Periods in TESS (minutes)')
    W = {}
    for n, a, b, step, nh, lo, hi, want, tol in (('J200349.9-713648', 4202.95, 4205.09, .45, 2, 78, 88, 83.04, .12), ('AT 2019rj', 1484.95, 1490.1, .35, 1, 77, 83, 79.73, .06), ('AT 2025hop', 3780.45, 3782.6, .35, 2, 75, 85, 79.60, .12), ('AT 2019box', 1546.75, 1555.6, .35, 1, 79, 87, 82.65, .06),
                                                  ('AT 2025hop', 3788.4, 3796.1, .8, 2, 79.6, 82.6, 80.95, .35), ('AT 2019box', 1557, 1568.5, .8, 1, 82.9, 86, 84.0, .3)):
        p, g, u = period_minutes(T[n], a, b, step, nh, lo, hi); near(f'{n}, BTJD {a} to {b} (gain in chi2 {g:.0f})', p, want, tol); W.setdefault(n, (p, u))

    print('   2.3 The wave of AT 2019rj in ATLAS: the TESS wave at the times of 12 ATLAS images, only the level of each night free')
    im = tab('wz_atlas_images_with_tess.csv')
    def predict(n, nights, f0, no=False):
        tot = 0
        for (a, b), (c, d) in nights:
            q = [x for x in T[n] if nights[0][1][0] - .3 < x['btjd'] < nights[-1][1][1] + 1.5]; t = [x['btjd'] for x in q]; y = [x['flux_e_s'] for x in q]; s, k = trend(t, y, [1 / x['err_e_s'] for x in q], .35)
            A = [x for x in im if x['star'] == n and a < x['btjd'] < b]; at = [x['btjd'] for x in A]; tm = sum(at) / len(at); P = [(u, v / w, w) for u, v, w, z in zip(t, y, s, k) if z and c < u < d]; dt = .0208337; w = [z for _, _, z in P]; best = (1e99,)
            for i in range(31):
                f = f0 - .3 + .02 * i; co, ch = lsq([[1.] * len(P), [u - tm for u, _, _ in P]] + [[g(2 * math.pi * f * h * (u - tm)) * math.sin(math.pi * f * h * dt) / (math.pi * f * h * dt) for u, _, _ in P] for h in (1, 2) for g in (math.cos, math.sin)], [v for _, v, _ in P], w)
                if ch < best[0]: best = (ch, f, co)
            _, f, co = best; tr = [min(P, key=lambda p: abs(p[0] - u))[2] for u in at]
            m = [z * (1 + (0 if no else sum(co[2 * h] * math.cos(2 * math.pi * f * h * (u - tm)) + co[2 * h + 1] * math.sin(2 * math.pi * f * h * (u - tm)) for h in (1, 2)))) for u, z in zip(at, tr)]
            F = [x['flux_uJy'] for x in A]; e = [math.hypot(x['err_uJy'], .012 * x['flux_uJy']) for x in A]; l = sum(f_ * p / q ** 2 for f_, p, q in zip(F, m, e)) / sum(p * p / q ** 2 for p, q in zip(m, e)); tot += sum(((f_ - l * p) / q) ** 2 for f_, p, q in zip(F, m, e))
        return tot
    R = [((1485.90, 1486.0), (1485.15, 1486.75)), ((1487.9, 1488.0), (1487.1, 1488.8))]; X = [((1547.9, 1548.0), (1547.1, 1548.8)), ((1551.9, 1552.0), (1550.9, 1553.))]; fs = 48.0
    V = {k: predict('AT 2019rj', R, f) for k, f in (('79.7', 18.06), ('48.1', fs - 18.06))}; V['none'] = predict('AT 2019rj', R, 18.06, True); print('     chi2 for 10 degrees of freedom:', {k: round(v, 1) for k, v in V.items()})
    check('AT 2019rj: the 79.7-minute wave fits', V['79.7'], 0, 25); check('AT 2019rj: 48.1 minutes fits worse by', V['48.1'] - V['79.7'], 40, 200); check('AT 2019rj: no wave at all fits worse by', V['none'] - V['79.7'], 9, 40)
    V = {k: predict('AT 2019box', X, f) for k, f in (('82.7', 17.42), ('47.1', fs - 17.42))}; V['none'] = predict('AT 2019box', X, 17.42, True); print('     AT 2019box, chi2 for 10 degrees of freedom:', {k: round(v, 1) for k, v in V.items()}); check('AT 2019box: 47.1 minutes fits worse by', V['47.1'] - V['82.7'], 3, 30)

    print('   2.4 How long before the report TESS saw the start (days)')
    iso = lambda s: datetime.fromisoformat(s)
    for n, r in S.items():
        if r['discovery_utc']: near(f'{n}: reported by {r["found_by"]} after the start', (iso(r['discovery_utc']) - iso(r['start_utc'])).total_seconds() / 86400, r['lead_days'], .06)
    z = min(x['mjd_utc'] for x in tab('wz_ztf_alerts.csv') if x['star'] == 'AT 2019sbx'); near('AT 2019sbx: first ZTF alert after the start', z - (iso(S['AT 2019sbx']['start_utc']) - datetime(1858, 11, 17)).total_seconds() / 86400, .8, .05)

    print('   2.5 J200349.9-713648 after TESS, in ATLAS')
    A = {round(x['btjd'] - S['J200349.9-713648']['top_btjd']): x for x in atl if x['star'][:5] == 'J2003' and x['filter'] == 'o'}
    for d, m in ((13, 15.92), (25, 16.80), (28, 18.84), (31, 19.35), (34, 17.34), (38, 19.36), (40, 17.16), (43, 18.76), (45, 18.01), (51, 18.56), (54, 17.22), (72, 18.47)): near(f'day {d}, o', A[d]['mag_ab'], m, .011)
    for a, t, b in ((31, 34, 38), (38, 40, 43), (43, 45, 51), (51, 54, 63)): p = max(A[a]['flux_uJy'], A[b]['flux_uJy']); e = max(A[a]['err_uJy'], A[b]['err_uJy']); check(f'rebrightening on day {t}: height over both neighbours, in units of its error', (A[t]['flux_uJy'] - p) / math.hypot(A[t]['err_uJy'], e), 4, 60)
    check('day 75: not seen, limit', A[75]['limit_3sigma_mag'], 19.5, 19.7)

    print('   2.6 The other outbursts in ATLAS')
    def mag(star, t): return min((x for x in atl if x['star'] == star), key=lambda x: abs(x['btjd'] - t))
    for s, t, m in (('J180613.2-680513', 3845.93, 18.42), ('J180613.2-680513', 3856.72, 17.44), ('J180613.2-680513', 3866.48, 18.83), ('J054133.0+345246', 2559.0, 17.33), ('J054133.0+345246', 2561.98, 17.63), ('J054133.0+345246', 2562.97, 18.71), ('AT 2019rj', 1511.88, 19.23), ('AT 2019box', 1547.95, 16.52)): near(f'{s}, BTJD {t}', mag(s, t)['mag_ab'], m, .011)
    a, b = mag('J054133.0+345246', 2561.98), mag('J054133.0+345246', 2562.97); near('J054133.0+345246: drop from 13 to 14 December 2021 (mag)', b['mag_ab'] - a['mag_ab'], 1.1, .05)
    for n, lo, hi in (('J200349.9-713648', 13, 95), ('J054133.0+345246', 12, 16)): v = [x['btjd'] - S[n]['top_btjd'] for x in atl if x['star'] == n and isinstance(x['mag_ab'], float) and x['btjd'] - S[n]['top_btjd'] < 100]; near(f'{n}: first day with a detection in ATLAS', min(v), lo, .6); near('   last such day of the first 100', max(v), hi, .6)


def part3():
    print('\n3. Five dwarf novae and J143705.3-415945')
    S = {s['star']: s for s in tab('dn_stars.csv')}; ab = lambda f: 20.80 - 2.5 * math.log10(f); FILE = lambda n: 'dn_tess_' + n[:7].lower() + '.csv'
    # 1. top, rise and length of every outburst in TESS (magnitudes AB)
    EV = {'J143705.3-415945': [(11, 1602, 1611, 18.0, None)], 'J023100.5-791320': [(13, 1674, 1680, 18.2, 3.4), (68, 3160, 3167, 18.4, 2.8), (94, 3858.5, 3874, 18.0, 12.4)], 'J054712.5-522121': [(6, 1471, 1488, 16.35, 12.5)],
          'J063440.4-481213': [(6, 1481, 1487, 17.4, 2.8), (34, 2249, 2254, 17.4, 2.9), (87, 3675, 3692, 16.8, 12.8)], 'J045733.6-360218': [(106, 4256, 4261, 17.8, 2.4)], 'J034712.2-825447': [(1, 1344, 1349.5, 17.8, 2.9), (39, 2379.5, 2389, 17.65, 7.0), (95, 3883.5, 3893, 17.6, 6.6)]}
    T = {n: tab(FILE(n)) for n in S}
    for n, L in EV.items():
        for sec, a, b, top, days in L:
            q = [x for x in T[n] if x['sector'] == sec and a < x['btjd'] < b]; B = bins(q, .25, 4); t, f = max(B, key=lambda v: v[1]); near(f'{n}, sector {sec}: top (AB)', ab(f), top, .06)
            if days: X = [v[0] for v in bins(q, .125, 2) if v[1] > .1 * f]; near('   days above a tenth of the top', X[-1] - X[0], days, .3)
            if sec == S[n]['tess_sector']:
                near('   time of the top, BTJD', t, S[n]['top_btjd'], .02); near('   TESS magnitude of the top', ab(f) - .36, S[n]['top_tess_mag'], .02); i = S[n]['quiet_i_mag_ab']; near('   rise (quiet i minus top)', (float(i[1:]) if isinstance(i, str) else i) - ab(f), float(str(S[n]['rise_mag']).strip('>')), .07)
    near('J143705.3-415945: rise from the r limit 24.8', 24.8 - ab(max(v[1] for v in bins([x for x in T['J143705.3-415945'] if 1602 < x['btjd'] < 1611], .25, 4))), 6.7, .08)
    # 2. superhumps
    for n, sec, a, b, nh, lo, hi, P, tol in (('J023100.5-791320', 94, 3862.4, 3864.6, 2, 2.2, 2.6, 2.399, .006), ('J023100.5-791320', 94, 3864.6, 3867.9, 2, 2.2, 2.6, 2.330, .004), ('J054712.5-522121', 6, 1473.2, 1474.2, 1, 1.55, 1.75, 1.679, .012), ('J054712.5-522121', 6, 1473.6, 1477.0, 1, 1.58, 1.70, 1.6347, .0010),
                                              ('J054712.5-522121', 6, 1478.0, 1482.7, 1, 1.58, 1.70, 1.6285, .0012), ('J063440.4-481213', 87, 3678.3, 3680.6, 2, 1.70, 1.82, 1.7565, .0020), ('J063440.4-481213', 87, 3680.6, 3687.2, 2, 1.72, 1.78, 1.7495, .0008)):
        p, g = period_hours([x for x in T[n] if x['sector'] == sec], a, b, .5, nh, lo, hi); near(f'{n}, BTJD {a} to {b}: period in hours', p, P, tol); check('   gain in chi-squared', g, 20, 1e4)
    for p, m in ((1.679, 42.7), (1.6347, 43.2)): near(f'J054712.5-522121: {p} hours read the other way, minutes', 1440 / (48.008 - 24 / p), m, .05)
    # 3. ATLAS
    A = tab('dn_atlas_nights.csv'); N = {n: sorted((x for x in A if x['star'] == n), key=lambda x: x['btjd']) for n in S}; night = lambda n, t: min(N[n], key=lambda x: abs(x['btjd'] - t))
    for n, t, m in (('J143705.3-415945', 1605.996, 18.58), ('J143705.3-415945', 1609.94, 19.38), ('J143705.3-415945', 1611.91, 19.47), ('J143705.3-415945', 1617.90, 19.69), ('J023100.5-791320', 3860.82, 17.80), ('J023100.5-791320', 3864.89, 17.97), ('J023100.5-791320', 3866.68, 18.07), ('J023100.5-791320', 3868.82, 18.52), ('J034712.2-825447', 3886.63, 17.49), ('J034712.2-825447', 3890.65, 18.81)): near(f'{n}: ATLAS magnitude at BTJD {t}', night(n, t)['mag_ab'], m, .02)
    def mean(n, a, b, f): q = [x for x in N[n] if a < x['btjd'] < b and x['filter'] == f]; w = [x['err_uJy'] ** -2 for x in q]; return sum(x['flux_uJy'] * v for x, v in zip(q, w)) / sum(w), sum(w) ** -.5
    f, e = mean('J143705.3-415945', 1625, 1632.5, 'o'); near('J143705.3-415945: o magnitude, 22 to 28 May 2019', 23.9 - 2.5 * math.log10(f), 20.6, .1); near('   sigma', f / e, 3.4, .2); near('   days from the top to the middle of that week', 1628.8 - 1603.88, 25, .3)
    f, e = mean('J143705.3-415945', 1611, 1620.5, 'o'); near('   o magnitude, 8 to 16 May 2019', 23.9 - 2.5 * math.log10(f), 19.6, .05); near('   sigma', f / e, 5.8, .1)
    n = 'J034712.2-825447'; G = []
    for x in N[n]:
        if x['flux_uJy'] > 5 * x['err_uJy']:
            if G and x['btjd'] - G[-1][-1]['btjd'] < 14: G[-1].append(x)
            else: G.append([x])
    near('J034712.2-825447: outbursts above 5 sigma in ATLAS', len(G), 16, 0); g0 = [g[0]['btjd'] for g in G]; I = [b - a for a, b in zip(g0, g0[1:])]; J = [v for v in I if v < 200]
    near('   shortest interval, days', min(I), 86, .6); near('   longest but one', sorted(I)[-2], 135, .6); near('   the longest, with a hole of 14 days in the data where one was due', max(I), 206, .6); near('   mean without it', sum(J) / len(J), 111, .6); near('   intervals within two weeks of the mean, of 14', sum(abs(v - sum(J) / len(J)) <= 14 for v in J), 9, 0); near('   next one, BTJD (25 February 2027 = 4461.5)', g0[-1] + sum(J) / len(J), 4461.5, 3)
    n = 'J023100.5-791320'; G = []
    for x in N[n]:
        if x['flux_uJy'] > 4.5 * x['err_uJy']:
            if G and x['btjd'] - G[-1][-1]['btjd'] < 20: G[-1].append(x)
            else: G.append([x])
    near('J023100.5-791320: outbursts in ATLAS', len(G), 6, 0); near('   of these seen over at least 8 days', sum(g[-1]['btjd'] - g[0]['btjd'] > 7.9 for g in G), 4, 0); h = [g[0]['btjd'] for g in G if g[-1]['btjd'] - g[0]['btjd'] > 7.9]; I = [b - a for a, b in zip(h, h[1:])]; near('   shortest interval between these, days', min(I), 481, 1); near('   longest', max(I), 536, 1)
    q = [x['flux_e_s'] for x in T['J143705.3-415945'] if abs(x['btjd'] - 1605.996) < .25]; near('J143705.3-415945: ATLAS c minus TESS (AB) two days after the top', 18.58 - ab(sum(q) / len(q)), -.2, .15)
    near('J023100.5-791320: drop of the superhump period, percent', 100 * (1 - 2.330 / 2.399), 2.9, .05)
    # 4. Gaia, DECam, NEOWISE, ASAS-SN
    Y = tab('dn_gaia_dr4_brightness.csv'); q = [x['g_mag'] for x in Y if x['star'] == 'J054712.5-522121' and 1471 < x['btjd'] < 1485]; near('J054712.5-522121: Gaia measurements inside the TESS outburst', len(q), 2, 0); near('   G', sum(q) / 2, 16.315, .01); q = [x['g_mag'] for x in Y if x['star'] == 'J054712.5-522121' and x['g_mag'] < 17]; near('   bright on this many dates, two of them in December 2018', len(q), 4, 0)
    q = [x['g_mag'] for x in Y if x['star'] == 'J045733.6-360218' and 1850 < x['btjd'] < 1854]; near('J045733.6-360218: Gaia G, 3 January 2020', sum(q) / len(q), 16.336, .01)
    W = [x for x in tab('dn_neowise_j054712.csv') if 809.8 < x['btjd'] < 812 and isinstance(x['w1_snr'], float) and x['w1_snr'] > 3.9]; check('J054712.5-522121: NEOWISE detections, 25 to 27 February 2017', len(W), 12, 17); near('   median W1 (Vega)', median([x['w1_mag_vega'] for x in W]), 15.7, .1)
    Z = [x for x in tab('dn_decam.csv') if x['star'] == 'J063440.4-481213']; g21 = [x for x in Z if x['filter'] == 'g' and x['btjd'] < 2300][0]['mag_ab']; near('J063440.4-481213: DECam g on 5 February 2021', g21, 17.02, .005); near('   fainter three days before, in i', [x for x in Z if x['filter'] == 'i' and x['btjd'] < 2300][0]['mag_ab'] - 17.49, 3.5, .02)
    z = [x for x in Z if x['filter'] == 'z' and x['btjd'] > 3680]; near('   z images on 8 January 2025', len(z), 10, 0); near('   minutes covered', (z[-1]['btjd'] - z[0]['btjd']) * 1440, 28, .7)
    q = [x for x in T['J063440.4-481213'] if 3681 < x['btjd'] < 3687]; om = 2 * math.pi * 24 / 1.7495; base = lambda t: [1., t - 3683.5, (t - 3683.5) ** 2, (t - 3683.5) ** 3] + [g(om * k * (t - 3683.5)) for k in (1, 2) for g in (math.cos, math.sin)]; c, _ = lsq([list(v) for v in zip(*[base(x['btjd']) for x in q])], [x['flux_e_s'] for x in q], [1.] * len(q))
    mod = [-2.5 * math.log10(sum(a * b for a, b in zip(c, base(x['btjd'])))) for x in z]; w = [1 / (x['mag_err'] ** 2 + .004 ** 2) for x in z]
    def chi(r): m = sum(a * b for a, b in zip(r, w)) / sum(w); return sum(b * (a - m) ** 2 for a, b in zip(r, w))
    check('   chi-squared of DECam against the TESS superhump, 10 points', chi([x['mag_ab'] - m for x, m in zip(z, mod)]), 5, 30); check('   against steady light', chi([x['mag_ab'] for x in z]), 120, 220)
    P = tab('dn_asassn_nights_j045733.csv'); near('J045733.6-360218: ASAS-SN nights', len(P), 2376, 0); r = min(P, key=lambda x: abs(x['bjd'] - 2458852.65)); near('   extra light 7 hours after Gaia, mJy', r['extra_mJy'], 1.0, .03); near('   as g magnitude', 16.4 - 2.5 * math.log10(r['extra_mJy']), 16.4, .03)
    start = ['2018-04-13', '2019-02-02', '2020-01-04', '2020-09-17', '2021-07-07', '2022-03-07', '2022-11-11', '2023-09-18', '2024-05-08', '2025-01-09', '2025-08-28']
    d = [date.fromisoformat(x) for x in start]; I = [(b - a).days for a, b in zip(d, d[1:])]; near('   long outbursts: shortest interval, days', min(I), 231, 1); near('   longest', max(I), 336, 1); near('   mean', sum(I) / len(I), 269, 1)
    for x in d: j = x.toordinal() + 1721424.5; q = [v for v in P if j - .6 <= v['bjd'] <= j + 14 and v['extra_mJy'] > 4 * v['err_mJy']]; check(f'   {x}: nights above 4 sigma in the next 14 days', len(q), 2, 14)
    g = json.load(open(D + 'results.json', encoding='utf-8'))['dwarf_novae']['not_recomputed_here']['J045733.6-360218']; f_, b_ = g['gaia_dr4']['faint_star'], g['gaia_dr4']['sun_like_star_4824608025695037824']; dx, dy = f_['pm_ra'][0] - b_['pm_ra'][0], f_['pm_dec'][0] - b_['pm_dec'][0]
    sx, sy = math.hypot(f_['pm_ra'][1], b_['pm_ra'][1]), math.hypot(f_['pm_dec'][1], b_['pm_dec'][1]); rho = f_['correlation'] * f_['pm_ra'][1] * f_['pm_dec'][1] / sx / sy; c2 = ((dx / sx) ** 2 + (dy / sy) ** 2 - 2 * rho * dx / sx * dy / sy) / (1 - rho ** 2)
    near('   motions differ by, mas per year', math.hypot(dx, dy), .53, .01); near('   chi-squared for 2 numbers (1.8 sigma)', c2, 5.1, .15); near('   distance on the sky, au', g['gaia_dr4']['separation_arcsec'] * g['distance_of_the_sun_like_star_pc'][0], 5930, 15)


for part in (part0, part1, part2, part3): part()
print('\nPROBLEM: ' + '; '.join(BAD) if BAD else '\nALL QUOTED NUMBERS REPRODUCED'); sys.exit(bool(BAD))
