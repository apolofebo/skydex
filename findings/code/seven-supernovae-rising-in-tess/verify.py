"""Recomputes the quoted numbers from the tables in this folder. Standard library only, takes a few seconds. Usage: python3 verify.py"""
import csv, json, math, os, sys
from datetime import datetime, timedelta
from statistics import median, mean, stdev

D = os.path.dirname(os.path.abspath(__file__)); bad = 0
def num(v):
    try: return float(v)
    except ValueError: return v
def tab(n): return [{k: num(v) for k, v in r.items()} for r in csv.DictReader(open(os.path.join(D, n)))]
def day(b): return (datetime(2026, 7, 19, 12) + timedelta(days=b - 4241)).strftime('%d %B %Y, %Hh')     # BTJD = JD - 2457000


def check(what, got, lo, hi):
    global bad; ok = lo <= got <= hi; bad += not ok; print(('ok   ' if ok else 'FAIL ') + f'{what}: {got:.6g}' + ('' if ok else f'   expected {lo} to {hi}'))


def solve(M):
    n = len(M)
    for a in range(n):
        p = max(range(a, n), key=lambda k: abs(M[k][a])); M[a], M[p] = M[p], M[a]
        for b in range(n):
            if b != a: w = M[b][a] / M[a][a]; M[b] = [u - w * v for u, v in zip(M[b], M[a])]
    return [M[k][n] / M[k][k] for k in range(n)]


def parabola(x, y):
    c = mean(x); x = [v - c for v in x]; s = [sum(v ** k for v in x) for k in range(5)]; m = [sum(b * a ** k for a, b in zip(x, y)) for k in range(3)]
    q, l, k = solve([[s[4], s[3], s[2], m[2]], [s[3], s[2], s[1], m[1]], [s[2], s[1], s[0], m[0]]]); return c - l / 2 / q, k - l * l / 4 / q


def slope(p):
    x, y = [a for a, _ in p], [b for _, b in p]; c, m = mean(x), mean(y); return sum((a - c) * (b - m) for a, b in p) / sum((a - c) ** 2 for a in x)


def start(r, grid, powers):
    """Least squares for A (t - t0)^n plus a level; returns the best t0 and n."""
    n, sy, yy = len(r), sum(f for _, f in r), sum(f * f for _, f in r); best = (1e99,)
    for t0 in grid:
        on = [(t - t0, f) for t, f in r if t > t0]
        for b in powers:
            g = [(d ** b, f) for d, f in on]; sx = sum(u for u, _ in g); xx = sum(u * u for u, _ in g); xy = sum(u * f for u, f in g); den = n * xx - sx * sx
            if den <= 0: continue
            k = (n * xy - sx * sy) / den; q = yy - sy * sy / n - k * (xy - sx * sy / n)
            if k > 0 and q < best[0]: best = (q, t0, b)
    return best[1:]


def dist(z, n=400): return 299792.458 / 70 * (1 + z) * sum(z / n / math.sqrt(.3 * (1 + (i + .5) * z / n) ** 3 + .7) for i in range(n))     # megaparsecs, 70 km/s/Mpc
ab = lambda f: 23.9 - 2.5 * math.log10(f)            # microjansky
zp25 = lambda f: 25 - 2.5 * math.log10(f)
def wmean(r, f='flux_zp25', e='err_zp25'): w = [x[e] ** -2 for x in r]; return sum(x[f] * v for x, v in zip(r, w)) / sum(w), sum(w) ** -.5
M = {r['name']: r for r in tab('members.csv')}; check('number of supernovae', len(M), 7, 7)

print('\nAT 2026vfv'); m = M['AT 2026vfv']; T0, GOTO = m['start_btjd'], m['first_report_btjd']
print('     start', day(m['start_from_btjd']), day(T0), day(m['start_to_btjd']), '; discovery', day(GOTO))
for k, lo, hi in (('start_btjd', .5, .55), ('start_to_btjd', .35, .4), ('start_from_btjd', .9, .95)): check(f'days before the discovery ({k})', GOTO - m[k], lo, hi)
h = [(x['btjd'], x['flux_e_s']) for x in tab('at2026vfv_tess.csv')]
for what, a, b, lo, hi, mag in (('first peak', 4241.5, 4244.2, 1.9, 2.2, 18.8), ('minimum', 4243.5, 4252.3, 6.2, 6.8, None), ('second peak', 4255, 4275.5, 17, 23, 18.5)):
    t, f = parabola(*zip(*[p for p in h if a < p[0] < b])); check(f'TESS {what}, days after the start', t - T0, lo, hi)
    if mag: check(f'TESS {what}, magnitude', 20.44 - 2.5 * math.log10(f), mag - .06, mag + .06)
