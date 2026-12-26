"""Recomputes the quoted numbers from the tables here. Standard library only, a few seconds.  python3 verify.py"""
import csv, math, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); bad = []
P, T0, REST = 0.10959361, 2700.0074, 4.75      # orbit (d); deeper minimum, BJD(TDB) - 2457000; quiet light in TESS e-/s (TESS magnitude 18.75)
def check(name, v, lo, hi, unit=''):
    ok = lo <= v <= hi; print(f"{'ok  ' if ok else 'FAIL'} {name}: {v:.7g} {unit} (expected {lo:g} to {hi:g})"); bad.append(name) if not ok else None
def fit(D, p, harm=(1, 2), bin_=0.):
    """weighted least squares: constant plus sine waves with 1, 2, .. cycles per period p; returns coefficients, covariance, chi2"""
    n = 1 + 2 * len(harm); A = [[0.] * (n + 1) for _ in range(n)]; yy = 0.
    for t, y, e in D:
        w = 1 / e / e; x = 2 * math.pi * (t - T0) / p; r = [1.]
        for h in harm: r += [math.cos(h * x), math.sin(h * x)]
        r.append(y); yy += w * y * y
        for i in range(n):
            a = w * r[i]; row = A[i]
            for j in range(i, n + 1): row[j] += a * r[j]
    for i in range(n):
        for j in range(i): A[i][j] = A[j][i]
    b = [A[i][n] for i in range(n)]; M = [A[i][:n] + [float(i == j) for j in range(n)] for i in range(n)]
    for i in range(n):
        q = M[i][i]; M[i] = [v / q for v in M[i]]
        for k in range(n):
            if k != i: q = M[k][i]; M[k] = [u - q * v for u, v in zip(M[k], M[i])]
    C = [m[n:] for m in M]; c = [sum(C[i][j] * b[j] for j in range(n)) for i in range(n)]
    for i, h in enumerate(harm):
        s = math.pi * h * bin_ / p; s = math.sin(s) / s if s else 1.
        for j in (1 + 2 * i, 2 + 2 * i): c[j] /= s; C[j][j] /= s * s
    return c, C, yy - sum(b[i] * sum(M[i][n + j] * b[j] for j in range(n)) for i in range(n))
def low(c): return (math.atan2(c[4], c[3]) / 4 / math.pi + .25 + .25) % .5 - .25          # phase of the minimum of the double wave
def describe(name, D, bin_, amp, dif, lag):
    c, C, x = fit(D, P, bin_=bin_); k = max(1, x / (len(D) - 5)); a = math.hypot(c[3], c[4])
    check(name + ' half amplitude of the double wave', 100 * a, *amp, '%'); print(f'       +- {100 * math.sqrt(C[3][3] * k):.1f}')
    check(name + ' minimum at 0 deeper than at half an orbit by', -200 * c[1], *dif, '%'); print(f'       +- {200 * math.sqrt(C[1][1] * k):.1f}')
    check(name + ' minima against the TESS clock', low(c) * P * 1440, *lag, 'min'); print(f'       +- {math.sqrt(C[4][4] * k) / a / 4 / math.pi * P * 1440:.1f}'); return x
def best(D, lo, hi, step):
    f = [lo + i * step for i in range(int((hi - lo) / step))]; W = [1 / e / e for _, _, e in D]; s = sum(W); m = sum(w * y for w, (_, y, _) in zip(W, D)) / s; Q = [(t - T0, w * (y - m)) for w, (t, y, _) in zip(W, D)]
    p = []
    for x in f:
        a = b = 0.; o = 2 * math.pi * x
        for t, y in Q: a += y * math.cos(o * t); b += y * math.sin(o * t)
        p.append(a * a + b * b)
    return 24 / f[p.index(max(p))]
T = [(float(r['bjd_tdb_minus_2457000']), float(r['light_minus_half_day_median_e_per_s']) / REST, float(r['err']) / REST, int(r['sector'])) for r in rd('tess_quiet.csv')]; Q = [r[:3] for r in T]
check('TESS sectors', len({r[3] for r in T}), 12, 12)
s = [P * (1 + (i - 10) * 3e-7) for i in range(21)]; x = [fit(Q, p)[2] for p in s]; i = x.index(min(x)); d = s[1] - s[0]
check('TESS orbit', (s[i] + d * (x[i - 1] - x[i + 1]) / (x[i - 1] + x[i + 1] - 2 * x[i]) / 2) * 24, 2.6302455, 2.6302475, 'h')
x1 = describe('TESS', Q, 1 / 48, (11.8, 13.0), (4.4, 6.4), (-.6, .6))
c, C, x = fit(Q, P, (1, 2, 3), 1 / 48); check('TESS minima with the full shape of the wave (three sines), difference', -200 * (c[1] + c[5]), 7, 10, '%'); print(f'       +- {200 * math.sqrt((C[1][1] + C[5][5] + 2 * C[1][5]) * x / len(Q)):.1f}')
c, C, x2 = fit(Q, P, (2,)); check('  the full orbit is needed: chi2 gained by it', x2 - x1, 100, 220)
E = [r[:3] for r in T if r[3] < 40]; s = [P * (1 + (i - 20) * 5e-7) for i in range(41)]; x = [fit(E, p, (2,))[2] for p in s]; pe = s[x.index(min(x))]; c = fit(E, pe, (2,))[0]; e0 = T0 + (math.atan2(c[2], c[1]) / 4 / math.pi + .25) % .5 * pe
for k in (62, 66, 90, 94, 98):
    R = [r[:3] for r in T if r[3] == k]; c = fit(R, P)[0]; m = st.median(r[0] for r in R); t = T0 + round((m - T0) / P) * P + low(c) * P; check(f'  clock of Sectors 3 to 39 against Sector {k}', (((t - e0) / (pe / 2) + .5) % 1 - .5) * pe / 2 * 1440, -5, 5, 'min')
