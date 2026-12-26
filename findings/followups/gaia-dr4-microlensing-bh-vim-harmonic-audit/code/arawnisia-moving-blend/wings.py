"""Predict the detector signature of the no-centroid-deflection fit."""
from functools import lru_cache
import numpy as np
import pandas as pd
from fit import HERE

SCALE = 58.93  # milliarcsec per along-scan sample


@lru_cache(maxsize=1)
def windows():
    z = pd.concat([pd.read_csv(HERE/f'windows_{i}.csv').assign(star=i)
                   for i in range(6)], ignore_index=True)
    # Time group spans repeated CCDs of one source and contemporaneous references.
    t = z.t.to_numpy()
    z['visit'] = np.searchsorted(np.sort(t)[np.r_[True, np.diff(np.sort(t)) > .02]], t, side='right')-1
    a = np.deg2rad(z.theta.to_numpy())
    u = np.c_[np.sin(a), np.cos(a)]
    p = z[[f'p{i}' for i in range(12)]].to_numpy()
    return z, u, p


def projected(r, coeff=None):
    z, u, p = windows()
    v = r.v if coeff is None else coeff
    delta = v[:2]+(z.t.to_numpy()-r.d.p[0])[:, None]*v[2:]/365.25
    return -np.sum(u*delta, axis=1)/(1-r.d.fs)/SCALE


def inject(p, dx, f):
    """Inject in measured profiles, keeping the primary peak at its original position."""
    x = np.arange(12)[None, :]-dx[:, None]
    j = np.floor(x).astype(int)
    w = x-j
    y = (1-w)*np.take_along_axis(p, j.clip(0, 11), axis=1)
    y += w*np.take_along_axis(p, (j+1).clip(0, 11), axis=1)
    return f*p+(1-f)*y


def contrasts(r, coeff=None, ccd=None, pick=(3,4)):
    z, u, p = windows()
    dx = projected(r, coeff)
    k = np.rint(dx).astype(int)
    i = np.argmax(p, axis=1)
    keep = np.isin(abs(k), pick) & (i-abs(k)>=1) & (i+abs(k)<=10)
    if ccd is not None:
        keep &= (z.ccd.to_numpy()%2 == ccd)
    i, k, p, dx = i[keep], k[keep], p[keep], dx[keep]
    h = z.loc[keep, ['tid', 'visit', 't', 'star', 'ccd', 'theta']].copy()
    j = np.arange(len(h))
    def contrast(image):
        def value(offset):
            return sum(image[j, i+offset+a] for a in (-1, 0, 1))
        return (value(k)-value(-k))/np.maximum(value(0), 1.)
    h['dx'] = dx
    h['raw'] = contrast(p)
    for sign, col in [(1,'plus'),(-1,'minus')]:
        h[col] = contrast(inject(p, sign*dx, r.d.fs))
    return h


def by_visit(h, minimum=3):
    z = h.groupby(['visit', 'star']).agg(t=('t','median'), n=('ccd','size'),
        dx=('dx','median'), raw=('raw','median'), plus=('plus','median'),
        minus=('minus','median')).reset_index()
    g = z[z.star != 0].groupby('visit')
    c = g[['raw','plus','minus']].median()
    c['nref'] = g.size()
    a = z[z.star == 0].set_index('visit').join(c, rsuffix='_ref').dropna()
    a = a[a.nref >= minimum].sort_values('t').copy()
    a['actual'] = a.raw-a.raw_ref
    a['positive'] = a.plus_ref-a.raw_ref
    a['negative'] = a.minus_ref-a.raw_ref
    a['block'] = (a.t.diff() > 3).cumsum()
    return a


def resample(a, n=5000):
    rng = np.random.default_rng(261225)
    cols = ['actual','positive','negative']
    groups = [g[cols].to_numpy() for _, g in a.groupby('block')]
    means = np.array([np.concatenate([groups[i] for i in idx]).mean(axis=0)
                      for idx in rng.integers(len(groups), size=(n,len(groups)))])
    return np.percentile(means, [2.5, 97.5], axis=0)


def describe(r, **kwargs):
    z = contrasts(r, **kwargs)
    a = by_visit(z)
    m = a[['actual','positive','negative']].mean()
    print(f'{r.d.fs} {r.d.alt} {str(kwargs)} {len(a)} visits {a.n.sum()} CCDs '
          f'{a.block.nunique()} blocks {m.to_numpy().round(4)}')
    return a
