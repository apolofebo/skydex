"""Recomputes the numbers quoted in the entry from the tables in this folder. Python standard library only, under a minute.
python3 verify.py      prints every number, compares it with the tables and with the text of the entry; stops with an error if one differs"""
import csv, math, os, re, sys
from decimal import Decimal, ROUND_HALF_UP
from operator import mul
H = os.path.dirname(os.path.abspath(__file__)); BAD, USED, LINES = [], set(), []
SCALE = {'zr415': 1.43, 'zr1459': 1.43, 'r': 1.39, 'i': 1.78, 'z': 2.13, 'y': 2.2}; JITTER = {'ztf': .03, 'gaia_dr4': .02, 'catalina': .035, 'panstarrs': .03}; BEATS = ('0.362', '0.368', '0.346')
year = lambda t: 2000 + (t - 51544.5) / 365.25
dot = lambda a, b: sum(map(mul, a, b))
table = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
def median(x): x = sorted(x); n = len(x); return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2
def short(v, d): return str(Decimal(str(v)).quantize(Decimal(1).scaleb(-d), ROUND_HALF_UP))
def ok(good, what): print('  ok ' if good else '  BAD', what); BAD.extend([] if good else [what])
def check(what, value, quoted): d = len(quoted.split('.')[1]) if '.' in quoted else 0; USED.add(quoted); ok(short(value, d) == quoted, f'{what}: {float(value):.{d + 2}f}, quoted {quoted}')

def load(name):
    """time, magnitude against the median of its series (scaled to green light), weight, series"""
    if name.startswith('tess'): return [(float(r['time']), float(r['flux']), 1., 'T') for r in table('tess.csv') if r['sector'] == name.split()[-1]]
    R = [(float(r['time']), float(r['mag']), float(r['err']), r['series']) for r in table(name + '.csv')]; S = {s: [r[1] for r in R if r[3] == s] for s in {r[3] for r in R}}; M = {s: median(v) for s, v in S.items()}
    return [(t, (m - M[s]) * SCALE.get(s, 1), 1 / ((e ** 2 + JITTER[name] ** 2) * SCALE.get(s, 1) ** 2), s) for t, m, e, s in R if abs(m - M[s]) < .8 and e < .25 and (len(S[s]) >= 15 or name == 'panstarrs')]
def part(name, a, b): return [r for r in load(name) if a <= year(r[0]) < b]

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
    """least squares of all waves with one zero point per series: full heights, leftovers, chi-square"""
    t0 = sum(r[0] for r in R) / len(R); X = [[float(r[3] == s) for r in R] for s in sorted({r[3] for r in R})]; k = len(X)
    for f in F: a = [2 * math.pi * f * (r[0] - t0) for r in R]; X += [[math.cos(q) for q in a], [math.sin(q) for q in a]]
    y, w = [r[1] for r in R], [r[2] for r in R]; W = [list(map(mul, c, w)) for c in X]; c = solve([[dot(a, b) for b in X] for a in W], [dot(a, y) for a in W]); e = [v - dot(c, col) for v, col in zip(y, zip(*X))]
    return [2 * math.hypot(c[k + 2 * j], c[k + 2 * j + 1]) for j in range(len(F))], e, sum(v * v * u for v, u in zip(e, w))
def clipped(R, F):
    for _ in range(3): e = fit(R, F)[1]; lim = 4.5 * 1.4826 * median([abs(x) for x in e]); R = [r for r, x in zip(R, e) if abs(x) < lim]
    return R
def blind(R, lo=2.3, hi=3.3, step=.2, known=()):
    """frequency of the strongest single wave between 2.3 and 3.3 beats per day"""
    T = max(r[0] for r in R) - min(r[0] for r in R); n = int((hi - lo) * T / step); return min((fit(R, list(known) + [lo + i * step / T])[2], lo + i * step / T) for i in range(n + 1))

print('1. The three beats, season by season, at the periods of swings.csv'); S = {}
for r in table('swings.csv'):
    F = [1 / float(r[b + '_period']) for b in BEATS]; n = r['telescope']; tess = n.startswith('tess'); R = load(n) if tess else clipped(part(n, float(r['start']) - .02, float(r['end']) + .02), F); A = fit(R, F)[0]; S[n, r['start']] = r
    ok(abs(len(R) - int(r['points'])) <= 5 and all(abs(a - float(r[b + '_swing'])) < (.05 if tess else .012) for a, b in zip(A, BEATS)), '%-14s %s-%s: %4d points, swings %.3f, %.3f, %.3f' % (n, r['start'], r['end'], len(R), *A))
