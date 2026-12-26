"""Recomputes the numbers quoted in the entry from lightcurves.csv, stars.csv and spectra.csv (standard library, a second).
1) the five result tables, 2) every number of the text, 3) the rows of the entry's table, if the entry lies two folders up."""
import csv, os, re, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import measure as M
bad = n = 0


def check(what, got, want, tol=0.0):
    global bad, n
    n += 1; ok = got == want if isinstance(want, str) else abs(got - want) <= tol + 1e-9
    if not ok: bad += 1
    if not ok or '-v' in sys.argv: print('ok ' if ok else 'BAD', what, got, 'entry says', want)


T = {}
for f, fn in M.TABLES.items():
    T[f] = fn(); s = M.rd(f); check(f + ' rows', len(s), len(T[f]))
    for a, b in zip(T[f], s):
        for k in a: check(f'{f} {list(a.values())[0]} {k}', str(a[k]), b[k])
F = {r['star']: r for r in T['fades.csv']}; P = {(r['star'], r['telescope'], r['filter']): r for r in T['same_fade.csv']}; O = {r['what']: r['value'] for r in T['others.csv']}
W = {r['star']: r for r in T['pulses.csv'] if r['survey'] != 'OGLE-III'}; W['J1816'] = next(r for r in T['pulses.csv'] if r['star'] == 'J1816' and r['survey'] == 'Gaia')
ROW = {'J0112': (3.8, 'May 2018', 'SkyMapper', 'i', 2.4), 'J0553': (3.2, 'Jul 2019', 'SkyMapper', 'r', 3.1), 'J1741': (1.7, 'Aug 2019', 'SkyMapper', 'i', 1.5), 'C2479': (2.0, 'Feb 2017', 'SkyMapper', 'r', 1.9), 'CGCS4435': (2.0, 'Apr 2018', 'ZTF', 'r', 2.3), 'J0054': (2.6, 'Mar 2019', 'SkyMapper', 'i', 1.9), 'J0823': (2.3, 'Mar 2018', 'SkyMapper', 'z', 1.3), 'J1816': (3.7, 'Feb 2018', 'SkyMapper', 'i', 2.0), 'J0633': (2.4, 'Oct 2019', 'ZTF', 'r', 3.0)}
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def month(y):
    import datetime
    d = datetime.date(int(y), 1, 1) + datetime.timedelta(days=(y - int(y)) * 365.25); return f'{MON[d.month - 1]} {d.year}'


for k, (d, when, tel, b, d2) in ROW.items():
    check(k + ' fade in Gaia', F[k]['fade_mag'], d, .051); check(k + ' same fade in ' + tel, P[k, tel, b]['fade_mag'], d2, .051)
    if k != 'J0553': check(k + ' month', month(F[k]['deepest']), when)