M = [(float(r['minimum_at_0_deeper_percent']), float(r['err'])) for r in rd('tess_minima_by_sector.csv') if r['used_for_the_orbit'] == 'no']; w = sum(1 / e ** 2 for _, e in M); m = sum(d / e ** 2 for d, e in M) / w
check('  test sectors with the same minimum deeper', sum(d > 0 for d, _ in M), 8, 8); check('  by, on average', m, 4, 5.6, '%'); check('  in standard errors', m * w ** .5, 6.5, 8)
R = [r for r in rd('gaia_epochs.csv') if r['band'] == 'G']
def gaia(star): v = [(float(r['bjd_tdb_minus_2457000']), float(r['flux_e_per_s']), float(r['err'])) for r in R if r['star'] == star]; m = st.median(y for _, y, _ in v); return [(t, y / m - 1, math.hypot(e / m, .03)) for t, y, e in v]
g = gaia('star'); check('Gaia visits', len(g), 70, 70); check('Gaia alone, best period between 1 and 3 hours', best(g, 8, 24, 1 / 1887 / 6), 1.31511, 1.31515, 'h'); describe('Gaia', g, 0, (11, 13), (3.5, 7.5), (-4.5, 0))
n = gaia('neighbour'); c = fit(n, P)[0]; check('  neighbour in Gaia, same clock', 100 * math.hypot(c[3], c[4]), 0, 1, '%')
A = [(float(r['mjd_mid_utc']), float(r['bjd_tdb_minus_2457000']), r['filter'], float(r['flux_g20']), float(r['err']), float(r['fwhm_arcsec']), r) for r in rd('atlas.csv')]; check('ATLAS images', len(A), 737, 737)
def atlas(i, j, floor):
    v = [(b, f, float(r[i] or 'nan'), float(r[j] or 'nan')) for m, b, f, _, _, w, r in A if not 59920 < m < 59970 and w < 8]; v = [q for q in v if q[3] < .9]; med = {f: st.median(q[2] for q in v if q[1] == f) for f in 'oc'}
    v = [(b, y / med[f] - 1, math.hypot(e / med[f], floor)) for b, f, y, e in v]; return [q for q in v if abs(q[1]) < 4 * q[2]], med
a, med = atlas('flux_g20', 'err', .1); check('ATLAS quiet images used', len(a), 600, 610); check('ATLAS alone, best period between 1.25 and 1.40 hours', best(a, 24 / 1.40, 24 / 1.25, 1 / 1779 / 6), 1.31510, 1.31514, 'h')
describe('ATLAS', a, 0, (11.5, 15), (4, 11), (-4, .5)); n = atlas('neighbour_flux_g20', 'neighbour_err', .03)[0]; c = fit(n, P)[0]; check('  neighbour in ATLAS, same clock', 100 * math.hypot(c[3], c[4]), 0, 2.5, '%')
B = [q for q in A if 59921.9 < q[0] < 59936.5]; check('ATLAS long outburst, first to last bright night', B[-1][0] - B[0][0], 14, 14.6, 'd'); check('  images', len(B), 20, 40)
o = [q[3] for q in B if q[2] == 'o' and q[0] < 59929]; check('  brighter than at rest, orange filter', 2.5 * math.log10(st.median(o) / med['o']), 3.3, 3.7, 'mag'); check('  magnitude (scaled to Gaia G)', 20 - 2.5 * math.log10(st.median(o)), 15.6, 16)
f = [q[3] for q in A if int(q[0]) == 59941]; check('  28 December, times brighter than at rest', st.median(f) / med['o'], 7, 9); check('  27 December, times brighter than at rest', st.median(q[3] for q in A if int(q[0]) == 59940) / med['c'], 2, 3.2)
q = [(float(r[6]['east_arcsec']), float(r[6]['north_arcsec'])) for r in A if r[6]['east_arcsec'] and 59920 < r[0] < 59945]; check('  distance of its light from the star', math.hypot(st.mean(x for x, _ in q), st.mean(y for _, y in q)), 0, .15, 'arcsec')
for sec, lo, hi, when in ((31, 2.9, 3.4, 'October 2020 (already falling at the first image)'), (97, 2.9, 3.2, 'September 2025')):
    v = [(float(r['bjd_tdb_minus_2457000']), float(r['light_above_rest_e_per_s'])) for r in rd('tess_outbursts.csv') if int(r['sector']) == sec]; top = max(y for _, y in v); check(f'TESS outburst of {when}, height', 2.5 * math.log10(1 + top / REST), lo, hi, 'mag'); w = [t for t, y in v if y > .05 * top]; check('  above 5% of its peak', max(w) - min(w), 3.5, 5, 'd')
for m, lo, hi in ((.1, .2, .21), (.3, .29, .305)): q = m / .8; check(f'Roche lobe of a {m} solar-mass companion', (6.6743e-8 * (.8 + m) * 1.98841e33 * (P * 86400) ** 2 / 4 / math.pi ** 2) ** (1 / 3) / 6.957e10 * .49 * q ** (2 / 3) / (.6 * q ** (2 / 3) + math.log(1 + q ** (1 / 3))), lo, hi, 'solar radii')
check('distance from the Gaia DR4 parallax', 1000 / (.703 + .055), 1300, 1340, 'pc')
print('ALL OK' if not bad else 'FAILED: ' + ', '.join(bad)); raise SystemExit(bool(bad))
