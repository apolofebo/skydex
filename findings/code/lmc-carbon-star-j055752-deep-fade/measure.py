"""Measures the fades of LMC star J055752 from the tables here (standard library, a second). Writes results.csv."""
import csv, datetime, math, os
from statistics import mean, median

H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(H, f), encoding='utf-8')))
year = lambda mjd: 2000 + (mjd - 51544.5) / 365.25
day = lambda mjd: (datetime.date(1858, 11, 17) + datetime.timedelta(days=int(mjd))).isoformat()
LC = {}
for r in rd('lightcurve.csv'): LC.setdefault((r['survey'], r['band']), []).append((float(r['mjd']), float(r['mag'])))
for v in LC.values(): v.sort()
OLD = rd('older.csv')
SOOT = {'G': .72, 'i': .78, 'J': 1.25, 'Ks': 2.15, 'W1': 3.4, 'W2': 4.6}          # wavelengths in microns


def at(c, t):
    for (a, x), (b, y) in zip(c, c[1:]):
        if a <= t <= b: return x + (y - x) * (t - a) / (b - a)
    raise ValueError(t)


def measure():
    o = []; add = lambda k, v, w='': o.append({'what': k, 'value': v, 'when': w})
    g = LC['Gaia', 'G']; us = [m for t, m in g if year(t) < 2017.15]; N = median(us); m, t = max((m, t) for t, m in g)
    add('Gaia G usual', round(N, 2), '2014 to early 2017'); q = sorted(us); p = lambda f: q[int(f * (len(q) - 1))] + (q[min(int(f * (len(q) - 1)) + 1, len(q) - 1)] - q[int(f * (len(q) - 1))]) * (f * (len(q) - 1) % 1); add('Gaia G usual swing, 5 to 95 per cent', round(p(.95) - p(.05), 2))
    add('Gaia G fade', round(m - N, 2), day(t)); add('Gaia factor', round(10 ** (.4 * (m - N)))); tG = t
    add('Gaia steepest drop per 30 days', round(max((y - x) / (b - a) * 30 for i, (a, x) in enumerate(g) for b, y in g[i + 1:] if 20 < b - a < 100 and b <= tG + .5), 2)); add('Gaia last visit, below usual', round(g[-1][1] - N, 2), day(g[-1][0]))
    K0 = mean(float(r['mag']) for r in OLD if r['band'] == 'Ks'); J0 = mean(float(r['mag']) for r in OLD if r['band'] == 'J'); add('Ks usual, 2MASS and DENIS', round(K0, 2)); add('J usual, 2MASS and DENIS', round(J0, 2))
    for b in ('J', 'Ks'): v = [float(r['mag']) for r in OLD if r['band'] == b]; add(b + ' range of the older values', round(max(v) - min(v), 2))
    k = LC['VISTA', 'Ks']; j = LC['VISTA', 'J']; m, t = max((m, t) for t, m in k); add('VISTA Ks faintest', round(m, 2), day(t)); add('VISTA Ks fade', round(m - K0, 1), day(t)); add('VISTA Ks nights', len(k)); m, t = max((m, t) for t, m in j); add('VISTA J faintest', round(m, 2), day(t)); add('VISTA J fade', round(m - J0, 1), day(t))
    s = [m for t, m in k if 58080 < t < 58400]; add('VISTA Ks rises on every night from November 2017 to September 2018', int(all(b <= a for a, b in zip(s, s[1:])))); add('VISTA Ks rise, November 2017 to September 2018', round(s[0] - s[-1], 1))
    C = {}
    for r in rd('comparison_stars.csv'): C.setdefault((r['vmc_dr7_source'], r['band']), []).append(float(r['mag']))
    for b in ('Ks', 'J'): v = [max(m) - min(m) for (x, c), m in C.items() if c == b]; add(f'comparison stars, largest range in {b}', round(max(v), 2), f'{len(v)} stars')
    W = {}
    for b in ('W1', 'W2'):
        c = LC['NEOWISE', b]; u = median(m for t, m in c if year(t) < 2017.2); W[b] = u; add(f'NEOWISE {b} usual', round(u, 2))
        for lo, hi in ((2017.5, 2018), (2018, 2018.4)): m, t = next((m, t) for t, m in c if lo < year(t) < hi); add(f'NEOWISE {b} fade', round(m - u, 2), day(t)); add(f'Gaia fade on that day ({b}, {day(t)[:7]})', round(at(g, t) - N, 1))
        add(f'AllWISE 2010 {b}, below usual', round(next(float(r['mag']) for r in OLD if r['band'] == b) - u, 2), '2010')
    S = rd('skymapper_i.csv'); ref = [r for r in S if r['date'] < '2015']; f = [r for r in S if r['date'] == '2018-02-14'][0]; scale = int(f['bright_neighbour_counts']) / mean(int(r['bright_neighbour_counts']) for r in ref); st = mean(int(r['star_counts']) for r in ref) * scale
    add('SkyMapper i, star over noise', round(int(f['star_counts']) / int(f['empty_spot_scatter']), 1), f['date']); add('SkyMapper i fade, at least (3 sigma)', round(-2.5 * math.log10((max(int(f['star_counts']), 0) + 3 * int(f['empty_spot_scatter'])) / st), 1), f['date']); add('Gaia fade on that day (SkyMapper)', round(at(g, 58163.5) - N, 1))
    T = 58181.                                                                        # 4 March 2018, the NEOWISE visit
    L = {'G': at(g, T) - N, 'J': at(j + [(58200., j[-1][1])], T) - J0, 'Ks': at(k, T) - K0, **{b: next(m for t, m in LC['NEOWISE', b] if 2018 < year(t) < 2018.4) - W[b] for b in ('W1', 'W2')}}
    for b, v in L.items(): add(f'early March 2018, fade in {b}', round(v, 1)); add(f'early March 2018, fine soot scaled to J, {b}', round(L['J'] * SOOT['J'] / SOOT[b], 1))
    i = LC['OGLE-IV', 'I']; add('OGLE-IV I first', round(i[0][1], 1), day(i[0][0])); e = [m for t, m in i if year(t) > 2011.6]; add('OGLE-IV I from August 2011', round(median(e), 1)); add('OGLE-IV fade', round(i[0][1] - median(e), 1), day(i[0][0]))
    b = {b: {day(t): m for t, m in LC['Gaia', b]} for b in ('BP', 'RP')}; c = lambda a, z: median(b['BP'][d] - b['RP'][d] for d in b['BP'] if d in b['RP'] and a <= d <= z); add('Gaia BP-RP usual', round(c('2014', '2017-02-28'), 1)); add('Gaia BP-RP on the way down', round(c('2017-03-15', '2017-09-30'), 1)); add('Gaia BP-RP on the way back', round(c('2018-08', '2019-03'), 1))
    return o


if __name__ == '__main__':
    r = measure()
    with open(os.path.join(H, 'results.csv'), 'w', newline='', encoding='utf-8') as h: w = csv.DictWriter(h, list(r[0]), lineterminator='\n'); w.writeheader(); w.writerows(r)
    for x in r: print(x['what'], '|', x['value'], '|', x['when'])