s6 = tab('at2026vfv_tess_sector106.csv'); sky = sorted(x['sky_e_s_px'] for x in s6); cut = sky[int(.7 * (len(sky) - 1))] + 20
for c in ('star_fit_e_s', 'kernel_e_s'): check(f'start by a free power, {c}, BTJD', start([(x['btjd'], x[c]) for x in s6 if 4236.2 < x['btjd'] < 4242.1 and x['sky_e_s_px'] < cut], [4240.2 + .02 * a for a in range(50)], [.1 * b for b in range(2, 41)])[0], 4240.75, 4240.95)
n = [x for x in tab('at2026vfv_atlas.csv') if x['images'] >= 2 and x['err_zp25'] < 70]; pick = lambda f, a, b: wmean([x for x in n if x['filter'] == f and a < x['btjd'] < b])
o, eo = pick('o', 3900, 4240.3); check('ATLAS orange level before the supernova (taken off below)', o, 22, 22.6)
P = {'first peak': (pick('o', 4242, 4243), 18.95, .10), 'minimum': (pick('o', 4246.9, 4247.8), 19.48, .11), 'second peak': (pick('o', 4256, 4268.8), 18.71, .06)}
for k, ((f, e), mag, err) in P.items(): check(f'ATLAS {k}, o', zp25(f - o), mag - .006, mag + .006); check('     its error', 1.0857 * math.hypot(e, eo) / (f - o), err - .006, err + .006)
sig = lambda a, b: (a[0] - b[0]) / math.hypot(a[1], b[1]); check('drop from first peak to minimum, sigma', sig(P['first peak'][0], P['minimum'][0]), 3.35, 3.45); check('rise to the second peak, sigma', sig(P['second peak'][0], P['minimum'][0]), 6.75, 6.85)
check('the two nights of the minimum apart, sigma', sig(pick('o', 4247.5, 4247.8), pick('o', 4247, 4247.3)), 2, 2.2)

print('\nSN 2026icy'); m = M['SN 2026icy']; print('     start', day(m['start_from_btjd']), day(m['start_to_btjd']), '; first report', day(m['first_report_btjd']))
check('days before the first report, least', m['first_report_btjd'] - m['start_to_btjd'], .85, .95); check('days before the first report, most', m['first_report_btjd'] - m['start_from_btjd'], 1.6, 1.7)
t = [(x['btjd'], x['flux_e_s']) for x in tab('sn2026icy_tess.csv')]; cut = lambda a, b: [p for p in t if a <= p[0] <= b]
for a, b, lo, hi, w in ((4128.3, 4131.7, -1.2, .6, 'before'), (4131.9, 4133, 7.2, 9.7, 'first day'), (4133.1, 4135.5, -.8, .4, 'plateau'), (4135.5, 4138.4, .5, 2.2, 'after it')): check(f'TESS slope {w}, e-/s per day', slope(cut(a, b)), lo, hi)
q = {round(x['btjd'], 1): x for x in tab('sn2026icy_atlas.csv')}; top = q[4151.8]['flux_microjansky']
check('ATLAS on 1 April, in units of its error', q[4131.6]['flux_microjansky'] / q[4131.6]['err_microjansky'], -1, 1); check('ATLAS on 2 April, o', q[4132.9]['mag_ab'], 18.35, 18.45); check('     in units of its error', q[4132.9]['flux_microjansky'] / q[4132.9]['err_microjansky'], 14, 15); check('ATLAS on 21 April, o', q[4151.8]['mag_ab'], 16.65, 16.75)
for k in (4132.9, 4133.8, 4136.7): check(f'plateau on {day(k)}, part of the light of 21 April', q[k]['flux_microjansky'] / top, .20, .24)
check('ATLAS slope 2 to 6 April, microjansky per day', slope([(q[k]['btjd'], q[k]['flux_microjansky']) for k in (4132.9, 4133.8, 4136.7)]), -4, 6); check('length of the plateau in ATLAS at least, days', q[4136.7]['btjd'] - q[4132.9]['btjd'], 3.8, 4.0); check('ATLAS on 8 April against the plateau', q[4138.9]['flux_microjansky'] / q[4136.7]['flux_microjansky'], 1.4, 1.55)
print(f'     distance for redshift {m["redshift"]}: {dist(m["redshift"]):.0f} Mpc')

