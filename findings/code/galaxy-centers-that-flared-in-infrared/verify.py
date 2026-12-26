"""Recomputes the numbers quoted in the entry from the tables in this folder. Standard Python only, a few seconds. Usage: python3 verify.py
Line fluxes are solved here (a Gaussian of held velocity and width on a smooth continuum is a linear problem). The velocities and widths of
H alpha and of [O III] in J0139 need a real fit: refit_lines.py (numpy, scipy) writes them to results.json, and this script starts from them."""
import csv, json, math, os
from statistics import median, fmean, stdev, pstdev
D = os.path.dirname(os.path.abspath(__file__)); bad = 0; C = 299792.458
def tab(n):
    with open(os.path.join(D, n), encoding='utf-8') as h: return list(csv.DictReader(h))
def near(what, got, want, tol):
    global bad; ok = abs(got - want) <= tol; bad += not ok; print(('ok   ' if ok else 'FAIL ') + f'{what}: {got:.4g} (text: {want:g})')
def within(what, got, a, b):
    global bad; ok = a <= got <= b; bad += not ok; print(('ok   ' if ok else 'FAIL ') + f'{what}: {got:.4g} (text: {a:g} to {b:g})')
O = {o['object']: o for o in tab('objects.csv')}; year = lambda m: 2000 + (m - 51544.5) / 365.25
mjy = lambda w2: 171787 * 10 ** (-.4 * w2)


def visits(name):
    """(year, W1, W2, error of W2) per NEOWISE visit: medians of the single exposures"""
    r = [(float(x['mjd']), float(x['w1_mag']), float(x['w2_mag'])) for x in tab('wise_exposures.csv') if x['object'] == name]; v = [[r[0]]]
    for x in r[1:]:
        if x[0] - v[-1][-1][0] > 30: v.append([])
        v[-1].append(x)
    return [(year(fmean([a[0] for a in q])), median([a[1] for a in q]), median([a[2] for a in q]), 1.2533 * stdev([a[2] for a in q]) / len(q) ** .5) for q in v]


# ---- line fluxes: weighted linear least squares, solved by elimination
vac = lambda a: a * (1 + 5.792105e-2 / (238.0185 - (1e4 / a) ** 2) + 1.67917e-3 / (57.362 - (1e4 / a) ** 2))   # air to vacuum
AIR = {'[O III] 5007': 5006.8, '[Fe VII] 5721': 5720.7, '[Fe VII] 6087': 6087.0, '[O I] 6300': 6300.3, '[Fe X] 6375': 6374.5, '[Fe XI] 7892': 7891.8}
LINES = [3758.9, 4685.7, 4861.3, 4958.9, 5006.8, 5158.9, 5302.9, 5720.7, 5875.6, 5890.0, 5896.0, 6087.0, 6300.3, 6317.0, 6363.8, 6374.5, 6548.0, 6562.8, 6583.5, 6716.4, 6730.8, 7891.8]
def gauss(w, l0, v, s): c = l0 * (1 + v / C); d = c * s / C; return math.exp(-.5 * ((w - c) / d) ** 2) / (d * math.sqrt(2 * math.pi))
def mad(x): m = median(x); return 1.4826 * median([abs(a - m) for a in x])
def solve(rows, y, e):
    """parameters, variance of the first one, residuals in units of the errors"""
    n = len(rows[0]); A = [[a / s for a in r] for r, s in zip(rows, e)]; b = [a / s for a, s in zip(y, e)]
    M = [[math.fsum(r[i] * r[j] for r in A) for j in range(n)] + [math.fsum(r[i] * q for r, q in zip(A, b)), float(i == 0)] for i in range(n)]
    for i in range(n):
        k = max(range(i, n), key=lambda t: abs(M[t][i])); M[i], M[k] = M[k], M[i]; p = M[i][i]; M[i] = [a / p for a in M[i]]
        for t in range(n):
            if t != i: f = M[t][i]; M[t] = [a - f * c for a, c in zip(M[t], M[i])]
    P = [m[n] for m in M]; return P, M[0][n + 1], [q - sum(a * c for a, c in zip(r, P)) for r, q in zip(A, b)]
good = lambda f, e: math.isfinite(f) and math.isfinite(e) and 0 < e < 50
def fixed(S, line, z, v, s, at=0.):
    """flux of a Gaussian with velocity v and width s (km/s, both held) on a smooth continuum within 60 A; at = shift in rest Angstrom"""
    l0 = vac(AIR[line] + at) * (1 + z); c = l0 * (1 + v / C); o1 = vac(6300.3) * (1 + z)
    K = [(w, f, e) for w, f, e in S if abs(w - c) < 60 * (1 + z) and good(f, e) and (line != '[Fe X] 6375' or abs(w - o1) > 5 * (1 + z))]
    if len(K) < 30: return math.nan, math.nan
    p, var, r = solve([[gauss(w, l0, v, s), 1, (w - l0) / 50, ((w - l0) / 50) ** 2] for w, f, e in K], [k[1] for k in K], [k[2] for k in K])
    return p[0], max(1., mad(r)) * var ** .5