check('J0553 deepest', F['J0553']['deepest'], 2019.5, .01)
for k, a, g in (('J0112', 2.4, 2.4), ('J0054', 1.9, 1.9)): check(k + ' SkyMapper', P[k, 'SkyMapper', 'i']['fade_mag'], a, .051); check(k + ' Gaia, same dates', P[k, 'SkyMapper', 'i']['gaia_same_dates'], g, .051)
check('J0553 SkyMapper', P['J0553', 'SkyMapper', 'r']['fade_mag'], 3.1, .051); check('J0553 Gaia, same dates', P['J0553', 'SkyMapper', 'r']['gaia_same_dates'], 3.1, .051)
check('J0112 as a factor', 10 ** (.4 * F['J0112']['fade_mag']), 32, .5); check('J0553 in VISTA', O['J0553 VISTA Ks, below usual (mag)'], .6, .051)
check('J0112 steepest', F['J0112']['fastest_drop_per_30d'], 1.1, .051); check('others drop more slowly', max(F[k]['fastest_drop_per_30d'] for k in F if k != 'J0112'), .63, .01)
S6 = [F[k]['usual_swing'] for k in ('J0112', 'J0553', 'J1741', 'C2479', 'CGCS4435')]; S4 = [F[k]['usual_swing'] for k in ('J0054', 'J0823', 'J1816', 'J0633')]
for w, g, q in (('steady stars, least', min(S6), .3), ('steady stars, most', max(S6), .5), ('swinging stars, least', min(S4), .9), ('swinging stars, most', max(S4), 1.1)): check(w, g, q, .051)
check('bluer light fell more, stars', sum(F[k]['fade_bp_median'] > F[k]['fade_rp_median'] for k in F), 8)
N3 = [P[k, 'NEOWISE', 'W1']['fade_mag'] for k in ('J0112', 'J0054', 'J0823')]; check('3.4 micron fades, least', min(N3), .65, .006); check('3.4 micron fades, most', max(N3), .95, .006)
check('J0553 at 4.6 microns', O['J0553 brightening at 4.6 microns (mag)'], .8, .051); check('J1741 one picture', O['J1741 deepest SkyMapper r picture (mag)'], 3.8, .051)
for k, p, a in (('J0054', 309, .8), ('J0823', 203, .8), ('J1816', 316, 1.5)): check(k + ' period', W[k]['period_d'], p); check(k + ' swing', W[k]['full_swing_mag'], a, .051); check(k + ' wave explains at least half', float(W[k]['share_explained'] >= .5), 1)
for k in ('J0553', 'J0112'): check(k + ' no deep fade in OGLE-III', float(O[k + ' full range in OGLE-III I (mag)'] < .75), 1)
B = {r['star']: r for r in T['bands.csv']}; m = [k for k in B if k.startswith('M giant')][0]; check('carbon band 516 nm, least of nine', min(B[k]['c2_516nm'] for k in F), .6, .01); check('M giant, carbon band below 0.15', float(max(B[m]['c2_516nm'], B[m]['c2_563nm']) < .15), 1); check('carbon band 563 nm, least of nine', min(B[k]['c2_563nm'] for k in F), .46, .01)
pr = [float(s['gaia_dr4_class_probability']) for s in M.STARS]; check('class probability, least', min(pr), .51, .001); check('class probability, most', max(pr), 1.0, .001); check('all tagged RCB', sum(s['gaia_dr4_class'] == 'RCB' for s in M.STARS), 9)
D7 = [F[k]['fade_mag'] for k in ROW if ROW[k][2] == 'SkyMapper']; check('SkyMapper stars', len(D7), 7); check('their fades, least', min(D7), 1.7, .051); check('their fades, most', max(D7), 3.8, .051); check('J0112 G', F['J0112']['usual_g'], 15.6, .051)
Q = {}; A = {}
for r in M.rd('colours.csv'):
    j, h, k = float(r['j_mag']), float(r['h_mag']), float(r['k_mag']); v = (h - k - .6 * (j - h), j - h); Q.setdefault(r['class'], []).append(v); A[r['name']] = v[0]
K = sorted(v[0] for v in Q['carbon star']); check('carbon stars', len(K), 147); check('colour, 5 per cent', K[7], -.26, .01); check('colour, 95 per cent', K[139], -.01, .01); check('R CrB stars', len(Q['R CrB']), 28); check('DY Per', A['DY Per'], .07, .006)
check('R CrB stars at 0.2 or more', sum(v[0] >= .195 for v in Q['R CrB']), 26); check('the others are warm', float(all(v[1] < .4 for v in Q['R CrB'] if v[0] < .195)), 1)
for k, v in (('J0112', -.25), ('C2479', -.09), ('J0553', -.07), ('CGCS4435', -.04), ('J0054', -.01), ('J1741', .10), ('J0633', .17), ('J0823', .24), ('J1816', .38)): check(k + ' colour', A[k], v, .006)
check('J0633 in 2016', O['J0633 earlier Gaia fade (mag)'], 3.8, .051)
E = os.path.join(H, '..', '..', os.path.basename(H) + '.md')
if os.path.exists(E):
    t = [l for l in open(E, encoding='utf-8').read().split('\n') if l.startswith('| ') and '°' not in l]; check('rows in the entry', len(t), 9)
    for s in M.STARS:
        l = [x for x in t if x.startswith('| ' + s['name'])]; check(s['name'] + ' in the entry', len(l), 1)
        if l:
            c = [x.strip() for x in l[0].strip('|').split('|')]; ra, de = [float(x.replace('−', '-')) for x in c[1].split(',')]
            check(s['star'] + ' RA', ra, float(s['ra_deg']), .00006); check(s['star'] + ' Dec', de, float(s['dec_deg']), .00006); d, when, tel, b, d2 = ROW[s['star']]
            check(s['star'] + ' fade printed', float(c[2].split(',')[0]), d, .001); check(s['star'] + ' month printed', c[2].split(', ')[1], when); check(s['star'] + ' telescope printed', c[3].split(' ')[0], tel); check(s['star'] + ' second fade printed', float(re.search(r': ([\d.]+)', c[3]).group(1)), d2, .001)
print(f'{n} numbers checked, {bad} differ'); sys.exit(1 if bad else 0)