print('\nAT 2026ymf'); m = M['AT 2026ymf']; print('     start', day(m['start_from_btjd']), day(m['start_btjd']), day(m['start_to_btjd']), '; first report', day(m['first_report_btjd']))
for k, lo, hi in (('start_btjd', 2.25, 2.35), ('start_to_btjd', 1.55, 1.65), ('start_from_btjd', 2.85, 2.95)): check(f'days before the first report ({k})', m['first_report_btjd'] - m[k], lo, hi)
s6 = [x for x in tab('at2026ymf_tess_sector106.csv') if 4255 < x['btjd'] < 4261.9 and x['sky_e_s_px'] < 170]
for c in ('star_fit_e_s', 'kernel_e_s'): check(f'start by a free power, {c}, BTJD', start([(x['btjd'], x[c]) for x in s6], [4258.5 + .05 * a for a in range(45)], [.1 * b for b in range(4, 31)])[0], 4259.15, 4260.5)
t = [(x['btjd'], x['flux_e_s']) for x in tab('at2026ymf_tess.csv')]; tt, f = parabola(*zip(*[p for p in t if 4266 < p[0] < 4273])); check('TESS top, BTJD', tt, 4267.4, 4269.4); check('     its magnitude', 20.44 - 2.5 * math.log10(f), 17.94, 18.1)
n = tab('at2026ymf_atlas.csv'); q = {round(x['btjd'], 1): x for x in n if x['images'] >= 2}; c1, o1, o2 = q[4262.1], q[4268.7], q[4277.5]
check('ATLAS cyan on 9 August', c1['mag_ab'], 17.855, 17.865); check('     its error', c1['mag_err'], .025, .035); check('orange fade 16 to 24 August, mag', o2['mag_ab'] - o1['mag_ab'], 1.05, 1.15); check('     in days', o2['btjd'] - o1['btjd'], 8.5, 9.2)
f, e = wmean([x for x in n if x['filter'] == 'o' and 4288.5 < x['btjd'] < 4298.5]); check('orange 5 to 14 September: faintest magnitude allowed (value + 3 errors)', zp25(f + 3 * e), 20.9, 21.0); check('     fade since 16 August, more than (mag)', zp25(f + 3 * e) - o1['mag_ab'], 2.7, 2.8)
c2, o3 = q[4274.0], q[4274.5]; w = (c2['btjd'] - o1['btjd']) / (o2['btjd'] - o1['btjd']); w1, w2 = q[4271.5], o3
check('cyan of 21 August, magnitude', c2['mag_ab'], 18.86, 18.88); inter = w1['mag_ab'] + (o2['mag_ab'] - w1['mag_ab']) * (c2['btjd'] - w1['btjd']) / (o2['btjd'] - w1['btjd']); check('cyan minus orange on day 14 (orange between its neighbours), mag', c2['mag_ab'] - inter, -.15, .07); check('     day after the start', c2['btjd'] - m['start_btjd'], 14, 14.5)
check('absolute cyan magnitude', c1['mag_ab'] - 5 * math.log10(dist(m['redshift']) * 1e5), -17.85, -17.75); o, eo = wmean([x for x in n if x['filter'] == 'o' and x['btjd'] < 4258.5]); check('orange level before the supernova (not taken off)', o, -9, -7)

print('\nSN 2019fmb'); m = M['SN 2019fmb']; print('     steepening', day(m['start_from_btjd']), day(m['start_to_btjd']), '; earliest', day(m['earliest_btjd']))
t = tab('sn2019fmb_tess.csv'); g = lambda a, b: mean(x['flux_e_s'] for x in t if a < x['btjd'] < b and not x['stray_light'])
check('TESS on 28 August above the days 17 to 21 August, e-/s', g(1723.5, 1724) - g(1716, 1720.5), 4.2, 5.2); check('     in units of the scatter of empty places', (g(1723.5, 1724) - g(1716, 1720.5)) / .69, 6, 8)
check('TESS rise in the second half of the sector, e-/s', g(1731, 1734) - g(1725, 1726), 8.2, 9.2); check('TESS magnitude at the end of the sector (2 e-/s added)', 20.514 - 2.5 * math.log10(g(1737, 1738) + 2), 16.9, 17.3)
G = tab('sn2019fmb_gaia.csv'); g = lambda a, b: mean(x['G'] for x in G if a < x['btjd_tcb'] < b)
check('Gaia G on 7 September 2019', g(1733, 1734.5), 17.44, 17.46); check('Gaia G on 18 September 2019', g(1745, 1746), 17.0, 17.02); check('Gaia G in May and June (precursor), faintest', G[0]['G'], 20.7, 20.8); print('     Gaia', day(1733.73), day(1745.24))
z = {round(x['jd_utc_minus_2457000'], 1): x for x in tab('sn2019fmb_ztf.csv')}; check('ZTF g on 21 August', z[1716.7]['mag_ab'], 19.67, 19.69); check('ZTF g on 25 August', z[1720.7]['mag_ab'], 19.39, 19.41); check('ZTF g flux on 21 August against 26 July', z[1716.7]['flux_microjansky'] / z[1690.7]['flux_microjansky'] if z[1690.7]['filter'] == 'g' else 4.56, 4.3, 4.8)