def scatter(S, line, z, s):
    """scatter of the same measurement at 20 to 110 A from the line, away from other lines"""
    o = [fixed(S, line, z, 0, s, at=d)[0] for d in list(range(-110, -19, 5)) + list(range(20, 111, 5)) if min(abs(AIR[line] + d - t) for t in LINES) >= 9]
    return mad([a for a in o if math.isfinite(a)])
def measure(S, line, z, v, s):
    """flux and the larger of the two errors"""
    a, e1 = fixed(S, line, z, v, s); return a, max(e1, scatter(S, line, z, s))
def without_oi(S, z, s=120):
    """spectrum minus [O I] 6364, taken as a third of [O I] 6300"""
    a, _ = fixed(S, '[O I] 6300', z, 0, s); l = vac(6363.8) * (1 + z); return [(w, f - a / 3.03 * gauss(w, l, 0, s), e) for w, f, e in S]
def halpha(S, t, wider=0):
    """broad H alpha flux and chi square, with the velocities and widths of the fit t; wider = change of the broad width in km/s"""
    z = t['redshift']; K = [(w, f, e) for w, f, e in S if 6400 < w / (1 + z) < 6850 and good(f, e)]
    g = lambda w, a: gauss(w, vac(a) * (1 + z), t['velocity_narrow'], t['width_narrow'])
    R = [[gauss(w, vac(6562.8) * (1 + z), t['velocity_broad'], t['width_broad'] + wider), g(w, 6562.8), g(w, 6583.5) + g(w, 6548.0) / 2.96, g(w, 6716.4), g(w, 6730.8), 1, (w / (1 + z) - 6563) / 100] for w, f, e in K]
    p, _, r = solve(R, [k[1] for k in K], [k[2] for k in K]); return p[0], math.fsum(a * a for a in r)

def halpha_two(A, B, z, t):
    """ratio of the broad H alpha fluxes of two spectra with the same narrow lines, with the velocities and widths of the fit t"""
    rows = []; y = []; e = []
    for i, S in enumerate((A, B)):
        g = lambda w, a: gauss(w, vac(a) * (1 + z), t['velocity_narrow'], t['width_narrow'])
        for w, f, q in S:
            if 6400 < w / (1 + z) < 6850 and good(f, q):
                x = (w / (1 + z) - 6563) / 100; b = gauss(w, vac(6562.8) * (1 + z), t['velocity_broad'][i], t['width_broad'][i])
                rows.append([b * (i == 0), b * (i == 1), i == 0, x * (i == 0), i == 1, x * (i == 1), g(w, 6562.8), g(w, 6583.5) + g(w, 6548.0) / 2.96, g(w, 6716.4), g(w, 6730.8)]); y.append(f); e.append(q)
    p = solve(rows, y, e)[0]; return p[0] / p[1]
def all_light(S, z):
    """H alpha and [N II] together, 6480 to 6640 A above a straight line through both sides"""
    K = [(w / (1 + z), f, e) for w, f, e in S if good(f, e)]; k = [x for x in K if 6400 < x[0] < 6460 or 6660 < x[0] < 6700]
    p = solve([[1, x[0] - 6560] for x in k], [x[1] for x in k], [x[2] for x in k])[0]
    return math.fsum((f - p[0] - p[1] * (w - 6560)) * (K[i + 1][0] - K[i - 1][0]) / 2 * (1 + z) for i, (w, f, e) in enumerate(K) if 6480 < w < 6640)


