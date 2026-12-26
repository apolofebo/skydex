"""Recomputes the numbers of the entry from the tables here (standard library, a second)."""
import os, re, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import measure as M
n = bad = 0


def check(what, got, want):
    global n, bad
    n += 1; ok = str(got) == str(want); bad += not ok
    if not ok or '-v' in sys.argv: print('ok ' if ok else 'BAD', what, got, 'quoted', want)


R = M.measure(); S = M.rd('results.csv'); check('rows of results.csv', len(S), len(R))
for a, b in zip(R, S):
    for k in a: check(a['what'] + ' ' + k, a[k], b[k])
V = {}; W = {}
for r in R: V.setdefault(r['what'], []).append(r['value']); W.setdefault(r['what'], []).append(r['when'])
for k, i, v, w in (('Gaia G usual', 0, 15.4, None), ('Gaia G usual swing, 5 to 95 per cent', 0, .48, None), ('Gaia steepest drop per 30 days', 0, 1.42, None), ('VISTA Ks nights', 0, 16, None), ('VISTA Ks rises on every night from November 2017 to September 2018', 0, 1, None),
                   ('VISTA Ks rise, November 2017 to September 2018', 0, 1.9, None), ('VISTA Ks fade', 0, 2.7, '2017-11-23'), ('VISTA J fade', 0, 4.4, '2018-01-07'), ('comparison stars, largest range in Ks', 0, .05, '8 stars'), ('NEOWISE W1 fade', 0, 1.06, '2017-09-11'), ('NEOWISE W1 fade', 1, 1.01, '2018-03-04'), ('NEOWISE W2 fade', 0, .47, '2017-09-11'), ('NEOWISE W2 fade', 1, .35, '2018-03-04'),
                   ('AllWISE 2010 W1, below usual', 0, .62, None), ('SkyMapper i fade, at least (3 sigma)', 0, 4.1, '2018-02-14'), ('OGLE-IV I first', 0, 16.8, '2010-03-06'), ('OGLE-IV I from August 2011', 0, 14.1, None), ('Gaia fade on that day (W1, 2017-09)', 0, 3.3, None),
                   *[(f'early March 2018, fade in {b}', 0, v, None) for b, v in (('G', 4.9), ('J', 3.8), ('Ks', 2.2), ('W1', 1.0), ('W2', .3))], *[(f'early March 2018, fine soot scaled to J, {b}', 0, v, None) for b, v in (('G', 6.6), ('J', 3.8), ('Ks', 2.2), ('W1', 1.4), ('W2', 1.0))]):
    check(k, V[k][i], v)
    if w: check(k + ' date', W[k][i], w)
check('Gaia fade', round(V['Gaia G fade'][0], 1), 5.6); check('Gaia fade date', W['Gaia G fade'][0], '2017-12-13'); check('a 170th', round(V['Gaia factor'][0], -1), 170); check('usual infrared level good to 0.2', max(V['J range of the older values'][0], V['Ks range of the older values'][0]) / 2 < .2, True)
w = [m for t, m in M.LC['NEOWISE', 'W1'] if 2017 < M.year(t) < 2017.3]; check('normal in March 2017', abs(w[0] - V['NEOWISE W1 usual'][0]) < .05, True)
Q = {}
for r in M.rd('colours.csv'): Q.setdefault(r['class'], []).append([float(r['j_mag']) - float(r['h_mag']), float(r['h_mag']) - float(r['k_mag']), float(r['k_mag']), float(r['gaia_bp_rp'] or 0)])
s, d, K = Q['candidate'][0], Q['DY Per'][0], Q['R CrB']; near = [k for k in K if 1.1 < k[0] < 1.5]
for w, g, v in (('J-H', s[0], 1.22), ('H-K', s[1], .74), ('BP-RP', s[3], 3.05), ('DY Per J-H', d[0], 1.18), ('DY Per H-K', d[1], .78), ('DY Per BP-RP', d[3], 3.01)): check(w, f'{g:.2f}', f'{v:.2f}')
check('known R CrB stars', len(K), 28); B = [k[3] for k in K if k[3]]; check('with a Gaia colour', len(B), 27); check('these are bluer in BP-RP', max(B) < s[3] - .4, True); check('all a magnitude fainter in Ks', min(k[2] for k in K) - V['Ks usual, 2MASS and DENIS'][0] > 1, True)
check('similar J-H', len(near), 4); check('their H-K redder by half a magnitude or more', min(k[1] for k in near) > s[1] + .5, True); check('carbon stars', len(Q['carbon star']), 147)
check('carbon stars as red as this one in J-H and H-K, within 0.1', sum(abs(k[0] - s[0]) < .1 and abs(k[1] - s[1]) < .1 for k in Q['carbon star']) >= 10, True)
E = os.path.join(H, '..', '..', os.path.basename(H) + '.md')
if os.path.exists(E):
    t = [[c.strip() for c in l.strip('|').split('|')] for l in open(E, encoding='utf-8').read().split('\n') if re.match(r'\| (Gaia G|VISTA|NEOWISE|SkyMapper i) ', l)]; check('rows of the table', len(t), 6)
    for c, b, d in zip(t, ('G', 'i', 'J', 'Ks', 'W1', 'W2'), (5.6, 4.1, 4.4, 2.7, 1.1, .5)):
        check(b + ' deepest printed', float(re.search(r'\d+\.\d+', c[2]).group()), d)
        if c[3]: check(b + ' March printed', float(c[3]), V[f'early March 2018, fade in {b}'][0]); check(b + ' soot printed', float(c[4].split(' ')[0]), V[f'early March 2018, fine soot scaled to J, {b}'][0])
print(f'{n} numbers checked, {bad} differ'); sys.exit(1 if bad else 0)
