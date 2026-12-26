"""Independent timing in ZTF and a brightness check from NEOWISE."""
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
SID = 1863548552693642496
root = Path(__file__).resolve().parent


def extract(cache):
    z = pd.read_csv(cache/f'{SID}.ztf')
    print('ZTF input', len(z))
    z = z[(z.catflags == 0) & (z.magerr.between(.001, .12)) & (
        z.programid == 1) & (z.field == 687) & z.filtercode.isin(['zg', 'zr'])].copy()
    z['night'] = np.floor(z.mjd)
    z = z.groupby(['filtercode', 'night'], as_index=False)[
        ['mjd', 'mag', 'magerr']].median()
    z.to_csv(root/'ztf_nights.csv', index=False, float_format='%.8f')
    cols = 'ra dec a b w1 e1 w2 e2 t chi q frame flags dist ang'.split()
    d = pd.read_csv(cache/f'{SID}.ctrl', sep=r'\s+', comment='\\', names=cols, skiprows=next(k for k,
                    line in enumerate(open(cache/f"{SID}.ctrl")) if line.startswith("|"))+4, na_values='null', dtype=str)
    d = d[d.ra != '|'].drop(columns=['a', 'b', 'flags']).apply(
        pd.to_numeric, errors='coerce')
    print('NEOWISE input', d.t.count())
    d = d[(d.frame > 0) & (d.e1 < .2) & (d.chi < 4)].dropna(
        subset=['ra', 'dec', 'w1', 't']).sort_values('t').reset_index(drop=True)
    d['visit'] = (d.t.diff() > 25).cumsum()
    xy = np.column_stack(((d.ra-309.034114)*.8413, d.dec-32.720900))*3600
    tree = cKDTree(xy)
    available = np.ones(len(d), dtype=bool)
    # Collect candidate comparison stars once each, preferentially centering
    # on positions with the highest detection density in the archive.
    n = tree.query_ball_point(xy, 1.4, return_length=True)
    out = []
    for j in [-1, *np.argsort(-n)]:
        if j != -1 and (not available[j] or n[j] < 95):
            continue
        pt = xy[j] if j != -1 else [0, 0]
        jj = tree.query_ball_point(pt, 1.5)
        available[tree.query_ball_point(pt, 7.)] = False
        x = d.iloc[jj]
        if j != -1 and (not 12.0 < x.w1.median() < 14.2 or x.visit.nunique() < 17):
            continue
        g = x.groupby('visit').agg(ra=('ra', 'median'), dec=('dec', 'median'), t=('t', 'median'), n=(
            'w1', 'size'), w1=('w1', 'median'), w2=('w2', 'median'), sd=('w1', 'std')).reset_index()
        g['star'] = len(out)
        out.append(g[g.n >= 5])
    pd.concat(out).to_csv(root/'wise_visits.csv',
                          index=False, float_format='%.7f')


def pspl(t, t0, te, u0):
    r = ((t-t0)/te)**2+u0**2
    return (r+2)/np.sqrt(r*(r+4))


def check():
    z = pd.read_csv(root/'ztf_nights.csv')
    r = (z.filtercode == 'zr').astype(int).values

    def resid(p):
        t0, te, u0, m1, m2 = p
        m = np.where(r, m2, m1)-2.5*np.log10(pspl(z.mjd, t0, te, u0))
        return (m-z.mag)/np.hypot(z.magerr, .016)
    p = least_squares(resid, [58722., 80, .6, 18.7, 17], loss='soft_l1').x
    t0 = p[0]
    print('ZTF g,r nights', len(z)-sum(r), sum(r), 'simple unblended fit', p)
    w = pd.read_csv(root/'wise_visits.csv')
    w['dt'] = w.t-t0
    w = w.join(w[(w.dt.abs() > 300)].groupby(
        'star').w1.median().rename('base'), on='star')
    w['bright'] = w.base-w.w1
    print('NEOWISE stars incl target', w.star.nunique())
    print(w[(w.star == 0) & (w.dt.abs() < 240)][['visit', 't',
          'dt', 'n', 'bright']].round(4).to_string(index=False))
    for v in w[(w.star == 0) & (w.dt.abs() < 130)].visit:
        q = w[(w.visit == v) & (w.star > 0)].bright.dropna()
        print('controls visit, N, median, MAD, max', v, len(q),
              q.median(), (q-q.median()).abs().median(), q.max())
    return z, p, w


if __name__ == '__main__':
    check()