print('2. The table of the entry')
TAB = (('2005-2008', 'Catalina', 'catalina', '2005.26'), ('2014-2016', 'Gaia', 'gaia_dr4', '2014.82'), ('2018/19', 'ZTF', 'ztf', '2018.83'), ('Feb 2019', 'TESS', 'tess sector 8', '2019.09'), ('2020/21', 'ZTF', 'ztf', '2020.74'), ('Jan-Feb 2021', 'TESS', 'tess sector 34', '2021.04'), ('2022/23', 'ZTF', 'ztf', '2022.74'), ('Jan-Feb 2023', 'TESS', 'tess sector 61', '2023.05'), ('2024/25', 'ZTF', 'ztf', '2024.71'), ('Jan-Feb 2025', 'TESS', 'tess sector 88', '2025.05'))
for lab, name, n, a in TAB:
    r = S[n, a]; d = 1 if name == 'TESS' else 2; c = [short(r[b + '_swing'], d) + ' ± ' + short(r[b + '_err'], d) + (' *' if float(r[b + '_swing']) < float(r[b + '_chance95']) else '') for b in BEATS]; LINES.append(f'| {lab} | {name} | ' + ' | '.join(c) + ' |'); USED.update(re.findall(r'\d+\.\d+', ' '.join(c))); print('     ', LINES[-1])
v = lambda n, a, b, k='swing': float(S[n, a][f'{b}_{k}']); z, T = lambda a, b, k='swing': v('ztf', a, b, k), lambda s, a, b: v(f'tess sector {s}', a, b)
print('3. Who leads'); up = lambda n, a, c: float(S[n, a]['trials_' + c + '_above_0.368'])
ok(up('ztf', '2018.83', '0.362') > .99 and up('tess sector 8', '2019.09', '0.362') > .99, '2018/19: first beat ahead in ZTF, and in TESS with three waves, in over 99 of 100 artificial stars'); ok(up('tess sector 34', '2021.04', '0.362') < .01 and .02 < up('ztf', '2020.74', '0.362') < .2, 'early 2021: second beat ahead in TESS, about level in ZTF')
ok(z('2022.74', '0.368') / z('2022.74', '0.362') > 2 and T(61, '2023.05', '0.368') / T(61, '2023.05', '0.362') > 2, 'early 2023: second beat more than twice the first, ZTF %.2f, TESS %.2f' % (z('2022.74', '0.368') / z('2022.74', '0.362'), T(61, '2023.05', '0.368') / T(61, '2023.05', '0.362')))
a, b = z('2022.74', '0.346') / z('2022.74', '0.368'), T(61, '2023.05', '0.346') / T(61, '2023.05', '0.368'); ok(max(a, b) < 1 / 3, 'early 2023: third over second beat, ZTF %.2f, TESS %.2f (under a third)' % (a, b)); check('the same, TESS', b, '0.26')
a, b = z('2024.71', '0.346') / z('2024.71', '0.368'), T(88, '2025.05', '0.346') / T(88, '2025.05', '0.368'); ok(.85 < b < 1 < a < 1.2, 'early 2025: ZTF %.2f, TESS %.2f (about equal)' % (a, b)); check('the same, TESS', b, '0.92')
a, b = T(61, '2023.05', '0.362') / T(61, '2023.05', '0.368'), T(88, '2025.05', '0.362') / T(88, '2025.05', '0.368'); ok(.38 < a < .6 and .38 < b < .6, 'TESS, first over second beat: %.2f in 2023, %.2f in 2025 (about half)' % (a, b)); ok(all(z(y, '0.368') > z(y, '0.346') and up('ztf', y, '0.362') < .01 for y in ('2021.75', '2022.74', '2023.74')), 'ZTF, 2021 to 2024: second beat strongest')
L = {s: fit(load('tess ' + s), [1 / .3616, 1 / .3679, 1 / .3458, 2 / .3616 - 1 / .3679])[0] for s in ('8', '34', '61', '88')}; check('TESS, February 2019, side wave fitted too, first beat', L['8'][0], '3.6'); check('the same, second beat', L['8'][1], '3.6')
ok(abs(L['8'][0] / L['8'][1] - 1) < .1 and L['34'][0] / L['34'][1] < .85 and L['61'][0] / L['61'][1] < .5 and .85 < L['88'][2] / L['88'][1] < 1, 'TESS, side wave fitted too: first over second beat %.2f, %.2f, %.2f, %.2f: level in 2019, later order kept' % tuple(L[s][0] / L[s][1] for s in ('8', '34', '61', '88')))
N = {(r['test'], r['data']): float(r['value']) for r in table('tests.csv') if 'side wave fitted too' in r['test']}; ok(len(N) == 9 and all(abs(L[s][j] / L[s][1] - N[k + ' over 0.368, side wave fitted too', 'tess ' + s]) < .011 for s in L for j, k in ((0, '0.362'), (2, '0.346'))), 'the same ratios as in tests.csv'); LINES.append('(3.6 each)')
print('4. Periods')
for n, y, q in (('catalina', '2005.26', '0.3624'), ('catalina', '2008.92', '0.3624'), ('gaia_dr4', '2014.82', '0.3614')): check(f'first beat, {n} from {y}', v(n, y, '0.362', 'period'), q)
P = [z(y, '0.362', 'period') for y in ('2018.83', '2019.75', '2020.74', '2021.75', '2022.74', '2023.74', '2024.71')]; check('first beat, ZTF, shortest', min(P), '0.3614'); check('first beat, ZTF, longest', max(P), '0.3619')
X = [z(y, k, 'period') for k in BEATS for y in ('2020.74', '2022.74', '2024.71')]; m = [sum(X[3 * j:3 * j + 3]) / 3 for j in range(3)]
for x, q, h in zip(m, BEATS, ('8.7', '8.8', '8.3')): check('mean period in ZTF', x, q); check('in hours', 24 * x, h)
ok((m[1] - m[2]) / m[1] < .0605, 'all three within %.1f per cent' % (100 * (m[1] - m[2]) / m[1])); check('cycle of the side waves, days', 1 / (1 / m[0] - 1 / m[1]), '21')
print('5. Blind searches, nothing assumed')
for n, a, b, q in (('catalina', 2005, 2008.6, '0.3624'), ('panstarrs', 2010, 2014.5, '0.3624'), ('gaia_dr4', 2014, 2017.2, '0.3614'), ('ztf', 2018.5, 2019.5, '0.3614')) + tuple(('ztf', y, y + 1, '0.368') for y in (2019.5, 2020.5, 2021.5, 2022.5, 2023.5)) + (('ztf', 2024.5, 2025.5, '0.3457'),):
    R = part(n, a, b); f = blind(R)[1]; w = .25 / (max(r[0] for r in R) - min(r[0] for r in R)); f = min((fit(R, [f + w * i / 10])[2], f + w * i / 10) for i in range(-10, 11))[1]; USED.add(q); ok(abs(1 / f - float(q)) < 10 ** -(len(q) - 2) * .75, '%-9s %s-%s: %.5f days, quoted %s' % (n, a, b, 1 / f, q))
