#!/usr/bin/env python3
"""Recomputes the quoted numbers from the tables in this folder (Python standard library only)."""
import csv, math, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
C, MPC, K, HP, KB, SB = 2.99792458e10, 3.0856776e24, 1.0, 6.62607e-27, 1.380649e-16, 5.670374e-5
bad = []
def rows(f): return list(csv.DictReader(open(os.path.join(H, f))))
def show(text, value, want, tol, fmt='%.2f'):
    ok = abs(value - want) <= tol; bad.extend([] if ok else [text]); print(('ok   ' if ok else 'FAIL ') + text + ': ' + fmt % value)
def least(text, value, floor, fmt='%.0f'):
    ok = value >= floor; bad.extend([] if ok else [text]); print(('ok   ' if ok else 'FAIL ') + text + ': ' + fmt % value + ' (at least ' + fmt % floor + ')')
def distance(z):                                   # luminosity distance in cm, flat, H0 67.66, matter 0.311
    n = 2000; f = lambda x: 1 / math.sqrt(.311 * (1 + x) ** 3 + .689); h = z / n
    return (1 + z) * 299792.458 / 67.66 * MPC * h * (sum(f(i * h) for i in range(1, n)) + (f(0) + f(z)) / 2)
def planck(nu, T): return 2 * HP * nu ** 3 / C ** 2 / math.expm1(HP * nu / KB / T)
def glow(f34, f46, z):                             # temperature and luminosity of a blackbody through two bands (mJy)
    n1, n2 = C / 3.3526e-4 * (1 + z), C / 4.6028e-4 * (1 + z); lo, hi = 150., 6000.
    for _ in range(80):
        T = (lo + hi) / 2
        if planck(n1, T) / planck(n2, T) < f34 / f46: lo = T
        else: hi = T
    return T, 4 * math.pi * distance(z) ** 2 * f46 * 1e-26 / (1 + z) / (math.pi * planck(n2, T)) * SB * T ** 4

# ---- three events of 2022: NEOWISE and SPHEREx
V, S, L = rows('neowise_visits.csv'), rows('spherex_exposures.csv'), {r['object']: r for r in rows('host_level.csv')}
band = lambda o, b: sorted((float(r['mjd']), float(r['flux_mjy']), float(r['err_mjy'])) for r in S if r['object'] == o and (3 < float(r['wavelength_um']) < 3.7) == (b == '34'))
def level(o, b):
    x = [q[1] for q in band(o, b)]; m = st.median(x); mad = 1.4826 * st.median(abs(v - m) for v in x)
    return m, max(1.25 * mad / math.sqrt(len(x)), math.sqrt(sum(q[2] ** 2 for q in band(o, b))) / len(x))
ratio = {b: [level(o, b)[0] / float(L[o]['wise%s_before_2021_mjy' % b]) for o in L if o.startswith('control')] for b in ('34', '46')}
print('four control galaxies, SPHEREx / WISE at 4.6 micrometres:', ' '.join('%.2f' % x for x in ratio['46']))
PEAK = {'SN 2022wqo': 59865.5, 'SN 2022gzi': 59721.3, 'SN 2022saz': 59870.4}; Z = {'SN 2022wqo': .0935, 'SN 2022gzi': .0896, 'SN 2022saz': .080}
WANT = {'SN 2022wqo': (2.90, 1.07, .14, 2.5), 'SN 2022gzi': (2.06, .97, .16, 1.5), 'SN 2022saz': (2.37, 2.23, .15, 1.9)}
for o in PEAK:
    v = [r for r in V if r['object'] == o]; pre = [r for r in v if float(r['mjd']) < PEAK[o] - 100]; post = [r for r in v if float(r['mjd']) > PEAK[o]]
    m = {b: st.mean(float(r['f%s_mjy' % b]) for r in pre) for b in ('34', '46')}; sc = st.stdev(float(r['f46_mjy']) for r in pre)
    print('%s: %d visits before the event, 4.6 micrometres %.2f mJy, scatter %.3f' % (o, len(pre), m['46'], sc))
    top = max(post, key=lambda r: float(r['f46_mjy'])); ex = float(top['f46_mjy']) - m['46']
    show(o + ' largest NEOWISE excess, mJy', ex, WANT[o][0], .02); least('   in units of the earlier scatter', ex / sc, 60)
    k = {b: (st.mean(ratio[b]), st.stdev(ratio[b])) for b in ratio}; sx = {}
    for b in ('34', '46'):
        if band(o, b): f, e = level(o, b); w = float(L[o]['wise%s_before_2021_mjy' % b]); sx[b] = (f - k[b][0] * w, math.hypot(e, k[b][1] * w))
    show(o + ' SPHEREx excess at 4.6, mJy', sx['46'][0], WANT[o][1], .02); show('   error', sx['46'][1], WANT[o][2], .02); print('   = %.0f standard errors' % (sx['46'][0] / sx['46'][1]))
    t = [(float(r['mjd']), float(r['f34_mjy']) - m['34'], float(r['f46_mjy']) - m['46']) for r in post]
    n = len(t)
    if '34' in sx: t.append((st.median(q[0] for q in band(o, '46')), sx['34'][0], sx['46'][0]))
    E = 0; g = [(a, *glow(x, y, Z[o])) for a, x, y in t]
    for a, b in zip(g[:n], g[1:n]): E += (b[0] - a[0]) * 86400 / (1 + Z[o]) * (a[2] + b[2]) / 2      # NEOWISE visits only
    show(o + ' infrared energy to 2024, 1e51 erg', E / 1e51, WANT[o][3], .15, '%.1f'); print('   temperatures', ' '.join('%.0f' % x[1] for x in g), 'K; days', ' '.join('%.0f' % (x[0] - PEAK[o]) for x in g))

