"""Recomputes the quoted numbers from the tables here. Standard library only, about 20 seconds.  python3 verify.py"""
import csv, math, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
bad = []
def check(name, value, lo, hi, unit=''):
    ok = lo <= value <= hi; print(f"{'ok  ' if ok else 'FAIL'} {name}: {value:.6g} {unit} (expected {lo:g} to {hi:g})"); bad.append(name) if not ok else None
P, E = 0.1214548, 2799.9995                            # days; mid-eclipse, BJD(TDB) minus 2457000
check('orbit in hours', 24 * P, 2.91491, 2.91492); check('mid-eclipse, BJD minus 2459799', E + 2457000 - 2459799, .9994, .9996)
mad = lambda v: 1.4826 * st.median(abs(x - st.median(v)) for x in v)
def solve(A, b):
    n = len(b); M = [r[:] + [y] for r, y in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(n):
            if k != i: q = M[k][i] / M[i][i]; M[k] = [a - q * c for a, c in zip(M[k], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]
def linear(X, y, w):
    """weighted linear fit: values, errors, gain in chi-square"""
    n = len(X[0]); N = [[sum(a * r[i] * r[j] for a, r in zip(w, X)) for j in range(n)] for i in range(n)]; b = [sum(a * r[i] * z for a, r, z in zip(w, X, y)) for i in range(n)]
    c = solve(N, b); e = [math.sqrt(solve(N, [float(i == j) for j in range(n)])[i]) for i in range(n)]; return c, e, sum(p * q for p, q in zip(c, b))
def dip(m, width, image): s = math.hypot(width / 2.355, image / 12 ** .5); return -math.exp(-.5 * (m / s) ** 2) * width / 2.355 / s

print('1. The clock from the 21 quiet sectors alone (two waves per orbit plus an eclipse)')
Q = [(float(r['mean_bjd_tdb_minus_2457000']), float(r['image_minutes']), float(r['minutes_from_mid_eclipse']), float(r['change_e_per_s']), float(r['err'])) for r in rd('tess_quiet_by_sector.csv')]
W = [1 / q[4] ** 2 for q in Q]; Y = [q[3] for q in Q]; Tm = 3050.4396
def gain(a, b, full=False):                            # a: change of the period (1e-7 d), b: shift at Tm (minutes)
    X = []
    for t, im, m, f, e in Q:
        x = m - b - (t - Tm) / P * a * 1e-7 * 1440; x = (x / P / 1440 + .5) % 1 * P * 1440 - P * 720; X.append([1., math.cos(4 * math.pi * x / P / 1440), dip(x, 11.5, im)])
    r = linear(X, Y, W); return r if full else r[2]
g = {(a, b): gain(a, b) for a in (-2, -1, 0, 1, 2) for b in (-1.2, -.6, 0, .6, 1.2)}
X = [[1., a, b, a * a, a * b, b * b] for a, b in g]; c = linear(X, list(g.values()), [1.] * len(X))[0]
D = 4 * c[3] * c[5] - c[4] ** 2; a0 = (c[4] * c[2] - 2 * c[5] * c[1]) / D; b0 = (c[4] * c[1] - 2 * c[3] * c[2]) / D
ea, eb = math.sqrt(-4 * c[5] / D), math.sqrt(-4 * c[3] / D); cov = 2 * c[4] / D
Pq = P + a0 * 1e-7; check('period of the quiet days minus 0.1214548 d', (Pq - P) * 1e6, -.2, .2, 'millionths of a day'); check('  its error', ea * 1e-7, .5e-7, 1.6e-7, 'd'); check('gain in chi-square', g[0, 0], 440, 560)
f, e, _ = gain(a0, b0, True); check('two waves per orbit, half height', abs(f[1]), .14, .18, 'e-/s'); check('quiet eclipse on top of them', f[2], .2, .36, 'e-/s'); check('  error', e[2], .03, .05)
SEC = [int(r['sector']) for r in rd('tess_quiet_by_sector.csv')]
for lo, hi, a, b in ((40, 53, 0, .25), (55, 77, .12, .36), (78, 85, .24, .48)):
    ix = [i for i, s in enumerate(SEC) if lo <= s <= hi]; c, e = linear([[1., math.cos(4 * math.pi * Q[i][2] / P / 1440), dip(Q[i][2], 11.5, Q[i][1])] for i in ix], [Y[i] for i in ix], [W[i] for i in ix])[:2]; check(f'quiet eclipse, Sectors {lo} to {hi}', c[2], a, b, 'e-/s'); check('  error', e[2], .04, .09)
def quiet_clock(t): n = round((t - Tm) / P); return b0 + n * a0 * 1e-7 * 1440, math.sqrt(eb ** 2 + (n * 1e-7 * 1440 * ea) ** 2 + 2 * n * 1e-7 * 1440 * cov)

print('2. The outburst of October 2024 (TESS Sector 85)')
S = [[float(r[k]) for k in ('bjd_tdb_minus_2457000', 'flux_e_per_s', 'running_median_outside_eclipses', 'minutes_from_mid_eclipse', 'used_for_eclipses')] for r in rd('tess_s85.csv')]
hour3 = {}; [hour3.setdefault(int(r[0] * 8), []).append(r[1]) for r in S]; pk = max((st.median(v), k / 8 + .0625) for k, v in hour3.items() if len(v) > 20)
check('peak, TESS magnitude', 20.44 - 2.5 * math.log10(pk[0]), 16.5, 16.9); check('peak, BTJD (3615.5 is 1 November 0 h UT)', pk[1], 3615.1, 3615.7)
U = [r for r in S if r[4]]; y = [r[1] - r[2] for r in U]; s = mad(y); y = [max(-5 * s, min(4 * s, v)) for v in y]; m = [r[3] for r in U]; near = [i for i, x in enumerate(m) if abs(x) < 45]
def fit(ix, width=11.5, shift=0., im=3.33): return linear([[1., dip(m[i] - shift, width, im)] for i in ix], [y[i] for i in ix], [1 / s ** 2] * len(ix))
best = max((fit(near, w / 2, q / 5)[2], w / 2, q / 5) for w in range(12, 41) for q in range(-20, 21)); d, e = fit(near, best[1], best[2])[:2]
check('eclipse depth', d[1], 3.3, 4.5, 'e-/s'); check('  error', e[1], .2, .5); check('  width at half depth', best[1], 10, 13, 'min')
qc, qe = quiet_clock(3616.17); o = best[2] - qc; check('time against the clock of the quiet days', o, -1.6, .4, 'min'); check('  error of that clock', qe, .3, 1.2, 'min')
n = [round((U[i][0] - E) / P) % 2 for i in near]; even, odd = [fit([i for i, k in zip(near, n) if k == j]) for j in (0, 1)]; check('even and odd eclipses, difference in depth', abs(even[0][1] - odd[0][1]), 0, 1., 'e-/s')
light = st.fmean(U[i][2] for i in near if abs(m[i]) < 8); check('average share taken away', 100 * fit(near)[0][1] / light, 18, 25, '%'); deep = []
for lo, hi in ((6, 14), (14, 22), (22, 30), (30, 45)):
    ix = [i for i in near if lo < U[i][2] <= hi]; c, e = fit(ix)[:2]; L = st.fmean(U[i][2] for i in ix); deep.append((L, c[1], e[1])); print(f'     outburst light {L:.0f}: eclipse {c[1]:.1f} +- {e[1]:.1f} e-/s = {100 * c[1] / L:.0f} %')
check('eclipse in outburst / quiet eclipse', d[1] / f[2], 9, 22, 'times')
def box(PP):                                           # best 12-minute dip at any phase
    nb = round(PP * 720); N, V = [0] * nb, [0.] * nb
    for r, v in zip(U, y): i = int(r[0] / PP % 1 * nb); N[i] += 1; V[i] += v
    nt, vt, w = len(U), sum(y), 6; b = 0
    for i in range(nb):
        a = sum(N[(i + j) % nb] for j in range(w)); v = sum(V[(i + j) % nb] for j in range(w))
        if a: b = max(b, ((vt - v) / (nt - a) - v / a) / (s * math.sqrt(1 / a + 1 / (nt - a))))
    return b
z = [(box(1 / (4 + .02 * i)), 24 / (4 + .02 * i)) for i in range(1000)]; top = max(z); check('best period from 1 to 6 h, blind', top[1], 2.90, 2.93, 'h'); check('  strength (8 empty places reach at most 5.6)', top[0], 11, 15, 'sigma')

print('3. The outburst of February 2022 (TESS Sector 48)')
U = [[float(r[k]) for k in ('bjd_tdb_minus_2457000', 'flux_e_per_s', 'running_median_outside_eclipses', 'minutes_from_mid_eclipse', 'used_for_eclipses')] for r in rd('tess_s48.csv')]; U = [r for r in U if r[4]]
y = [r[1] - r[2] for r in U]; s = mad(y); m = [r[3] for r in U]; near = [i for i, x in enumerate(m) if abs(x) < 45]
best = max((fit(near, 11.5, q / 5, 10)[2], q / 5) for q in range(-50, 51)); check('time against the clock of the quiet days', best[1] - quiet_clock(2621.1)[0], -5, 1, 'min'); c, e = fit(near, 11.5, best[1], 10)[:2]; check('eclipse depth', c[1], 2.5, 6, 'e-/s'); check('  in sigma', c[1] / e[1], 3.5, 8)

print('4. ZTF'); Z = [(float(r['mjd_utc']), r['band'], float(r['change_microjy']), float(r['err']), float(r['image_limit']), float(r['minutes_from_mid_eclipse']), float(r['mag_both_stars']), float(r['bjd_tdb_minus_2457000'])) for r in rd('ztf.csv')]
mag = lambda f: 23.9 - 2.5 * math.log10(f); hi = [r for r in Z if r[2] > 5 * r[3] and r[2] > 90 and not 60515 < r[0] < 60516]   # 60515: single 5-sigma point, nothing in TESS
seen = []
for r in hi:
    if not seen or r[0] - seen[-1] > 30: seen.append(r[0])
check('outbursts (one from a single image)', len(seen), 4, 4); check('brightest, magnitude g', min(mag(r[2]) for r in hi if r[1] == 'g'), 16.65, 16.8)
cov, end = 0., 0.
for r in Z:
    if r[4] > 18.8: cov += min(3., r[0] - end); end = r[0]
check('days on which an outburst would have been seen', cov, 1800, 1980); check('one outburst per', cov / 4, 450, 500, 'd')
a = [r for r in hi if 60615 < r[0] < 60616][0]; b = [r for r in hi if 60618 < r[0] < 60619][0]; check('1 November 2024, r', mag(a[2]), 16.7, 16.85); check('4 November 2024, g', mag(b[2]), 18.1, 18.3)
t85 = lambda t: st.fmean(r[1] for r in S if abs(r[0] - t) < .0625); check('ZTF / TESS on 1 November over the same on 4 November', a[2] / t85(a[7]) / (b[2] / t85(b[7])), .8, 1.3)
check('ZTF images in outburst within 5 minutes of mid-eclipse', sum(abs(r[5]) < 5 for r in hi), 1, 1)
need = 100 * abs(f[1]) / 77; n = d_ = 0.              # the neighbour (G 16.2, colour 0.91) gives TESS about 77 e-/s
for band, tot in (('g', 832.), ('r', 1306.)):
    q = [r for r in Z if r[1] == band and abs(r[2]) < 60]; v = [100 * r[2] / tot for r in q]; sd = st.pstdev(v); c, e = linear([[1., math.cos(4 * math.pi * r[5] / P / 1440)] for r in q], v, [1 / sd ** 2] * len(q))[:2]; n += c[1] / e[1] ** 2; d_ += 1 / e[1] ** 2
check('double wave the neighbour would need', need, .17, .25, '%'); check('double wave of the light of both stars in ZTF g and r', -n / d_, -.12, .12, '%'); check('  error', d_ ** -.5, .03, .05, '%')

A = [(float(r['ra_deg']), float(r['dec_deg'])) for r in rd('ztf_alert_positions.csv')]; ra, de = st.fmean(a[0] for a in A), st.fmean(a[1] for a in A)
sep = lambda r, d: 3600 * math.hypot((ra - r) * math.cos(math.radians(d)), de - d); check('mean place of 6 ZTF alerts, distance from the faint star', sep(271.96439858, 65.15986316), 0, .2, 'arcsec'); check('  from the bright neighbour', sep(271.96407677, 65.15971298), .7, .95, 'arcsec')
print('5. Quiet star, period gap'); G = st.median(float(r['g_mag']) for r in rd('gaia_dr4_star.csv')); check('Gaia DR4, median magnitude G of 33 passes', G, 20.65, 20.75); check('rise in magnitudes', G - 16.72, 3.9, 4.1); check('  times brighter', 10 ** (.4 * (G - 16.72)), 36, 43)
K = [float(r['period_h']) for r in rd('known_gap_dwarf_novae.csv')]; check('eclipsing dwarf novae with periods in the gap (VSX)', len(K), 13, 13); check('all inside 2.15 to 3.18 h', min(K), 2.15, 3.18); check('  longest', max(K), 2.15, 3.18, 'h'); check('of these above 2.7 h', sum(k > 2.7 for k in K), 3, 3)
print('ALL OK' if not bad else 'FAILED: ' + ', '.join(bad)); raise SystemExit(bool(bad))