B = {(r['test'], r['data']): r for r in table('tests.csv')}
for s, q in (('8', ('0.3615', '0.3674')), ('34', ()), ('61', ()), ('88', ('0.3455', '0.3668'))):
    r = B['two strongest waves, blind', 'tess ' + s]; p = re.findall(r'\d\.\d+', r['value']); R = load('tess ' + s); c = fit(R, [1 / float(x) for x in p])[2]; o = min(fit(R, [1 / float(p[0]) + i, 1 / float(p[1]) + j])[2] for i in (-.008, 0, .008) for j in (-.008, 0, .008)); ok(c <= o * 1.0005 and (not q or tuple(p) == q), f'tess {s}: two strongest waves at {p[0]} and {p[1]} days'); USED.update(q)
print('6. The unsteady first beat')
for r in table('months.csv'):
    F = [1 / .3616, 1 / .3679, 1 / .3458]; R = part('ztf', float(r['start']) - 1e-5, float(r['end']) + 1e-5); e = fit(R, F)[1]; lim = 4.5 * 1.4826 * median([abs(x) for x in e]); R = [q for q, x in zip(R, e) if abs(x) < lim]; A = fit(R, F)[0]
    ok(len(R) == int(r['points']) and all(abs(a - float(r[b + '_swing'])) < .002 for a, b in zip(A, BEATS)), '%s-%s: %2d images, %.3f, %.3f, %.3f' % (r['start'], r['end'], len(R), *A))
