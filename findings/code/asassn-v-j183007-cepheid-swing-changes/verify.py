"""Recomputes every quoted number from the tables in this folder and looks it up in the text of the entry. Python standard library only, some seconds.
python3 verify.py     stops with an error if a number or its wording differs"""
import csv, math, os, sys
from operator import mul
H = os.path.dirname(os.path.abspath(__file__)); BAD, TEXT = [], []; P, T0, TAU = 5.2306, 57000.0, 2 * math.pi
dot = lambda a, b: sum(map(mul, a, b)); year = lambda t: 2000 + (t - 51544.5) / 365.25; table = lambda n: list(csv.DictReader(open(os.path.join(H, n), newline='')))
def median(x): s = sorted(x); n = len(s); return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
def solve(A, b):
    n = len(b); M = [list(A[i]) + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(i + 1, n): f = M[r][i] / M[i][i]; M[r] = [a - f * c for a, c in zip(M[r], M[i])]
    x = [0.0] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - dot(M[i][i + 1:n], x[i + 1:])) / M[i][i]
    return x
def lsq(X, y): A = [[dot(u, v) for v in X] for u in X]; r = [dot(u, y) for u in X]; s = solve(A, r); return s, dot(y, y) - dot(s, r)
def check(what, value, digits, quoted, text=None):
    """value rounded to digits must equal quoted; text: how the entry writes it ('' = not in the entry)"""
    good = f'{value:.{digits}f}' == quoted; print(f'  {"ok " if good else "BAD"} {what}: {value:.{digits + 1}f}  quoted {quoted}'); BAD.extend([] if good else [what]); TEXT.append(quoted if text is None else text)
def true(what, good, *text): print('  ok ' if good else '  BAD', what); BAD.extend([] if good else [what]); TEXT.extend(text)
def light(n, key, keep=lambda r: True): return [(float(r['mjd_sun']), float(r['mag']), r[key]) for r in table(n) if keep(r)]
def columns(Q, freqs): t = [q[0] for q in Q]; c = [q[2] for q in Q]; O = [[1. if x == f else 0. for x in c] for f in sorted(set(c))]; return O + [[w(TAU * f * (x - T0)) for x in t] for f in freqs for w in (math.cos, math.sin)], len(O)
def fit(Q, freqs): X, n = columns(Q, freqs); s, chi = lsq(X, [q[1] for q in Q]); return s, chi, X, n
def clip(Q, freqs, rounds):
    G = Q
    for _ in range(rounds):
        s, _, _, n = fit(G, freqs); X, _ = columns(Q, freqs); r = [q[1] - dot(s, z) for q, z in zip(Q, zip(*X))]; near = [abs(v) for q, v in zip(Q, r) if q in G]; lim = 4 * 1.4826 * median(near) + (.003 if rounds == 4 else 0); G = [q for q, v in zip(Q, r) if abs(v) < lim]
    return G
def season(Q, a, b):
    k = [q for q in Q if a <= year(q[0]) < b]; few = {f for f in {q[2] for q in k} if sum(q[2] == f for q in k) < 5}; k = clip([q for q in k if q[2] not in few], [1 / P], 4); s, chi, _, n = fit(k, [1 / P]); return 2 * math.hypot(s[n], s[n + 1]), math.atan2(s[n + 1], s[n]) / TAU % 1, len(k)
band = lambda b: lambda r: r['band'] == b
L = {'ASAS-3 V': light('asas3.csv', 'field'), 'ASAS-SN V': light('asassn.csv', 'camera', band('V')), 'ASAS-SN g': light('asassn.csv', 'camera', band('g')), 'Gaia G': light('gaia_dr4.csv', 'band', band('g')), 'Gaia BP': light('gaia_dr4.csv', 'band', band('bp')), 'Gaia RP': light('gaia_dr4.csv', 'band', band('rp')),
     'Bochum r': light('bochum.csv', 'band', lambda r: r['band'] == 'r' and r['object'] == 'star'), 'Bochum i': light('bochum.csv', 'band', lambda r: r['band'] == 'i' and r['object'] == 'star'),
     'comparison star, ASAS-3 V': light('asas3_comparison.csv', 'field'), 'comparison star, ASAS-SN V': light('asassn_comparison.csv', 'camera', band('V')), 'comparison star, ASAS-SN g': light('asassn_comparison.csv', 'camera', band('g'))}