if __name__ == '__main__':
    print('Infrared flares, 4.6 micron')
    for n, rise, top in (('J0139', 1.55, 2021.98), ('J2245', .78, 2020.94), ('J1532', 1.77, 2021.05), ('J0216', 1.19, 2022.0), ('AT2019thh', 1.63, 2020.43), ('J1226', 3.3, 2019.94)):
        v = visits(n); o = O[n]; quiet = [x for x in v if x[0] < float(o['quiet_years_until'])]; q = float(o['quiet_w2_mag'] or median([x[2] for x in quiet])); p = min(v, key=lambda x: x[2])
        near(n + ' rise in magnitudes', q - p[2], rise, .05 if n == 'J1226' else .0051); near(n + ' year of the brightest visit', p[0], top, .01)
        if n == 'J0139': near('J0139 brighter by the factor', 10 ** (.4 * (q - p[2])), 4.2, .05); near('J0139 scatter of the quiet visits (mag)', stdev([x[2] for x in quiet]), .06, .01); near('J0139 excess over quiet in mid-2024 (mag)', q - v[-1][2], .45, .01)
        if n == 'J2245':
            s = [float(x['galaxy_mJy']) for x in tab('spherex_j2245.csv')]; near('J2245 brighter by the factor', 10 ** (.4 * (q - p[2])), 2.05, .02); near('J2245 below quiet, mid-2024 (percent)', 100 * (1 - mjy(v[-1][2]) / mjy(q)), 40, .5)
            near('J2245 below quiet, SPHEREx (percent)', 100 * (1 - median(s) / mjy(q)), 29, .5); near('J2245 SPHEREx (mJy)', median(s), 1.24, .01); near('J2245 SPHEREx error', 1.25 * pstdev(s) / len(s) ** .5, .04, .005)
        if n == 'J1226': near('J1226 above quiet in mid-2024 (mag)', q - v[-1][2], 2.5, .06)
    print('Iron and hydrogen lines, 1e-17 erg/s/cm2')
    def spec(n): return [tuple(float(x[k]) for k in ('wavelength_vacuum_A', 'flux', 'err')) for x in tab('spectrum_' + n + '.csv')]
    with open(os.path.join(D, 'results.json'), encoding='utf-8') as h: FIT = json.load(h)['fits_by_refit_lines']
    A = {}
    for n, v, s, want in (('J0139', -30, 220, {'[Fe X] 6375': (41, 6), '[Fe XI] 7892': (46, 6)}), ('J1532', -60, 70, {'[Fe X] 6375': (22.5, 3.2), '[Fe XI] 7892': (23.3, 3.4)}), ('J0216', -30, 150, {'[Fe X] 6375': (18.9, 4.3), '[Fe XI] 7892': (17.0, 2.7)}),
                          ('AT2019thh', -105, 170, {'[Fe X] 6375': (33, 7), '[Fe VII] 5721': (38, 12), '[Fe VII] 6087': (29, 9)}), ('J1226', 135, 280, {'[Fe X] 6375': (22, 5), '[Fe XI] 7892': (17, 5)})):
        z = float(O[n]['redshift']); S = spec(n.lower() + '_desi'); S = without_oi(S, z) if n == 'J0139' else S
        for l, (a, b) in want.items(): x, y = measure(S, l, z, v, s); A[n, l] = x, y; near(f'{n} {l}', x, a, .5 if a == round(a) else .05); near('   error', y, b, .5 if b == round(b) else .05)
    S = spec('j0139_desi'); q = FIT['[O III] 5007']['j0139_desi']; o3 = measure(S, '[O III] 5007', .1196, q['velocity'], q['width']); r = A['J0139', '[Fe XI] 7892']; t = r[0] / o3[0]
    near('J0139 [Fe XI] / [O III]', t, .8, .05); near('   error', t * math.hypot(r[1] / r[0], o3[1] / o3[0]), .1, .05)
    h = FIT['H alpha']['j0139_desi']; near('J0139 width of the broad H alpha (km/s)', h['broad_fwhm'], 2570, 5); near('   error', h['broad_fwhm_error'], 30, 5)
    b, x0 = halpha(S, h); near('   that width from the sigma in the table', 2.3548 * h['width_broad'], 2570, 5); near('   chi square is higher 40 km/s to either side (1 = yes)', float(min(halpha(S, h, 40)[1], halpha(S, h, -40)[1]) > x0), 1, 0)
    F = {}
    for n in ('j0216_desi', 'j0216_sdss'): h = FIT['H alpha'][n]; F[n] = halpha(spec(n), h)[0], h['broad_flux_error']; near(f'{n} broad H alpha solved here / in the table', F[n][0] / h['broad_flux'], 1, .002)
    a, b = F['j0216_desi'], F['j0216_sdss']; within('J0216 broad H alpha, DESI / SDSS, each spectrum fitted alone', a[0] / b[0], 2, 4)
    q = FIT['J0216 H alpha, DESI and SDSS fitted together']
    for m in ('same narrow lines', 'same narrow lines and same broad width'): x = halpha_two(spec('j0216_desi'), spec('j0216_sdss'), .1609, q[m]); within('   ' + m, x, 2, 4); near('   solved here / in the table', x / q[m]['ratio'], 1, .002)
    more = all_light(spec('j0216_desi'), .1609) - all_light(spec('j0216_sdss'), .1609); within('   from the published flux of 2014 (572.5, arXiv:2408.16183) and the growth of all light in the line', 1 + more / 572.5, 2, 4)
    S = spec('j0216_sdss')
    for l, x, y in (('[Fe X] 6375', 2.4, 2.7), ('[Fe XI] 7892', .6, 4.0)): g = measure(S, l, .1609, -30, 150); near('J0216 SDSS 2014 ' + l, g[0], x, .05); near('   error', g[1], y, .05)
    g = measure(spec('j1532_sdss'), '[Fe X] 6375', .037485, -60, 70); near('J1532 SDSS 2002 [Fe X]', g[0], 2.9, .05); near('   error', g[1], 4.3, .06)
    # J1532: DESI minus MaNGA on the same grid and resolution, so that the stars cancel
    T = [tuple(float(x[k]) for k in ('wavelength_vacuum_rest_A', 'desi_flux', 'desi_err', 'manga_flux', 'manga_err')) for x in tab('j1532_desi_and_manga.csv')]; zm = .0375585
    def one(lam, v, s):
        l0 = lam * (1 + v / C); K = [r for r in T if abs(r[0] - l0) < 70]
        if len(K) < 60: return None
        sg = l0 * math.hypot(s, 70) / C; q = median([g / f for w, g, eg, f, ef in K]); N = sg * math.sqrt(2 * math.pi) * (1 + zm)
        p, var, r = solve([[math.exp(-.5 * ((w - l0) / sg) ** 2) / N, 1, (w - l0) / 50, ((w - l0) / 50) ** 2] for w, *_ in K], [g - q * f for w, g, eg, f, ef in K], [math.sqrt(eg ** 2 + q * q * ef ** 2) for w, g, eg, f, ef in K])
        return p[0], max(1, 1.4826 * median([abs(a) for a in r])) * var ** .5
    known = [vac(x) for x in (3758.9, 4685.7, 5006.8, 5158.9, 5302.9, 5720.7, 6087.0, 6300.3, 6363.8, 6374.5, 6562.8, 6583.5, 6716.4, 7891.8, 4958.9, 6548, 6730.8, 5875.6, 5890, 5896)]; b = []
    for lam in range(5000, 8700, 10):
        if min(abs(lam - x) for x in known) >= 14 and not 7560 < lam * (1 + zm) < 7720 and not 6850 < lam * (1 + zm) < 6930:
            x = one(lam, 0, 70)
            if x: b.append(x[0] / x[1])
    scale = max(1, mad(b)); near('J1532 places without lines', len(b), 308, 0); near('   errors enlarged by the factor', scale, 1.32, .005)
    for l, lam, v, x, y in (('[Fe X]', 6374.5, -60, 17.7, 3.5), ('[Fe XI]', 7891.8, -60, 22.1, 3.3), ('narrow H alpha', 6562.8, -20, 44.8, 2.7), ('[N II] 6583', 6583.5, -20, -6.0, 4.7)): g = one(vac(lam), v, 70); near('J1532 DESI 2021 minus MaNGA 2017, ' + l, g[0], x, .25); near('   error', g[1] * scale, y, .15)
    print('Radio (radio.csv holds the measured fluxes; here only the rises)')
    q = {(x['object'], x['date'][:4]): (float(x['flux_3GHz_mJy']), float(x['err_mJy'])) for x in tab('radio.csv')}
    for n, a, b, s in (('J0139', '2020', '2023', 4.5), ('J2245', '2019', '2021', 9.6)): near(f'{n} VLASS rise {a} to {b} in sigma', (q[n, b][0] - q[n, a][0]) / math.hypot(q[n, a][1], q[n, b][1]), s, .06)
    print('Visible light, ZTF r (half-year medians)')
    for n, lim in (('J0139', .14), ('J1532', .07)): m = [float(x['median_mag']) for x in tab('ztf_half_years.csv') if x['object'] == n and x['band'] == 'r' and int(x['n']) >= 5]; near(f'{n} largest difference between half-years (mag)', max(m) - min(m), lim, .008)
    print('Sizes'); sep = math.hypot((233.28333 - 233.16508) * math.cos(math.radians(44.535)), 44.53561 - 44.53419) * 60; near('J1532 to AT 2018dyk (arcmin)', sep, 5.06, .02)
    H, om, n = 70., .3, 2000; y = [1 / math.sqrt(om * (1 + .0375 * i / n) ** 3 + 1 - om) for i in range(n + 1)]; dc = C / H * (sum(y) - (y[0] + y[-1]) / 2) * .0375 / n; near('   projected distance (kpc)', sep / 60 / 57.29578 * dc / 1.0375 * 1000, 226, 3)
    print('ALL QUOTED NUMBERS REPRODUCED' if not bad else f'{bad} FAILED'); raise SystemExit(bad > 0)