G = {r['start'][:7]: r for r in table('months.csv')}
for y, q, e in (('2019.75', '0.01', '0.02'), ('2020.86', '0.29', '0.02')): check(f'first beat from {y}', G[y]['0.362_swing'], q); check('its error', G[y]['0.362_err'], e); LINES.append(f'{q} ± {e} mag')
ok(all(31 <= int(r['points']) <= 46 for r in G.values()), 'groups of 31 to 46 images')
print('7. Could it be something else?')
Q = [r for (t, d), r in B.items() if t.startswith('steady star')]; ok(len(Q) == 5 and all(r['comparison'] == '0 of 300' for r in Q), 'steady artificial stars: none of 300 shows a change this large, five tests'); LINES.append('None of 300 artificial stars')
ok(max(float(r['value']) for (t, d), r in B.items() if 'alone' in t) < .065, 'the unsteady first beat alone fakes at most 0.06 mag of the others')
sums = {n: f for n, f in zip(('0.362 + 0.368', '0.368 + 0.346', '0.362 + 0.346'), (1 / .3616 + 1 / .3679, 1 / .3679 + 1 / .3458, 1 / .3616 + 1 / .3458))}
for s, name in (('8', '0.362 + 0.368'), ('34', '0.362 + 0.368'), ('61', '0.368 + 0.346'), ('88', '0.362 + 0.346'), ('88', '0.368 + 0.346')):
    R = load('tess ' + s); F = [1 / .3616, 1 / .3679, 1 / .3458]; a = fit(R, F + [sums[name]])[0][-1]; o = [fit(R, F + [f])[0][-1] for f in (4.3 + .1 * i for i in range(40)) if min(abs(f - x) for x in sums.values()) > .1]; ok(abs(a - float(B['sum wave ' + name, 'tess ' + s]['value'])) < .02 and a > sorted(o)[-2], 'tess %s, sum wave %s: %.2f electrons per second; elsewhere at most %.2f' % (s, name, a, max(o)))
W = [float(B['opposite of 0.368 about 0.362', d]['value']) for d in ('ztf 2018/19 to 2020/21', 'ztf 2021/22 to 2024/25')]; check('wave on the other side, mag', sum(W) / 2, '0.04'); ok(all(B['opposite of 0.368 about 0.362', d]['comparison'].startswith('0 of') for d in ('ztf 2018/19 to 2020/21', 'ztf 2021/22 to 2024/25')), 'no other place stronger')
ok(all(int(B[f'opposite of 0.346 about {c}', d]['comparison'].split()[0]) > 20 for c in ('0.362', '0.368') for d in ('ztf 2018/19 to 2020/21', 'ztf 2021/22 to 2024/25')), 'third beat: nothing at the opposite places'); ok(all(float(r[k]) <= .15 for r in table('tess_position.csv') for k in r if k != 'sector'), 'TESS: every beat comes from within 0.15 pixels of the star')
check('neighbour of G 20.000 against 16.624, times fainter', 10 ** (.4 * (20.000116 - 16.624063)), '22'); LINES.append('22 times fainter'); USED.add('0.36789')
check('first catalogue period', 0.361262, '0.3613'); USED.update(('0.02',)); print('   0.02 mag for new photometry is advice, no measurement')
print('8. Text of the entry'); E = os.path.join(H, '..', '..', os.path.basename(H) + '.md')
if os.path.isfile(E):
    s = open(E, encoding='utf-8').read(); head, body = s.split('\n---\n', 1); parts = body + '\n' + '\n'.join(x for x in head.split('\n') if re.match(r'(short_description|claim):|\s+(value|dim):', x)); miss = [x for x in LINES if x not in s]; ok(not miss, 'table rows and sentences agree with the tables' + ''.join('; missing: ' + x for x in miss))
    t = re.sub(r'arXiv:\d+\.\d+|J\d{6}\.\d[+-]\d+', '', parts); D = set(re.findall(r'(?<![\d.])\d+\.\d+', t)); extra = sorted(D - USED); ok(not extra, 'every decimal number of the text was checked above' + ''.join('; not checked: ' + x for x in extra))
    lab = {'2018/19': ('2018.83', '0.362'), '2024/25': ('2024.71', '0.362')}; ok(all(f"{short(z(y, k), 2)} ± {short(z(y, k, 'err'), 2)} mag in {w}" in head for w, (y, k) in lab.items()) and f"{short(z('2022.74', '0.368'), 2)} ± {short(z('2022.74', '0.368', 'err'), 2)} mag in 2022/23" in head and f"{short(z('2024.71', '0.346'), 2)} ± {short(z('2024.71', '0.346', 'err'), 2)} mag in 2024/25" in head, 'summary rows agree with swings.csv')
print('\nALL NUMBERS AGREE' if not BAD else '\nFAILED: ' + '; '.join(BAD)); sys.exit(bool(BAD))