print('1. Swing by season: swings.csv recomputed')
W = {'Gaia': ((2014.6, 2015.9), (2017.6, 2017.88), (2018.1, 2018.7), (2019.1, 2019.8)), 'Bochum': ((2010.6, 2010.8), (2013.4, 2013.7), (2014.6, 2014.8), (2017.5, 2017.9), (2018.2, 2018.7))}; half = [(y + h, y + h + .5) for y in range(2001, 2027) for h in (0, .5)]; S = {}; worst = 0
for r in table('swings.csv'):
    n = r['light curve']; S.setdefault(n, []).append((float(r['year']), float(r['swing']), float(r['error']), float(r['faintest_at_phase'])))
    if n in L: a, b = [w for w in (W.get(n.split()[0], half)) if w[0] <= float(r['year']) < w[1]][0]; A, ph, m = season(L[n], a, b); worst = max(worst, abs(A - float(r['swing'])), abs(m - int(r['nights or images'])))
true('%d seasons, largest difference %.5f mag' % (sum(map(len, S.values())), worst), worst < .0002)
def at(n, y): return min(S[n], key=lambda q: abs(q[0] - y))
for n, y, v, e, t in (('ASAS-SN V', 2017.3, '0.26', '0.01', '0.26 ± 0.01 (2017)'), ('ASAS-SN g', 2020.6, '0.24', '0.01', '0.24 ± 0.01 (2020)'), ('ASAS-SN g', 2024.65, '0.25', '0.01', '0.25 ± 0.01 (2024)'), ('ASAS-SN V', 2018.28, '0.05', '0.01', '0.05 ± 0.01 (2018)'), ('ASAS-SN g', 2022.31, '0.04', '0.01', '0.04 ± 0.01 (2022)'), ('ASAS-SN g', 2026.31, '0.06', '0.01', '0.06 ± 0.01 (2026)'),
                      ('Gaia G', 2017.68, '0.18', '0.01', '0.18 ± 0.01 (late 2017)'), ('Gaia G', 2015.28, '0.08', '0.01', '0.08 ± 0.01 (2015)'), ('Gaia G', 2018.33, '0.060', '0.003', '0.060 ± 0.003 (2018)'), ('ASAS-3 V', 2005.33, '0.26', '0.03', '0.26 ± 0.03 (early 2005)'), ('ASAS-3 V', 2008.68, '0.32', '0.04', '0.32 ± 0.04 (late 2008)'), ('ASAS-3 V', 2002.55, '0.04', '0.04', '0.04 ± 0.04 (2002)'), ('ASAS-3 V', 2006.35, '0.05', '0.02', '0.05 ± 0.02 (2006)'),
                      ('Bochum i', 2013.5, '0.24', '0.01', '0.24 ± 0.01 (2013)'), ('Bochum i', 2017.65, '0.19', '0.01', '0.19 ± 0.01 (2017)'), ('Bochum i', 2010.7, '0.05', '0.01', '0.05 ± 0.01 (2010)'), ('Bochum i', 2014.7, '0.04', '0.02', '0.04 ± 0.02 (2014)'), ('Bochum i', 2018.45, '0.05', '0.01', '0.05 ± 0.01 (2018) | too few nights')):
    d = len(v) - 2; q = at(n, y); check(f'{n} {y}', q[1], d, v, t); check('   its error', max(q[2], .005) if e == '0.01' else q[2], d, e, '')
q = [x[1] for n in ('ASAS-SN V', 'ASAS-SN g') for x in S[n]]; f = [max(x[1] for x in S[n]) / min(x[1] for x in S[n]) for n in ('ASAS-SN V', 'ASAS-SN g')]; print('  loudest over quietest in ASAS-SN: %.1f (V), %.1f (g)' % tuple(f)); true('about five', all(4.5 < x < 6 for x in f), 'a factor of about five')
true('Gaia: a factor of three', round(at('Gaia G', 2017.68)[1] / at('Gaia G', 2018.33)[1]) == 3, 'from 0.18 mag in late 2017 to 0.06 in 2018'); c = max(x[1] for n in ('comparison star, ASAS-SN V', 'comparison star, ASAS-SN g') for x in S[n]); true('steady star in ASAS-SN: at most %.3f mag; in ASAS-3 %.2f' % (c, max(x[1] for x in S['comparison star, ASAS-3 V'])), c < .02, 'below 0.02 mag')

