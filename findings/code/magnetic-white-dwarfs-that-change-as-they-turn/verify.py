#!/usr/bin/env python3
"""Recomputes the numbers quoted in the entry from the tables in this folder. Standard library only, about a minute.
1 SDSS J1630+2724  2 CSO 572  3 WD J1838-4113  4 the seven pairs  5 spectrum of J0452-0228. Ends with exit code 1 if a number is not reproduced"""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__)); TAU = 2*math.pi; BAD = []; N = 0
def rd(f): return list(csv.DictReader(open(os.path.join(H, f))))
def same(what, value, quoted, tolerance):
    global N; N += 1
    if abs(value-quoted) > tolerance: BAD.append('%s: %.5g here, %.5g quoted' % (what, value, quoted))
def solve(A, b):
    n = len(b); M = [list(r)+[x] for r, x in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(n):
            if k != i: q = M[k][i]/M[i][i]; M[k] = [a-q*c for a, c in zip(M[k], M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
def least(X, y, w):
    """weighted least squares: coefficients, covariance, chi-square"""
    n = len(X[0]); A = [[sum(c*r[i]*r[j] for r, c in zip(X, w)) for j in range(n)] for i in range(n)]; b = [sum(c*r[i]*v for r, v, c in zip(X, y, w)) for i in range(n)]
    c = solve(A, b); C = [solve(A, [float(i == j) for i in range(n)]) for j in range(n)]; return c, C, sum(q*(v-sum(a*d for a, d in zip(c, r)))**2 for r, v, q in zip(X, y, w))
def wave(P, f, T=59000.):
    """one wave: mean, half swing, its error, phase of the peak, chi-square"""
    X = [(1., math.cos(TAU*f*(t-T)), math.sin(TAU*f*(t-T))) for t, _, _ in P]; c, C, x2 = least(X, [y for _, y, _ in P], [1/e**2 for _, _, e in P]); a = math.hypot(c[1], c[2]); s = max(1, x2/(len(P)-3))
    return c[0], a, math.sqrt(s*(c[1]**2*C[1][1]+c[2]**2*C[2][2]+2*c[1]*c[2]*C[1][2]))/a, math.atan2(c[2], c[1])/TAU % 1, x2/s, s
def points(files, key):
    o = {}
    for r in [r for f in files for r in rd(f)]: o.setdefault(r['star'], {}).setdefault(r[key], []).append((float(r['bjd_tdb_minus_2400000.5']), float(r['flux_microjansky']), float(r['error'])))
    return o
ZTF, GAIA = points(['ztf_points_two_stars.csv', 'ztf_points_pairs.csv'], 'filter'), points(['gaia_points.csv'], 'band')
EXP = {r['exposure']: r for r in rd('exposures.csv')}
def spectra(f):
    o = {}
    for r in rd(f): o.setdefault(r['exposure'], []).append((float(r['wavelength_angstrom']), float(r['flux']), float(r['error'])))
    return o
def strength(S, line, sides):
    """equivalent width in Angstrom between two wavelengths, against a straight line through the side bands; the error includes 0.6 percent of the width for the level of that line"""
    x0 = sum(line)/2; c = [p for p in S if any(a < p[0] < b for a, b in sides)]; q, _, x2 = least([(1., (w-x0)/300) for w, _, _ in c], [f for _, f, _ in c], [1/e**2 for _, _, e in c]); m = lambda w: q[0]+q[1]*(w-x0)/300
    g = max(1, math.sqrt(x2/len(c))); k = [i for i in range(1, len(S)-1) if line[0] < S[i][0] < line[1]]; E = v = 0
    for i in k: d = (S[i+1][0]-S[i-1][0])/2; E += d*(1-S[i][1]/m(S[i][0])); v += (d*S[i][2]/m(x0))**2
    return E, math.hypot(math.sqrt(v)*g, .006*(line[1]-line[0]))
def refine(star, f, half, n=61):
    """best single period of all ZTF colours together near a known one"""
    B = {b: P for b, P in ZTF[star].items() if len(P) > 30}; s = {b: wave(P, f)[5] for b, P in B.items()}; tot = {}
    for j in range(n): x = f-half+2*half*j/(n-1); tot[x] = sum(wave(P, x)[4]*wave(P, x)[5]/s[b] for b, P in B.items())
    return min(tot, key=tot.get)

print('1. SDSS J1630+2724'); s = 'SDSS J1630+2724'; f = refine(s, 24/14.85447, 4e-5, 41); print('   turn %.4f h (ZTF, g, r and i together)' % (24/f)); same('J1630 period', 24/f, 14.8545, .0003)
GROUPS = [((6110, 6260), [(5980, 6090), (6275, 6390)]), ((6440, 6580), [(6300, 6420), (6620, 6780)]), ((6830, 6970), [(6620, 6800), (7000, 7150)])]; W = {}
for x, S in spectra('spectra_j1630.csv').items():
    q = [strength(S, *g) for g in GROUPS]; W[x] = (sum(a for a, _ in q), math.sqrt(sum(b*b for _, b in q)), (float(EXP[x]['middle_bjd_tdb_minus_2400000.5'])-59000)*f % 1); print('   %-14s %s UT  phase %.2f  H-alpha, three groups together %5.1f +- %.1f A' % (EXP[x]['instrument'], EXP[x]['middle_utc'], W[x][2], W[x][0], W[x][1]))
def mean(k): w = [1/W['1630-%d' % i][1]**2 for i in k]; return sum(a*W['1630-%d' % i][0] for a, i in zip(w, k))/sum(w), sum(w)**-.5
X7 = {x: strength(S, (7425, 7485), [(7330, 7410), (7500, 7560)]) for x, S in spectra('spectra_j1630.csv').items()}
def seven(k): w = [1/X7['1630-%d' % i][1]**2 for i in k]; return sum(a*X7['1630-%d' % i][0] for a, i in zip(w, k))/sum(w), sum(w)**-.5
print('   weak dip at 7455 A on the dark side: SDSS 2003 %.1f +- %.1f, BOSS 7 July 2011 %.1f +- %.1f, DESI %.1f +- %.1f A' % (*seven([1, 2, 3]), *seven([4, 5]), *seven([11])))
print('   means: 2 July 2003 %.1f +- %.1f; 7 July 2011 %.1f +- %.1f; 8 July %.1f +- %.1f; 9 July %.1f +- %.1f' % (*mean([1, 2, 3]), *mean([4, 5]), *mean([6, 7, 8]), *mean([9, 10])))
E = [W['1630-%d' % i] for i in range(1, 13)]
for i, v in ((3, -2.4), (4, 5.8), (5, 69.5), (6, 56.1), (7, 52.7), (8, 51.0), (9, 54.6), (10, 10.0), (11, 72.3)): same('J1630 H-alpha %d' % (i+1), E[i][0], v, 1.5)
same('largest value in 2003, zero or below', max(e[0] for e in E[:3]) > 0, 0, 0); same('dark-side phases', E[0][2], .88, .01); same('', E[4][2], .98, .01); same('DESI phase', E[10][2], .79, .01); same('strong phases, first', E[8][2], .19, .01); same('strong phases, last', E[7][2], .60, .01); same('SDSS-V phase', E[11][2], .44, .01)
g, r = wave(ZTF[s]['g'], f), wave(ZTF[s]['r'], f); print('   blue-green light peaks at phase %.2f, half swing %.1f %%' % (g[3], 100*g[1]/g[0])); same('g peak', g[3], .90, .01)

print('2. CSO 572'); s = 'CSO 572'; f = refine(s, 24/2.901632, 8e-6, 41); print('   turn %.5f h' % (24/f)); same('CSO 572 period', 24/f, 2.90163, .00002); same('red half swing', 100*wave(ZTF[s]['r'], f)[1]/wave(ZTF[s]['r'], f)[0], 5.2, .1)
def dip(S, a, b, sides):
    """centre of the deepest dip between a and b after a 25 Angstrom running mean, weighted by depth within 30 Angstrom"""
    c = [p for p in S if any(x < p[0] < y for x, y in sides)]; q, _, _ = least([(1., (w-7000)/300) for w, _, _ in c], [v for _, v, _ in c], [1.]*len(c)); L = [(w, 1-v/(q[0]+q[1]*(w-7000)/300)) for w, v, _ in S if a < w < b]
    M = [(w, sum(d for x, d in L if abs(x-w) <= 12.5)/max(1, sum(1 for x, _ in L if abs(x-w) <= 12.5))) for w, _ in L]; x0 = max((p for p in M if a+12 < p[0] < b-12), key=lambda p: p[1])[0]; k = [(w, max(d, 0)) for w, d in M if abs(w-x0) < 30]; return sum(w*d for w, d in k)/(sum(d for _, d in k) or 1e-9)
C = {}
for x, S in spectra('spectra_cso572.csv').items():
    C[x] = strength(S, (7050, 7115), [(6960, 7040), (7130, 7250)])+strength(S, (6060, 6340), [(5920, 6040), (6360, 6600)])+(dip(S, 7330, 7480, [(7230, 7320), (7490, 7560)]), dip(S, 6760, 6880, [(6650, 6750), (6900, 7030)]), (float(EXP[x]['middle_bjd_tdb_minus_2400000.5'])-59000)*f % 1)
    print('   %-5s %s UT  phase %.2f  dip at 7083 A %4.1f +- %.1f A, trough at 6200 A %5.1f +- %.1f A' % (EXP[x]['instrument'], EXP[x]['middle_utc'], C[x][6], *C[x][:4]) + (', dips centred at %.0f and %.0f A' % C[x][4:6] if EXP[x]['instrument'] == 'BOSS' else ''))
d = C['572-5']; b = [C['572-%d' % i] for i in range(1, 5)]; same('7083 in DESI', d[0], 9.3, .3); same('6200 in DESI', d[2], 39.4, 1.5); same('7083 in BOSS, largest', max(q[0] for q in b), 2.7, .3); same('7083 in BOSS, smallest', min(q[0] for q in b), -1.9, .3); same('6200 in BOSS, largest', max(q[2] for q in b), 6.1, 1.5)
same('first dip', b[0][4], 7445, 6); same('last dip', b[3][4], 7399, 6); same('first dip near 6800', b[0][5], 6843, 6); same('last dip near 6800', b[3][5], 6798, 6); m = (float(EXP['572-4']['middle_bjd_tdb_minus_2400000.5'])-float(EXP['572-1']['middle_bjd_tdb_minus_2400000.5']))*1440; print('   from the first to the last BOSS exposure %.0f minutes' % m); same('minutes', m, 49, .6); same('DESI phase', d[6], .29, .02); same('BOSS phases', b[0][6], .60, .02); same('', b[3][6], .88, .02)

print('3. WD J1838-4113'); P = 2314.0885; f = 86400/P; s = 'WD J1838-4113'; n = len(GAIA[s]['G']); q = wave(GAIA[s]['G'], f, 58000.); T = [float(r['first_bjd_minus_2400000.5']) for r in rd('tess_j1838_sectors.csv')]
best = max((wave(GAIA[s]['G'], 37.3365+k*2e-5, 58000.)[1], 37.3365+k*2e-5) for k in range(-40, 41))[1]; print('   Gaia: %d passages, half swing %.1f +- %.1f %%; best period near the listed one %.2f s = %.3f minutes' % (n, 100*q[1]/q[0], 100*q[2]/q[0], 86400/best, 1440/best)); same('Gaia half swing', 100*q[1]/q[0], 4.8, .2); same('minutes', 1440/best, 38.568, .001)
F = {}
for r in rd('tess_j1838_folded.csv'): F.setdefault(r['sector'], []).append((float(r['phase']), float(r['brightness_electrons_per_second']), float(r['error'])))
ph = [q[3]]
for r in rd('tess_j1838_sectors.csv'):
    c, C2, _ = least([(1., math.cos(TAU*p), math.sin(TAU*p)) for p, _, _ in F[r['sector']]], [y for _, y, _ in F[r['sector']]], [1/e**2 for _, _, e in F[r['sector']]]); a = math.hypot(c[1], c[2]); ph.append(math.atan2(c[2], c[1])/TAU % 1)
    print('   TESS sector %s: found blind at %s +- %s s, false alarm 10^%s; peak at phase %.3f +- %.3f, Gaia %.3f; %.0f sigma' % (r['sector'], r['period_seconds_blind'], r['period_error'], r['log10_false_alarm'], ph[-1], math.sqrt(C2[1][1])/a/TAU, q[3], a/math.sqrt(C2[1][1]))); same('TESS period', float(r['period_seconds_blind']), P, .15)
same('largest shift between Gaia and TESS, turns', max(abs((p-ph[0]+.5) % 1-.5) for p in ph), .02, .02); y = (T[-1]-GAIA[s]['G'][0][0])/365.25; print('   first Gaia to last TESS point: %.1f years' % y); same('years', y, 11.7, .4)

print('4. Seven pairs: a red dwarf with a white dwarf that glows in one colour'); lam = dict(g=4746., r=6436., i=7868.); hot = (lam['r']/lam['g'])**2; print('   hottest possible spot: g/r at most %.2f, r/i at most %.2f (brightness per unit frequency)' % (hot, (lam['i']/lam['r'])**2)); same('limit', hot, 1.84, .005); same('limit r/i', (lam['i']/lam['r'])**2, 1.49, .01)
Q = {r['star']: r for r in rd('pairs.csv')}
for s, r in Q.items():
    f = 24/float(r['period_hours']); A = {b: wave(p, f) for b, p in ZTF[s].items()}; up, dn = r['bright_colour'], r['compared_colour']; low = (A[up][1]-2*A[up][2])/(A[dn][1]+2*A[dn][2]); g = wave(GAIA[s]['G'], f); k = max(((wave(GAIA[s]['G'], f+j*4e-5)[1], f+j*4e-5) for j in range(-60, 61)))[1]
    print('   %s %s h: half swing in ZTF %s %%; pulse %s/%s at least %.1f (2 sigma); Gaia G %.1f %%, %.0f sigma, best at %.4f h' % (s, r['period_hours'], ', '.join('%s %.1f +- %.1f' % (b, 100*A[b][1]/A[b][0], 100*A[b][2]/A[b][0]) for b in A), up, dn, low, 100*g[1]/g[0], g[1]/g[2], 24/k))
    for b in A: same(s+' '+b, 100*A[b][1]/A[b][0], float(r['half_swing_%s_percent' % b]), .15)
    same(s+' ratio', low, float(r['pulse_ratio_at_least']), .15); same(s+' Gaia sigma', g[1]/g[2], float(r['gaia_sigma']), 1); same(s+' Gaia period', 24/k, float(r['period_hours']), .002)
    if low < (hot if up == 'g' else 1.49): BAD.append(s+' does not pass')

print('5. Spectrum of J0452-0228 (SDSS-V)'); S = [(float(r['wavelength_angstrom']), float(r['flux']), float(r['error'])) for r in rd('spectrum_j0452.csv')]; K = [p for p in S if 3750 < p[0] < 5000]; best = None
for mu in range(4270, 4316, 3):
    for sg in range(160, 206, 3):
        c, _, x2 = least([(math.exp(-.5*((w-mu)/sg)**2), 1., (w-4300)/1000) for w, _, _ in K], [v for _, v, _ in K], [1/e**2 for _, _, e in K]); best = min(best or (9e9,), (x2, mu, sg, c[0]))
def level(a, b): k = [p for p in S if a < p[0] < b]; return sum(v/e**2 for _, v, e in k)/sum(1/e**2 for _, _, e in k)
print('   one hump at %d A, full width at half height %.0f A; its light is %.1f times that at 4700 to 6200 A' % (best[1], 2.355*best[2], level(4200, 4400)/level(4700, 6200))); same('hump', best[1], 4292, 4); same('width', 2.355*best[2], 426, 12); same('contrast', level(4200, 4400)/level(4700, 6200), 6.5, .4)
print('   magnetic field if the hump is the 3rd, 2nd or 1st harmonic: %s million gauss' % ', '.join('%.0f' % (1.0710e8/best[1]/n/100) for n in (3, 2, 1)))
for n, v in ((3, 83), (2, 125), (1, 250)): same('field, harmonic %d' % n, 1.0710e8/best[1]/n/100, v, 1.5)

print('ALL QUOTED NUMBERS REPRODUCED (%d comparisons)' % N if not BAD else 'MISMATCH: '+'; '.join(BAD)); raise SystemExit(1 if BAD else 0)
