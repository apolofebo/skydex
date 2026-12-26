"""Replay Arawnisia's time-dependent scan profile and independent photometry."""
import numpy as np
import pandas as pd
from profiles import SID, root, peak, pa, robust
import photometry


def calibrate():
    v = pd.read_csv(root/'visits.csv')
    bg = v[(v.id != SID) & (v.t < peak-200)].groupby('id').width.median()
    refs = v[v.id != SID].copy()
    refs['resid'] = refs.width-refs.id.map(bg)
    out = []
    for sid, x in v.groupby('id'):
        cam = refs[refs.id != sid].groupby(
            'epoch').resid.agg(['median', 'count'])
        h = x.join(cam, on='epoch')
        h = h[h['count'] >= 5].copy()
        h['net'] = h.width-h['median']
        out.append(h)
    return pd.concat(out, ignore_index=True)


def matrix(x, axis=pa):
    a = 2*np.deg2rad(x.theta.values-axis)
    q = ((x.t.values-peak)/1461.)**2
    return np.column_stack((np.ones(len(a)), np.cos(a), np.sin(a), q*(1+np.cos(a))/2, q, q*np.sin(a)))


def coeff(x, mask=(0, 1, 2, 3), axis=pa, y='net'):
    X = matrix(x, axis)[:, list(mask)]
    return robust(X, x[y].values)[0]


def shape(x):
    b = coeff(x, (0, 1, 2))
    angle = (pa+np.rad2deg(np.arctan2(b[2], b[1]))/2) % 180
    return np.array([len(x), *b, np.hypot(*b[1:3]), angle])


def intervals(x):
    # Resample 3-day observing groups to retain repeated scans.
    groups = np.cumsum(np.diff(x.t.values, prepend=0) > 3)
    bins = [np.flatnonzero(groups == k) for k in np.unique(groups)]
    rand = np.random.default_rng(20261225)
    X = matrix(x)
    y = x.net.values
    b = []
    for j in range(2000):
        g = np.concatenate([bins[k]
                           for k in rand.integers(0, len(bins), len(bins))])
        b.append([robust(X[g, :n], y[g])[0][3] for n in (4, 5)])
    return len(bins), np.percentile(b, [2.5, 50, 97.5], axis=0)


def diagnostics(verbose=True):
    g = calibrate()
    pre = g[g.t < peak-200]
    a = pre[pre.id == SID].sort_values('t')
    cuts = [a, a[a.t < a.t.median()], a[a.t >= a.t.median()]]
    slopes = np.array([coeff(x)[3] for i, x in pre.groupby('id') if i != SID])
    inj = pd.read_csv(root/'injections.csv')
    grid = inj.groupby(['kind', 'sep', 'id'])[['t', 'theta', 'width']].apply(
        lambda h: coeff(h, y='width')[3]).reset_index(name='slope')
    b = coeff(a)
    n, interval = intervals(a)
    if verbose:
        print('target incl peak', len(g[g.id == SID]), 'pre CCDs', a.n.sum(
        ), 'pre groups', n, 'minimum reference count', int(a['count'].min()))
        print('N, intercept, cos2, sin2, amplitude, axis')
        for x in cuts:
            print(shape(x).round(5))
        print('target intercept,cos2,sin2,q cos²', b)
        print('95% group bootstrap, standard and free time drift', interval)
        print('refs, median, min, max', len(slopes),
              np.median(slopes), slopes.min(), slopes.max())
        print('free drift', coeff(a, (0, 1, 2, 3, 4)))
        print('all epochs', coeff(g[g.id == SID]))
        print('axis, slope', [(axis, round(coeff(a, axis=axis)[3], 5))
              for axis in [21, 36, 51, 81, 126]])
        print('raw before epoch subtraction', coeff(a, y='width'))
        print('angles 0..179, absolute slope without isotropic drift >= IPD slope',
              sum(abs(coeff(a, axis=k)[3]) >= abs(b[3]) for k in range(180)))
        print('injection responses')
        print(grid.groupby(['kind', 'sep']).slope.agg(
            ['median', 'min', 'max']).round(5))
    return g, a, cuts, slopes, grid, b, interval


if __name__ == '__main__':
    photometry.check()
    diagnostics()


def sensitivity():
    from profiles import fit
    g = calibrate()
    a = g[(g.t < peak-200) & (g.id == SID)].sort_values('t').copy()
    t = pd.read_csv(root/'target_ccds.csv')
    for label, arr in [('all', t), ('even', t[t.ccd % 2 == 0]), ('odd', t[t.ccd % 2 == 1])]:
        for beta in (1.5, 2., 3.):
            im = arr[['p'+str(j) for j in range(12)]].values
            v = fit(im, beta=beta)[:, 2]
            a['raw'] = a.epoch.map(
                pd.Series(v, index=arr.epoch).groupby(level=0).mean())
            print('uncorrected profiles', label, beta,
                  round(coeff(a.dropna(), y='raw')[3], 6))
    x = matrix(a)
    for k in (0, 1, 2, 3):
        q = ((peak-a.t.values)/1461+k/4)**2
        _, r = robust(np.c_[x[:, :3], q*(1+x[:, 1])/2], a.net.values)
        print('assumed closure offset in years, mean absolute residual',
              k, round(np.abs(r).mean(), 6))
    z = pd.read_csv(root/'ztf_nights.csv')
    r = z.pivot(index='night', columns='filtercode', values='mag').dropna()
    r['gr'] = r.zg-r.zr
    dt = abs(r.index-peak-55197)
    for h in (r[dt < 25], r[dt > 300]):
        print('paired nights, median g-r', len(h), round(h.gr.median(), 5))


if __name__ == '__main__':
    sensitivity()


def free_angle():
    g = calibrate()
    a = g[(g.t < peak-200) & (g.id == SID)].sort_values('t').copy()
    X = matrix(a)
    X[:, 3] = X[:, 3]*2-X[:, 4]
    b, r = robust(X, a.net.values)
    print('free axis, 2 x quadrupole amplitude, isotropic coefficient',
          (pa+np.rad2deg(np.arctan2(b[5], b[3]))/2) % 180, 2*np.hypot(b[3], b[5]), b[4])


if __name__ == '__main__':
    free_angle()


def independent_stars():
    v = pd.read_csv(root/'visits.csv')
    refs = v[v.id != SID].copy()
    refs['w'] = refs.width - \
        refs.id.map(refs[refs.t < peak-200].groupby('id').width.median())
    bg = refs.groupby('epoch').w.agg(['median', 'count'])
    h = pd.read_csv(root/'holdout.csv').join(bg, on='epoch')
    h = h[(h.t < peak-200) & (h['count'] >= 5)].copy()
    h['net'] = h.width-h['median']
    estimates = [coeff(x)[3] for k, x in h.groupby('id')]
    print('out-of-sample stars, min, max, visits', len(estimates),
          np.min(estimates), np.max(estimates), len(h))


if __name__ == '__main__':
    independent_stars()