print('2. The cycle in each telescope by itself: cycles.csv recomputed at its best values, and a coarse blind search')
ASN = light('asassn.csv', 'camera'); side = lambda p, m, k: [1 / p + j / m for j in range(-k, k + 1)]; Y = {r['telescope']: r for r in table('cycles.csv')}
for name, Q in (('ASAS-3', L['ASAS-3 V']), ('Gaia', L['Gaia G']), ('ASAS-SN', ASN)):
    G = clip(Q, side(5.2305, 1410, 1), 3); r = Y[name]; n = len(G); p, m = float(r['beat_d']), float(r['cycle_d']); c5 = min(fit(G, side(p + e, float(r['cycle_d_shaped']), 2))[1] for e in (-.001, -.0005, 0, .0005, .001)); unit = c5 / (n - len({q[2] for q in G}) - 12); c3 = fit(G, side(p, m, 1))[1]; c1 = min(fit(G, [1 / x])[1] for x in [5.2285 + .0005 * i for i in range(10)]); d = float(r['their_beating_d'])
    c2 = min(fit(G, [1 / x, 1 / x + s / d])[1] for x in [5.228 + .0005 * i for i in range(12)] for s in (1, -1)); print('  %s, %d points, in units of the shaped cycle: steady %.0f, two beats %.0f (beating in %.0f d), cycle %.0f (%.0f d), shaped cycle %.0f' % (name, n, c1 / unit, c2 / unit, d, c3 / unit, m, c5 / unit))
    true('same as cycles.csv', n == int(r['points']) and all(abs(v / unit / float(r[k]) - 1) < .012 for v, k in ((c1, 'left_steady'), (c2, 'left_two_beats'), (c3, 'left_cycle'), (c5, 'left_shaped_cycle'))))
    M = [1 / (1 / 6000 + i / 149 * (1 / 120 - 1 / 6000)) for i in range(150)]; B = min((fit(G, side(x, v, 1))[1], v) for v in M for x in (p - .001, p, p + .001)); true('blind search from 120 to 6,000 d by itself finds %.0f d' % B[1], abs(1 / B[1] - 1 / m) < 1 / 149 * (1 / 120 - 1 / 6000))
for n, t, u in (('ASAS-SN', '1,388 ± 8', '| 1,390 to 1,410 |'), ('Gaia', '1,356 ± 39', 'one swell seen, too few for a cycle'), ('ASAS-3', '1,449 ± 36', '1,449 ± 36')): true(f'{n}: cycle and error', f"{int(Y[n]['cycle_d']):,} ± {Y[n]['error_d']}" == t, u)
true('two beats against one cycle', Y['ASAS-SN']['left_two_beats'] == '2060' and Y['ASAS-SN']['left_cycle'] == '1430' and Y['Gaia']['left_two_beats'] == '209' and Y['Gaia']['left_cycle'] == '107', '2,060 against 1,430', '1,304 nights', '209 against 107', '83 points'); true('their beating: 3.8 years', round(float(Y['ASAS-SN']['their_beating_d']) / 365.25, 1) == 3.8 and round(float(Y['Gaia']['their_beating_d']) / 365.25, 1) == 3.8, 'every 3.8 years')
R = table('trials.csv'); g = lambda n: (float([r for r in R if r['telescope'] == n and r['artificial_star'] == 'star'][0]['gain_from_a_cycle']), [float(r['gain_from_a_cycle']) for r in R if r['telescope'] == n and r['artificial_star'] != 'star']); T = {n: g(n) for n in ('ASAS-3', 'Gaia', 'ASAS-SN')}
for n, (a, b) in T.items(): print('  %s: gain of the star %.0f, highest of %d artificial steady stars %.0f' % (n, a, len(b), max(b)))
true('none of 3,000 comes near', sum(len(b) for a, b in T.values()) == 3000 and all(a > 2 * max(b) for a, b in T.values()), 'None of 3,000 artificial steady stars'); true('the steady star shows no cycle', all(float(r['gain_from_a_cycle']) < 20 for r in R if r['telescope'].startswith('comparison')))