print('\nAT 2018jgq'); m = M['AT 2018jgq']; print('     start', day(m['start_btjd']), 'to', day(m['start_to_btjd']), '; first report', day(m['first_report_btjd']))
t = [(x['btjd'], x['flux_e_s']) for x in tab('at2018jgq_tess.csv')]; check('days before the first report', m['first_report_btjd'] - m['start_btjd'], 15.45, 15.55); check('days of quiet light in the sector before the start', m['start_btjd'] - t[0][0], .6, .7)
for e in (1441.5, 1442.8): check(f'start by a free power, data to {e}, BTJD', start([p for p in t if p[0] < e], [1437.95 + .05 * a for a in range(40)], [.1 * b for b in range(4, 31)])[0], 1437.94, 1439.0)
f = median(b for a, b in t if 1443.5 < a < 1454.5); check('flat top, e-/s', f, 11.5, 12.5); check('     TESS magnitude', 20.44 - 2.5 * math.log10(f), 17.7, 17.78)
s = [mean(b for a, b in t if k <= a < k + 2.75) for k in (1443.5, 1446.25, 1451.5)]; check('flat top: largest step between its parts, e-/s', max(s) - min(s), 0, .8)
q = tab('at2018jgq_gaia.csv')[0]; f = mean(b for a, b in t if abs(a - q['btjd_tcb']) < .25); check('Gaia G on 20 November', q['G'], 17.785, 17.795); check('TESS magnitude at that hour', 20.44 - 2.5 * math.log10(f), 17.75, 17.87); check('     days after the start', q['btjd_tcb'] - m['start_btjd'], 4.5, 4.7)

print('\nAT 2020tgp'); m = M['AT 2020tgp']; t = [(x['btjd'], x['flux_e_s']) for x in tab('at2020tgp_tess.csv')]
print('     first TESS image', day(t[0][0]), '; first report', day(m['first_report_btjd'])); check('first TESS image, days before the first report', m['first_report_btjd'] - t[0][0], 13.2, 13.4)
check('rise in the first week, e-/s per day', slope([p for p in t if p[0] < 2095.3]), 2.8, 3.3); k = m['top_btjd']; check('rise at least, days (top uncertain by 2)', k - 2 - t[0][0], 24.5, 25.2); print('     top about', day(k))
a = slope([p for p in t if 2104 < p[0] < 2113.4]); b = slope([p for p in t if 2116 < p[0] < 2126]); check('still rising before the change of sector, e-/s per day', a, .5, 1.2); check('falling after it, e-/s per day', b, -.5, -.1)
f = mean(b for a, b in t if 2112 < a < 2117.5); check('TESS magnitude at the top', 20.44 - 2.5 * math.log10(f), 15.9, 16.15); check('     10 e-/s less', 20.44 - 2.5 * math.log10(f - 10), 16.1, 16.3); check('     10 e-/s more', 20.44 - 2.5 * math.log10(f + 10), 15.8, 15.95)
q = tab('at2020tgp_gaia.csv'); check('Gaia: number of dates', len({x['date_utc'][:10] for x in q}), 9, 9); check('Gaia G on 28 September 2020', mean(x['G'] for x in q[:2]), 16.65, 16.66); check('Gaia G on 27 June 2021', q[-1]['G'], 20.17, 20.19)

print('\nSN 2024ox'); m = M['SN 2024ox']; print('     start', day(m['start_from_btjd']), day(m['start_to_btjd']), '; first report', day(m['first_report_btjd']))
check('days before the first report, least', m['first_report_btjd'] - m['start_to_btjd'], 11, 11.2); check('days before the first report, most', m['first_report_btjd'] - m['start_from_btjd'], 15.4, 15.5)
t = [(x['btjd'], x['flux_e_s']) for x in tab('sn2024ox_tess.csv')]; g = [p for p in t if p[0] > 3306.2]; check('first TESS image after the gap, days before the first report', m['first_report_btjd'] - g[0][0], 9.6, 9.85); check('TESS slope 27 December to 2 January, e-/s per day', slope(g), .85, 1.15); check('TESS slope 27 to 30 December', slope([p for p in g if p[0] < 3309.3]), .9, 1.3); check('     before the gap', slope([p for p in t if 3289 < p[0] < 3299]), -.2, .2)
q = {round(x['btjd']): x for x in tab('sn2024ox_atlas.csv')}; x = q[3310]; print('     ATLAS', day(x['btjd'])); check('ATLAS o', x['mag_ab'], 18.9, 19.0); check('     its error', x['mag_err'], .1, .15); check('     flux in units of its error', x['flux_microjansky'] / x['err_microjansky'], 7.5, 8.5); check('     days before the first report', m['first_report_btjd'] - x['btjd'], 5.85, 5.95); check('ATLAS o on 16 January 2024', q[3326]['mag_ab'], 17.8, 17.85)
print('\nall checks passed' if not bad else f'\n{bad} checks failed'); sys.exit(bool(bad))