N = {r['object']: r for r in rows('gaia_dr4_sources.csv')}; A = rows('ztf_alerts.csv')
for o in PEAK:                                     # place of the ZTF light against the nucleus in Gaia DR4
    d0 = float(N[o]['dec_deg']); x = st.median((float(r['ra_deg']) - float(N[o]['ra_deg'])) * 3600 * math.cos(math.radians(d0)) for r in A if r['object'] == o); y = st.median((float(r['dec_deg']) - d0) * 3600 for r in A if r['object'] == o)
    least(o + ' distance from the nucleus under 0.15 arcsec, margin', .15 - math.hypot(x, y), 0, '%.2f')
print('Gaia DR4 class of the nucleus of SN 2022wqo:', N['SN 2022wqo']['gaia_variability_class'], N['SN 2022wqo']['probability'])

# ---- SN 2022wqo: lines measured in the public Palomar spectrum of 26 October 2022 (WISeREP object 22023)
W = {r['line']: tuple(float(r[k]) for k in ('flux', 'flux_err', 'equivalent_width_rest_a')) for r in rows('sn2022wqo_lines.csv')}
def line(tab, lam, z, half, side):                 # flux above a straight continuum, by adding up; rest-frame windows in angstrom
    a = [(w / (1 + z) - lam, f, e) for w, f, e in tab]; c = [q for q in a if half < abs(q[0]) < side and q[2] > 0]
    n = len(c); mx, my = st.mean(q[0] for q in c), st.mean(q[1] for q in c); b = sum((q[0] - mx) * (q[1] - my) for q in c) / sum((q[0] - mx) ** 2 for q in c); lev = my - b * mx
    s = st.pstdev([q[1] - lev - b * q[0] for q in c]); i = [j for j, q in enumerate(a) if abs(q[0]) <= half]; d = (a[i[-1]][0] - a[i[0]][0]) / (len(i) - 1)
    F = sum(a[j][1] - lev - b * a[j][0] for j in i) * d; return F, s * d * math.sqrt(len(i) + len(i) ** 2 / n), F / lev
o3 = W['[O III] 5007']; print('[O III] 5007: %.0f +- %.0f' % o3[:2])
IR = {}
for n, sn in (('[Fe XIV] 5303', 10), ('[Fe X] 6375', 10), ('[Fe XI] 7892', 10)):
    IR[n] = W[n]; print('%s: %.0f +- %.0f, width %.1f angstrom' % (n, *IR[n])); least('   in units of its error', IR[n][0] / IR[n][1], sn)
o1 = W['[O I] 6300']; least('[O I] 6300 + 3 errors, in units of what [O I] 6364 would ask for, under 1 by', 1 - (o1[0] + 3 * o1[1]) / (3 * IR['[Fe X] 6375'][0]), .8, '%.2f')
show('[Fe X] / [O III]', IR['[Fe X] 6375'][0] / o3[0], .6, .12)
near = [float(r['mag_difference']) for r in rows('ztf_alerts.csv') if r['object'] == 'SN 2022wqo' and r['filter'] == 'r' and abs(float(r['mjd']) - 59878.5) < .5]; mag = st.mean(near)
fl = 3.631e-20 * 10 ** (-.4 * mag) * C * 1e8 / 6970 ** 2; lum = fl * IR['[Fe X] 6375'][2] * 1.0935 * 4 * math.pi * distance(.0935) ** 2
print('ZTF r of the added light on the night of the spectrum: %.2f' % mag); least('[Fe X] luminosity, 1e40 erg/s', lum / 1e40, 1.6, '%.1f')
ip = 28.6e-16 * 4 * math.pi * (29.7 * MPC) ** 2; show('SN 2005ip, strongest [Fe X] of its table 4 (28.6e-16 at 29.7 Mpc), 1e38 erg/s', ip / 1e38, 3.0, .1); least('ratio of the two', lum / ip, 50)