def bump(Q):
    """one swell in early 2017 that never repeats, on top of a steady wave"""
    X, n = columns(Q, [1 / P]); g = [math.exp(-((year(q[0]) - 2017.25) / (.8 if year(q[0]) < 2017.25 else .3)) ** 2 / 2) for q in Q]; X += [[a * b for a, b in zip(X[n + i], g)] for i in (0, 1)]; return lsq(X, [q[1] for q in Q])[1]
G = clip(L['Gaia G'], side(5.2305, 1410, 1), 3); a, b = bump(G), fit(G, side(float(Y['Gaia']['beat_d']), float(Y['Gaia']['cycle_d']), 1))[1]; true('Gaia alone: one swell that never repeats leaves %.4f, a cycle %.4f' % (a, b), a < 1.05 * b)
V8, G8 = at('ASAS-SN V', 2018.28)[1], at('ASAS-SN g', 2018.39)[1]; true('spring 2018 in V and g: %.3f and %.3f mag' % (V8, G8), f'{V8:.3f} {G8:.3f}' == '0.048 0.044')

print('3. One cycle for all, 2001 to 2026')
J = [(float(r['chi2']), int(r['cycle_d'])) for r in table('joint.csv') if r['light curves'] == 'all']; JS = [(float(r['chi2']), int(r['cycle_d'])) for r in table('joint.csv') if r['light curves'] != 'all']; b = min(J)[1]; true('best common cycle %d d; ASAS-SN alone %d d with the same shape' % (b, min(JS)[1]), b == 1430 and 1400 <= min(JS)[1] <= 1410, '1,430 days', '1,390 to 1,410 days'); check('in years', b / 365.25, 1, '3.9', '3.9 years')
C = [(float(r['year']), float(r['swing_all'])) for r in table('curve.csv')]; up = [C[i][0] for i in range(1, len(C) - 1) if C[i][1] > C[i - 1][1] and C[i][1] >= C[i + 1][1] and C[i][1] > .15]; lo = [C[i][0] for i in range(1, len(C) - 1) if C[i][1] < C[i - 1][1] and C[i][1] <= C[i + 1][1] and C[i][1] < .06]; print('  loudest', up, '\n  quietest', lo)
fall = min(l for l in lo if l > up[0]) - up[0]; check('fall, years', fall, 1, '1.5', '1.5 years'); check('rise, years', b / 365.25 - fall, 1, '2.4', '2.4 years'); true('next: about September 2028; last low in spring 2026', any(2028.6 <= u <= 2028.8 for u in up) and any(2026.2 <= l <= 2026.4 for l in lo), 'autumn of 2028', 'low in 2026'); true('seven maxima from 2001 to 2026, that of 2013 seen by Bochum only', sum(2001 < u < 2026.9 for u in up) == 7 and sum(2009.8 < u < 2014.6 for u in up) == 1 and max(year(q[0]) for q in L['ASAS-3 V']) < 2009.8 and min(year(q[0]) for q in L['Gaia G']) > 2014.6, 'rests on Bochum alone')

lag = lambda n, loud, quiet: (at(n, quiet)[3] - at(n, loud)[3] + .5) % 1 - .5; G = [lag('ASAS-SN V', 2017.3, 2018.28), lag('ASAS-SN g', 2020.6, 2022.31), lag('ASAS-SN g', 2024.65, 2026.31), lag('Gaia G', 2017.68, 2018.33)]; print('  quiet minus loud, in beats:', ['%.2f' % x for x in G]); true('late by about 0.1 beats, half a day', all(.08 <= x <= .135 for x in G) and .4 < sum(G) / 4 * P < .65, 'a tenth of a beat', 'half a day')

D = [(at('Bochum i', y)[1], at('Bochum i', y)[2], min(C, key=lambda q: abs(q[0] - at('Bochum i', y)[0]))[1]) for y in (2010.7, 2013.5, 2014.7, 2017.65, 2018.45)]; k = sum(a * c / e / e for a, e, c in D) / sum(c * c / e / e for a, e, c in D); x2 = sum(((a - k * c) / e) ** 2 for a, e, c in D); print('  Bochum i against the common cycle, which was fitted without it:', ['%.3f / %.3f' % (a, k * c) for a, e, c in D], 'one size factor %.2f, chi-square %.1f' % (k, x2)); true('chi-square of Bochum below 9.5 for 4 degrees of freedom', x2 < 9.5, 'left out of the fit')

