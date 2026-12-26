"""Recomputes the numbers quoted in the entry from the tables of this folder. Standard library only, a few seconds."""
import csv, math, os, statistics as st
D = os.path.dirname(os.path.abspath(__file__)) + '/'
R = lambda f: list(csv.DictReader(open(D + f)))
bad = []
def check(what, got, lo, hi, f='%.4g'):
    ok = lo <= got <= hi; print(('ok   ' if ok else 'WRONG ') + what + ': ' + f % got)
    if not ok: bad.append(what)
def solve(A, b):
    n = len(b); M = [r[:] + [b[i]] for i, r in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(n):
            if k != i: f = M[k][i] / M[i][i]; M[k] = [x - f * y for x, y in zip(M[k], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]
def wave(t, y, w, P, harm=1):
    """least squares: constant plus harm waves; returns coefficients and weighted sum of squares"""
    X = [[1] + [g(2 * math.pi * h * u / P) for h in range(1, harm + 1) for g in (math.cos, math.sin)] for u in t]; n = len(X[0])
    c = solve([[sum(q * x[i] * x[j] for q, x in zip(w, X)) for j in range(n)] for i in range(n)], [sum(q * x[i] * v for q, x, v in zip(w, X, y)) for i in range(n)])
    return c, sum(q * (v - sum(a * b for a, b in zip(c, x)))**2 for q, x, v in zip(w, X, y))
def best(t, y, w, a, b, n, harm=1):
    g = [a + (b - a) * i / n for i in range(n + 1)]; return min(g, key=lambda P: wave(t, y, w, P, harm)[1])
stars = {s['star']: s for s in R('stars.csv')}; KPC = 3.0857e21
power = lambda s: 4 * math.pi * (float(stars[s]['distance_kpc']) * KPC)**2 * float(stars[s]['flux_erg_s_cm2'])
vel = {}
for q in R('gaia_velocity.csv'): vel.setdefault(q['star'], []).append((float(q['bjd']) - 2457000, float(q['km_s']), float(q['error'])))
massf = lambda K, P: 1.0361e-7 * K**3 * P
def companion(f, m1, inc):
    lo, hi = .001, 50
    for _ in range(80):
        m = (lo + hi) / 2
        if (m * math.sin(math.radians(inc)))**3 / (m1 + m)**2 < f: lo = m
        else: hi = m
    return lo

print('--- SWIFT J1742.9+1842')
P, T0 = 0.3475113, 2460459.9123; ph = lambda b: ((b - T0) / P + .5) % 1 - .5
check('orbit, hours', P * 24, 8.335, 8.345)
t, v, e = zip(*vel['J1742']); w = [1 / (x * x + 900) for x in e]; Pv = best(t, v, w, .34745, .34757, 240); c, _ = wave(t, v, w, Pv); K = math.hypot(c[1], c[2])
check('Gaia velocities', len(t), 53, 53); check('period from Gaia velocities alone, days', Pv, .34750, .34753, '%.6f'); check('swing of the star, km/s', K, 186, 190)
T = [(q['sector'], float(q['bjd']), float(q['flux_over_sector_median'])) for q in R('j1742_tess.csv')]; S53 = [(b, f) for s, b, f in T if s == '53']; cyc = {}
for b, f in S53: cyc.setdefault(math.floor((b - T0) / P + .5), []).append((ph(b), f))
floor = {k: st.median(f for p, f in x if abs(p) < .03) for k, x in cyc.items() if sum(abs(p) < .03 for p, f in x) > 1}
side = {k: st.median(f for p, f in x if abs(abs(p) - .25) < .05) for k, x in cyc.items() if sum(abs(abs(p) - .25) < .05 for p, f in x) > 3}
check('sector 53: orbits with an eclipse', len(floor), 35, 45); check('light in eclipse, lowest', min(floor.values()), .893, .896, '%.3f'); check('light in eclipse, highest', max(floor.values()), .899, .902, '%.3f')
check('light beside the eclipse, lowest', min(side.values()), 1.02, 1.036, '%.3f'); check('light beside the eclipse, highest', max(side.values()), 1.205, 1.22, '%.3f'); top = max(side, key=side.get); check('outburst: rise of the light beside the eclipse, percent', 100 * (max(side.values()) / st.median(v for k, v in side.items() if T0 + k * P < 2459747.3) - 1), 16.5, 18.5); check('day of the top (JD 2459758 = 27 June 2022, 12 h UT)', T0 + top * P - 2459757.5, 0, 1); check('light in eclipse, largest departure from its middle value, percent', 100 * max(abs(v / st.median(floor.values()) - 1) for v in floor.values()), 0, 1)
off = []
for sec in ('26', '52', '53', '79'):       # middle of the eclipse from the half-orbit wave, sector by sector
    x = [(b - T0, f) for s, b, f in T if s == sec]; c = wave([a for a, _ in x], [b for _, b in x], [1] * len(x), P, 2)[0]; off.append((st.median(a for a, _ in x) / P, math.atan2(-c[4], -c[3]) / 4 / math.pi))
mx, my = st.mean(a for a, _ in off), st.mean(b for _, b in off); slope = sum((a - mx) * (b - my) for a, b in off) / sum((a - mx)**2 for a, _ in off); check('period from TESS alone, days', P * (1 + slope), .347509, .347514, '%.6f'); check('phase error of the TESS clock at the Swift visits, orbits', abs(my + slope * ((2455586 - T0) / P - mx)), 0, .025)
check('light in eclipse at the top of the outburst', floor[top], .894, .902, '%.3f')
X = [q for q in R('j1742_swift.csv')]; ecl = [q for q in X if -.057 < float(q['phase']) < .03 and q['date'] != '2011-01-13']; out = [q for q in X if not -.057 < float(q['phase']) < .045 and q['date'] != '2011-01-13']
s = lambda L, k: sum(float(q[k]) for q in L); rate = (s(out, 'photons') - s(out, 'background')) / s(out, 'seconds')
check('X-ray photons in eclipse, two visits', s(ecl, 'photons'), 12, 12); check('minutes in eclipse', s(ecl, 'seconds') / 60, 28.5, 30.2); check('expected photons without an eclipse', rate * s(ecl, 'seconds'), 235, 260); check('visits', len({q['date'] for q in ecl}), 2, 2)
r = [float(q['photons']) / float(q['seconds']) for q in X if not -.065 < float(q['phase']) < .045]; check('X-rays outside eclipse, highest over lowest', max(r) / min(r), 8, 20)
f = massf(K, P); check('mass function, Suns', f, .22, .26)
def hidden(m2, half):      # star fills its Roche lobe; X-rays vanish for 2 x half of an orbit
    lo, hi = .2, 3
    for _ in range(60):
        m = (lo + hi) / 2; q = m2 / m; rl = .49 * q**(2/3) / (.6 * q**(2/3) + math.log(1 + q**(1/3))); s2 = min(1, (1 - rl**2) / math.cos(2 * math.pi * half)**2)
        if m**3 * s2**1.5 / (m + m2)**2 < f: lo = m
        else: hi = m
    return lo
m = [hidden(a, h) for a in (.6, 1.1) for h in (.04, .05)]; check('hidden star, Suns, lowest', min(m), .74, .85); check('hidden star, Suns, highest', max(m), 1.0, 1.15)
check('X-ray power / 1e31', power('SWIFT J1742.9+1842') / 1e31, 4.5, 5)

print('--- CK Lyn')
t, v, e = zip(*vel['CKLyn']); w = [1 / (x * x + .0625) for x in e]; Pc = best(t, v, w, 380, 420, 400); c, _ = wave(t, v, w, Pc); K = math.hypot(c[1], c[2])
check('Gaia velocities', len(t), 50, 50); check('orbit, days', Pc, 398.3, 399.1); check('swing, km/s', K, 8.1, 8.35); check('companion for a giant of 1 Sun, inclination 55.4', companion(massf(K, Pc), 1, 55.4), .42, .46); check('for 1.5 Suns', companion(massf(K, Pc), 1.5, 55.4), .54, .58)
L = [(float(q['bjd']) - 2457000, float(q['g_mag'])) for q in R('cklyn_gaia_light.csv')]; t, g = zip(*L); h = wave(t, g, [1] * len(t), Pc, 2)[0]; check('light wave at half the orbit, mag each way', math.hypot(h[3], h[4]), .04, .05)
tv = math.atan2(c[2], c[1]) / 2 / math.pi * Pc % Pc; tl = (math.atan2(h[4], h[3]) + math.pi) / 2 / math.pi * Pc / 2 % (Pc / 2); d = ((tl - tv) / Pc) % .5; check('brightest against fastest, fraction of an orbit', min(d, .5 - d), 0, .03)
U = R('cklyn_giants_galex.csv'); me = [q for q in U if q['gaia_dr4_id'] == '920715064117897216'][0]; col = lambda q: float(q['fuv_mag']) - float(q['rp_mag']); near = [q for q in U if q is not me and abs(float(q['bp_rp']) - float(me['bp_rp'])) < .45]
check('giants seen in the far ultraviolet', len(U), 389, 389); check('of like colour', len(near), 250, 260); check('of these, relatively brighter in the far ultraviolet', sum(col(q) < col(me) for q in near), 0, 2); check('giants with a brighter far ultraviolet magnitude', sum(float(q['fuv_mag']) < float(me['fuv_mag']) for q in U), 0, 0)
check('its excess over the median giant of like colour, mag', st.median(map(col, near)) - col(me), 4, 9)
B = R('cklyn_bright_giants_erosita.csv'); tot = lambda q: sum(float(q[k]) for k in ('photons_0p2_0p5kev', 'photons_0p5_1kev', 'photons_1_2kev', 'photons_2_5kev')); hard = lambda q: float(q['photons_2_5kev']) / max(tot(q), 1e-6); ck = [q for q in B if abs(float(q['ra']) - 117.5564) < .002][0]
check('bright red stars with an eROSITA source', len(B), 260, 260); check('CK Lyn: photons', tot(ck), 25, 26.5); check('of these above 2 keV', float(ck['photons_2_5kev']), 12.5, 13.5); check('stars with a larger hard share', sum(hard(q) > hard(ck) for q in B), 0, 0)
F = {}
for q in R('cklyn_tess_hourly.csv'): F.setdefault(q['star'], []).append(float(q['ppm']))
sc = {k: 1.4826 * st.median(abs(x - st.median(v)) for x in v) for k, v in F.items()}; check('TESS flicker from hour to hour, ppm', sc['CK Lyn'], 315, 345); check('three ordinary giants, most', max(v for k, v in sc.items() if k != 'CK Lyn'), 45, 65)
check('X-ray power / 1e31', power('CK Lyn') / 1e31, 1.5, 2.5)

print('--- SWIFT J1447.0-5814')
Z = R('xray_photons.csv'); N = lambda star, tel, lo, obs='': [(int(q['photons']), float(q['background']), float(q['seconds'])) for q in Z if q['star'] == star and tel in q['telescope'] and q['kev_from'] == lo and obs in q['date']]
a, b = N('J1447', 'Swift', '2')[0], N('J1447', 'Swift', '0.3')[0]; check('Swift photons', a[0] + b[0], 189, 189); check('above 2 keV', a[0], 174, 174)
t, v, e = zip(*vel['J1447']); w = [1 / (x * x + .0625) for x in e]; K = math.hypot(*wave(t, v, w, 774.2)[0][1:]); check('Gaia velocities', len(t), 13, 13); check('swing, km/s', K, 9.8, 10.9); check('companion for a giant of 1 Sun, inclination 138', companion(massf(K, 774.2) * (1 - .17**2)**1.5, 1, 138), .95, 1.15)
u = R('j1447_uvot_u.csv'); us = [q for q in u if q['gaia_id'] == '5879166120570299776'][0]; ub = lambda q: float(q['u_mag']) - float(q['bp_mag']); oth = [q for q in u if q is not us]
check('u magnitude', float(us['u_mag']), 17.95, 18.05); check('u minus BP', ub(us), 2.75, 2.85); check('other red stars in the image', len(oth), 17, 17); check('lowest u minus BP among them', min(ub(q) for q in oth if q['u_mag']), 3.55, 3.65); check('other red stars measured', sum(bool(q['u_mag']) for q in oth), 12, 12); check('bluer than all of them by, mag', min(ub(q) for q in oth if q['u_mag']) - ub(us), .75, .85); check('offset from the giant, arcsec', float(us['offset_arcsec']), .1, .35)
check('X-ray power / 1e33', power('SWIFT J1447.0-5814') / 1e33, 4.5, 5.4)

print('--- ASASSN-V J084825.85-533303.8')
a, b = N('J0848', 'Swift', '2'), N('J0848', 'Swift', '0.3'); check('Swift photons', sum(q[0] for q in a + b), 36, 36); check('above 2 keV', sum(q[0] for q in a), 31, 31); check('background', sum(q[1] for q in a + b), .6, 1); check('X-ray power / 1e34', power('ASASSN-V J084825.85-533303.8') / 1e34, 1.3, 1.5)

print('--- J161506.5-515100')
r = lambda q: ((q[0] - q[1]) / q[2] * 1000, math.sqrt(q[0] + q[1] / 19) / q[2] * 1000); p6, p7 = r(N('J1615', 'pn', '2', '2006')[0]), r(N('J1615', 'pn', '2', '2007')[0]); check('XMM pn 2006, photons per 1000 s', p6[0], .4, .8); check('error', p6[1], .2, .35); check('XMM pn 2007', p7[0], 17.5, 19.5); check('error', p7[1], 1.1, 1.5)
check('2007 over 2006', p7[0] / p6[0], 25, 38); a = N('J1615', 'Swift', '2', '2009-06')[0]; check('Swift 2009, photons above 2 keV', a[0], 8, 8); check('expected from background', a[1], .5, .7); a = N('J1615', 'Swift', '2', '2025'); check('Swift 2025, photons', sum(q[0] for q in a), 0, 0); check('seconds', sum(q[2] for q in a), 1950, 2050)
check('X-ray power / 1e33', power('J161506.5-515100') / 1e33, 2, 2.4)
print('ALL QUOTED NUMBERS REPRODUCED' if not bad else 'NOT REPRODUCED: ' + ', '.join(bad))
raise SystemExit(bool(bad))