# ---- SN 2022gzi: its galaxy in the public DESI spectrum of June 2021
G = [tuple(float(r[k]) for k in ('wavelength_a', 'flux_1e-17', 'err')) for r in rows('sn2022gzi_host_desi_2021.csv')]
hb, oiii, ha, nii = (line(G, l, .08957, h, s) for l, h, s in ((4862.7, 9, 40), (5008.2, 11, 40), (6564.6, 9, 60), (6585.3, 8, 60)))
print('H beta %.0f +- %.0f, [O III] %.0f +- %.0f, H alpha %.0f, [N II] %.0f' % (*hb[:2], *oiii[:2], ha[0], nii[0]))
x = math.log10(nii[0] / ha[0]); low = oiii[0] / (hb[0] + 3 * hb[1]); show('log [N II]/H alpha', x, -.15, .05); least('[O III] / H beta, H beta raised by 3 errors', low, 3.5, '%.1f')
border = .61 / (x - .47) + 1.19; least('   its logarithm above the usual border of active nuclei (%.2f) by' % border, math.log10(low) - border, .2, '%.2f')

# ---- UGC 3660
U = rows('ugc3660_light.csv'); T = rows('ugc3660_tess_january_2020.csv')
def m(tel, f, a, b): return [(float(r['mjd']), 23.9 - 2.5 * math.log10(float(r['extra_light_ujy']))) for r in U if r['telescope'] == tel and r['filter'] == f and a < float(r['mjd']) < b and float(r['extra_light_ujy']) > 0]
g = m('ZTF', 'g', 58850, 58877); show('ZTF g 3 January 2020', g[0][1], 17.46, .02); show('ZTF g 16 January 2020', g[1][1], 16.67, .02); show('ZTF g 28 January 2020', g[2][1], 17.05, .02)
show('ZTF g light, 16 against 3 January', 10 ** (.4 * (g[0][1] - g[1][1])), 2.07, .05)
q = [(float(r['mjd']), float(r['change_e_per_s'])) for r in T]; a = st.mean(v for t, v in q if t < 58849); b = st.mean(v for t, v in q if 58865 < t < 58867.5); show('TESS rise to 16-18 January, e/s', b - a, 33, 2, '%.0f')
show('brightest ZTF r of 2018-2020', min(v for t, v in m('ZTF', 'r', 58460, 58900)), 15.82, .02); show('distance, Mpc', distance(.0140) / MPC, 62, 2, '%.0f')
show('2013, PTF R', min(v for t, v in m('PTF', 'R', 56200, 56350)), 17.66, .03); show('2013-14, PTF R', min(v for t, v in m('PTF', 'R', 56600, 56700)), 18.40, .03)
show('2022, ZTF r', min(v for t, v in m('ZTF', 'r', 59590, 59700)), 17.20, .03); show('2025, ZTF r', min(v for t, v in m('ZTF', 'r', 60950, 61060)), 16.86, .05)

# ---- AT 2016isf
O = rows('at2016isf_light.csv'); gaia = [(float(r['mjd']), float(r['mag'])) for r in O if r['telescope'] == 'Gaia']; quiet = st.median(v for t, v in gaia)
show('Gaia quiet level, G', quiet, 19.84, .02); show('Gaia at the outburst of 11 December 2021', min(v for t, v in gaia), 16.97, .01); sm = [float(r['mag']) for r in O if r['telescope'] == 'SkyMapper' and r['filter'] == 'g']; show('SkyMapper g, 23 November 2018', min(sm), 16.64, .01)
for sec, want in ((5, 16.66), (31, 16.69)):
    f = [float(r['flux_e_per_s']) for r in rows('at2016isf_tess.csv') if int(r['sector']) == sec and float(r['btjd']) > (1444.5 if sec == 5 else 2163.5) and float(r['btjd']) < (1449 if sec == 5 else 2168)]
    show('TESS sector %d top, T' % sec, 20.44 - 2.5 * math.log10(st.mean(sorted(f)[-4:])), want, .02)
show('proper motion, right ascension, in errors', 1.925 / .11, 17.5, .6, '%.1f'); show('proper motion, declination, in errors', 1.743 / .12, 14.5, .6, '%.1f')
print('ALL QUOTED NUMBERS REPRODUCED' if not bad else 'NOT REPRODUCED: ' + '; '.join(bad))
raise SystemExit(bool(bad))