print('4. TESS')
A = {}
for s in ('80', '92'):
    q = [r for r in table('tess.csv') if r['sector'] == s]; t = [float(r['mjd_sun']) for r in q]; cut = [0] + [i for i in range(1, len(t)) if t[i] - t[i - 1] > .8] + [len(t)]
    for ap in ('flux_r15', 'flux_r25', 'flux_r35'):
        y = [float(r[ap]) for r in q]; w = [False] * len(t); X = []
        for a, b in zip(cut, cut[1:]):
            if b - a >= 20: w[a:b] = [True] * (b - a); m = sum(t[a:b]) / (b - a); X += [[1. if a <= i < b else 0. for i in range(len(t))], [(t[i] - m) if a <= i < b else 0. for i in range(len(t))]]
        n = len(X); X += [[f(TAU * k * (x - T0) / P) for x in t] for k in (1, 2, 3) for f in (math.cos, math.sin)]; use = w[:]
        for _ in range(4): I = [i for i, u in enumerate(w) if u]; c = lsq([[x[i] for i in I] for x in X], [y[i] for i in I])[0]; r = [y[i] - dot(c, z) for i, z in enumerate(zip(*X))]; lim = 4 * 1.4826 * median([abs(r[i]) for i in I]); w = [u and abs(v) < lim for u, v in zip(use, r)]
        A[s, ap] = 2 * math.hypot(c[n], c[n + 1])
f = [1 - A['92', a] / A['80', a] for a in ('flux_r15', 'flux_r25', 'flux_r35')]; print('  swing, electrons per second:', {k: round(v) for k, v in A.items()}, 'fall', ['%.2f' % x for x in f]); check('fall from July 2024 to May 2025', f[1], 2, '0.28', '28%'); near = lambda y: min(C, key=lambda q: abs(q[0] - y))[1]; print('  the common cycle falls by %.2f between the same dates' % (1 - near(2025.38) / near(2024.50))); g = 1 - at('ASAS-SN g', 2025.35)[1] / at('ASAS-SN g', 2024.65)[1]; true('ASAS-SN between its nearest seasons: %.2f' % g, abs(g - f[1]) < .05, 'as in ASAS-SN')

print('4b. Velocities of Gaia DR4')
R = [tuple(map(float, r.values())) for r in table('gaia_dr4_velocity.csv')]; K = [r for r in R if r[3] == 0]; Z = [(float(r['year']), float(r['swing_all'])) for r in table('curve.csv')]; big = max(z[1] for z in Z); size = lambda t: min(Z, key=lambda z: abs(z[0] - year(t)))[1] / big; X = {}
for lab, w in (('steady', lambda t: 1.), ('like the light', size)): X[lab] = lsq([[1 / r[2] for r in K]] + [[w(r[0]) * f(TAU * (r[0] - T0) / P) / r[2] for r in K] for f in (math.cos, math.sin)], [r[1] / r[2] for r in K])[1]
loud = [r[1] for r in R if 2017.6 < year(r[0]) < 2017.7]; low = [r[1] for r in R if year(r[0]) > 2018]; print('  %d velocities, %d without a flag; chi-square of steady motion %.0f, of motion like the light %.0f; August 2017 %.1f to %.1f, 2018 %.1f to %.1f km/s' % (len(R), len(K), X['steady'], X['like the light'], min(loud), max(loud), min(low), max(low)))
true('velocities', (len(R), len(K), len(loud), len(low)) == (25, 23, 16, 4) and X['like the light'] < X['steady'] / 3, "Gaia's 25 public velocities, four of them from 2018")

