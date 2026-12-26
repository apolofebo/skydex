"""Slow brightness changes of nearby Little Red Dot candidates in ZTF, from 90-day mean magnitudes. Needs Python 3 and numpy; no network. Usage: python analyze.py"""
import csv
from pathlib import Path
import numpy as np
H = Path(__file__).parent; read = lambda f: list(csv.DictReader(open(H / f, encoding='utf-8')))
O = {r['id']: r for r in read('objects.csv')}; L = {}
for r in read('means_a.csv') + read('means_b.csv'): L.setdefault((r['id'], r['band']), []).append((int(r['bin']), float(r['mag']), float(r['err'])))
L = {k: np.array(v).T for k, v in L.items()}
def scatter(k):                                               # scatter beyond the measurement errors, in mag
    if k not in L: return np.nan
    _, y, e = L[k]; v = 0.
    for _ in range(30): w = 1 / (e ** 2 + v); m = (w * y).sum() / w.sum(); v = max(0, v + (w ** 2 * ((y - m) ** 2 - e ** 2 - v)).sum() / (w ** 2).sum())
    return np.sqrt(v)
def joint(i):                                                 # shared green and red change: root of the covariance, permutation probability
    if (i, 'g') not in L or (i, 'r') not in L: return None
    a, b = L[i, 'g'], L[i, 'r']; c = np.intersect1d(a[0], b[0])
    if len(c) < 8: return None
    x = a[1][np.isin(a[0], c)]; y = b[1][np.isin(b[0], c)]; x = x - x.mean(); y = y - y.mean(); k = (x * y).mean(); g = np.random.default_rng(1); return np.sign(k) * np.sqrt(abs(k)), np.mean([(x * g.permutation(y)).mean() >= k for _ in range(4000)])
S = {i: (scatter((i, 'g')), scatter((i, 'r'))) for i in O}; J = {i: joint(i) for i in O}; grp = lambda g: [i for i in O if O[i]['group'] == g]
print('Group, objects with both bands, joint change: median, 5 and 95 % quantile (mag), and number above 0.066 mag with p < 0.01')
for g in ('quasar', 'galaxy', 'neighbour', 'candidate'): q = [J[i] for i in grp(g) if J[i]]; a = [x[0] for x in q]; print(f'   {g:10s} {len(q):4d}  {np.median(a):.3f} {np.quantile(a, .05):.3f} {np.quantile(a, .95):.3f}  {sum(x[0] > .066 and x[1] < .01 for x in q)}')
print('   red scatter medians:', {g: round(float(np.nanmedian([S[i][1] for i in grp(g)])), 3) for g in ('quasar', 'galaxy', 'neighbour', 'candidate')})
print('\nObject, red mag, scatter green, red; joint change, p; rank among quasars within 0.1 in redshift and 0.7 mag')
for i in grp('confirmed') + grp('candidate'):
    j = J[i]; o = O[i]; t = ''
    if j and o['group'] == 'candidate': q = [J[k][0] for k in grp('quasar') if J[k] and abs(float(O[k]['redshift']) - float(o['redshift'])) < .1 and abs(float(O[k]['ztf_r_mag']) - float(o['ztf_r_mag'])) < .7]; t = f'more variable than {sum(x < j[0] for x in q)} of {len(q)}'; t += '  VARIABLE' if j[0] > .066 and j[1] < .01 else '  QUIET' if j[0] < .04 and S[i][1] < .03 else '  open'
    print(f"   {o['name']:27s} {o['ztf_r_mag']}  {S[i][0]:.3f} {S[i][1]:.3f}  " + (f'{j[0]:.3f} {j[1]:.4f}  {t}' if j else 'one band only'))