print('5. The neighbour')
N = [(float(r['mjd_sun']), float(r['mag']), 'g') for r in table('gaia_dr4_neighbour.csv')]; m = sum(q[1] for q in N) / len(N); sd = math.sqrt(sum((q[1] - m) ** 2 for q in N) / len(N)); s, _, _, n = fit(N, [1 / P]); true('steady in Gaia: scatter %.4f mag, swing at the beat %.4f mag' % (sd, 2 * math.hypot(s[1], s[2])), round(sd, 3) == .002 and 2 * math.hypot(s[1], s[2]) < .001, 'steady to 0.002 mag')
R = {r['band']: r for r in table('light_shares.csv')}; fl = lambda v: 10 ** (-.4 * float(v)); both = (median([q[1] for q in L['ASAS-3 V']]) + median([q[1] for q in L['ASAS-SN V']])) / 2; check('V of both stars', both, 2, R['V']['both_mag'], ''); x = {b: fl(R[b]['neighbour_mag']) / (fl(R[b]['neighbour_mag']) + fl(R[b]['star_mag'])) for b in ('g', 'TESS', 'G')}; x['V'] = fl(R['V']['neighbour_mag']) / fl(R['V']['both_mag']); print('  share of the neighbour in the light:', {k: round(v, 2) for k, v in x.items()})
true('45% in V, 60% in g, 13% in TESS light', abs(x['V'] - .45) < .025 and abs(x['g'] - .6) < .025 and abs(x['TESS'] - .13) < .006, 'about 45% of the light in V, 60% in g and 13% in TESS')
def own(sw, share): a = 1 - share; h = (10 ** (.2 * sw) - 10 ** (-.2 * sw)) / (10 ** (.2 * sw) + 10 ** (-.2 * sw)); return 2.5 * math.log10((a + h) / (a - h))
v = [own(at('ASAS-SN V', y)[1], x['V']) for y in (2017.3, 2018.28)]; print('  the star alone in V: %.2f mag in 2017, %.2f in 2018' % tuple(v)); true('0.09 to 0.5 mag', round(v[0], 1) == .5 and round(v[1], 2) == .09, '0.09 to 0.5 mag')

print('6. Kind of Cepheid')
K = table('cepheids.csv'); lum = lambda r: float(r['g_mag']) - 1.9 * float(r['bp_rp']) + 5 * math.log10((float(r['parallax_mas']) + .03) / 100); me = [r for r in K if r['gaia_dr4'] == '4152927814080345728'][0]; D = {}
for k in ('1O', 'F'):
    Q = [(math.log10(float(r['period_d'])), lum(r)) for r in K if r['mode'] == k and r is not me]
    for _ in range(8): c = lsq([[1.] * len(Q), [q[0] for q in Q]], [q[1] for q in Q])[0]; r = [q[1] - c[0] - c[1] * q[0] for q in Q]; lim = 3 * 1.4826 * median([abs(a) for a in r]); Q = [q for q, a in zip(Q, r) if abs(a) < lim]
    D[k] = lum(me) - c[0] - c[1] * math.log10(5.2306); print('  %s: %d stars, scatter %.2f mag, our star %.2f mag from their line' % (k, len(Q), math.sqrt(dot(r, r) / len(r)), D[k]))
true('0.1 mag from the overtones, 0.7 mag brighter than fundamental Cepheids', round(abs(D['1O']), 1) == .1 and round(-D['F'], 1) == .7, '0.1 mag', '0.7 mag'); true('Gaia DR4 calls it fundamental', me['mode'] == 'F')
TEXT += ['5.23-day beat', '"5.2306 days"', 'ASAS-SN (2015-2026)', 'ASAS-3 (2001-2009)', '1,450 ± 40 days', 'about 1,400 days', '9.4 arcsec', 'between 120 and 6,000 days', '2.7 arcminutes', '(3.4 years', '5.02 days', '3.3 and 14.5 years']; true('years of the light curves', [int(year(min(q[0] for q in Q))) for Q in (ASN, L['ASAS-3 V'], L['Gaia G'])] == [2015, 2001, 2014] and [int(year(max(q[0] for q in Q))) for Q in (ASN, L['ASAS-3 V'], L['Gaia G'])] == [2026, 2009, 2019])
E = os.path.join(H, '..', '..', os.path.basename(H) + '.md')
if os.path.exists(E): text = open(E, encoding='utf-8').read(); miss = [q for q in TEXT if q and q not in text]; BAD += ['not in the entry: ' + q for q in miss]; print('%d quoted strings looked up in the entry, %d missing' % (len([q for q in TEXT if q]), len(miss)))
print('ALL GOOD' if not BAD else 'PROBLEMS: ' + '; '.join(BAD)); sys.exit(bool(BAD))
