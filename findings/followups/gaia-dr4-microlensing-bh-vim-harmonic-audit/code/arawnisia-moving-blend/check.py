"""Offline replay. Includes stress tests and conditional, exploratory uncertainty estimates."""
import argparse
import numpy as np
import pandas as pd
from scipy.stats import chi2

from fit import HERE, evaluate, ellipse, gain, compare, light
from wings import windows, contrasts, by_visit, resample

SEED = 261225


def bootstrap(r, n=20000):
    """Condition on fitted light curve. Calibrate the larger gain over two orientations."""
    d = r.d
    bins = np.cumsum(np.r_[True, np.diff(d.t)>3])-1
    rng = np.random.default_rng(SEED)
    wild = rng.choice([-1.,1.], size=(n, bins.max()+1))[:, bins]
    results = []
    for x, model in [(d.U, r.s), (d.W, r.w)]:
        Q = np.linalg.qr(x)[0]
        vectors = [np.linalg.qr(l-Q@(Q.T@l))[0] for l in d.L]
        for mode in ['Gaussian', 'wild']:
            eps = (rng.normal(size=wild.shape) if mode=='Gaussian'
                   else wild*model.null.r/np.sqrt(1-np.sum(Q**2,axis=1)))
            stat = np.maximum.reduce([np.sum((eps@v)**2,axis=1) for v in vectors])
            results.append(int((stat>=model.delta).sum()))
    return results


def delete(r):
    d = r.d
    bins = np.cumsum(np.r_[True, np.diff(d.t)>3])
    z = []
    for b in np.unique(bins):
        m = bins != b
        s, w = [compare(x[m], d.y[m], [l[m] for l in d.L]) for x in (d.U, d.W)]
        z.append([s.delta, w.delta, np.linalg.norm(w.null.b[-2:])/(1-d.fs)])
    return np.asarray(z)


def hypotheses():
    rows = []
    for f, ground, alt, fixed in [
            (.89,False,'standard',None),(.89,True,'standard',None),
            (.89,False,'standard',0), (.89,False,'5p',None),
            (.89,False,'clean',None), (.89,False,'drift',None),
            (.89,False,'parallax',None),
            (.80,False,'standard',None),(.95,False,'standard',None),
            (.80,True,'standard',None),(.95,True,'standard',None)]:
        r = evaluate(fs=f, ground=ground, alt=alt, fixed=fixed)
        a = by_visit(contrasts(r)) if alt!='parallax' else None
        v = np.linalg.norm(ellipse(r),axis=1)
        rows.append(dict(fs=f, ground=ground, alt=alt, u0=r.d.p[2],
            n=len(r.d.t), static=r.s.delta, moving=r.w.delta,
            speed=r.speed, low=v.min(), high=v.max(),
            nvis=len(a) if a is not None else 0,
            actual=a.actual.mean() if a is not None else np.nan,
            plus=a.positive.mean() if a is not None else np.nan,
            minus=a.negative.mean() if a is not None else np.nan))
    return pd.DataFrame(rows)


def trajectories(r):
    """Explore a fixed sample of the four-dimensional conditional confidence region."""
    rng = np.random.default_rng(SEED)
    draws = rng.normal(size=(512,4))
    good = np.sum(draws**2,axis=1) < chi2.ppf(.95,4)
    rows = []
    for v in r.v+draws[good]@np.linalg.cholesky(r.C).T:
        a = by_visit(contrasts(r, coeff=v))
        rows.append([*v, len(a), a.block.nunique(), a.actual.mean(),
                    a.positive.mean(), a.negative.mean()])
    return pd.DataFrame(rows, columns='x y vx vy visits blocks actual positive negative'.split())


def main(write=False):
    r = evaluate()
    z, _, _ = windows()
    n = z.groupby('star').tid.nunique()
    assert (n == z.groupby('star').visit.nunique()).all()
    assert not z.duplicated(['tid','ccd']).any()
    print('Transits in raw wing test by star', n.to_numpy())
    print('Light curves. G only and then with all ZTF bands')
    for g in (False,True):
        sol = light(ground=g)
        print(len(sol.fun),'measurements. Fitted parameters', np.round(sol.x,5))
    print('ZTF band-nights', pd.read_csv(HERE/'ZTF.csv').filtercode.value_counts().to_dict())
    print('Pre-event inflation',r.d.infl)
    for label,b in [('Static',r.s),('Moving',r.w)]:
        print(label,'chi2 before and after fitting astrometric deflection',
              round(b.null.c,4),round(b.full.c,4),'change',round(b.delta,4))
    print('No centroid deflection. Weighted offset, drift and covariance',r.v,r.C)
    print('Magnitude of movement',r.speed,'mas/year')
    tests = hypotheses()
    print(tests.round(4).to_string(index=False))
    print('Delta chi2 vs upper relative speed in mas/year',
          {x:round(float(gain(r,x)),3) for x in (0,10,20,40,80,200)})
    ctrl = evaluate(name='Izanamisia')
    print('Control Izanamisia, same assumed fraction', ctrl.s.delta, ctrl.w.delta)
    for b in (r,ctrl):
        print(b.d.name, 'null counts out of 20000, static Gaussian, wild, moving Gaussian, wild',
              bootstrap(b))
        k = delete(b)
        print(len(k), 'leave-group-out fits. Static, moving and speed, min and max:')
        print(k.min(axis=0), k.max(axis=0))
    a = by_visit(contrasts(r))
    fields = ['actual','positive','negative']
    print('Matched transits, CCDs, blocks',len(a),a.n.sum(),a.block.nunique())
    print('Mean asymmetry, positive injection, negative injection')
    print(a[fields].mean().to_numpy())
    print('Grouped bootstrap percentiles, conditional on trajectory',resample(a))
    comparison = contrasts(r)
    comparison = comparison[comparison.star!=0]
    for j in (1,2,3,4,5):
        h = comparison.copy()
        h.loc[h.star==j,'star'] = 0
        b = by_visit(h)
        print('Control', j, len(b), b[fields].mean().to_numpy())
    for c in (0,1):
        h = by_visit(contrasts(r, ccd=c))
        print('CCD parity',c,len(h),h.n.sum(),h[fields].mean().to_numpy())
    for k in (3,4):
        h = by_visit(contrasts(r, pick=(k,)))
        print('Aperture distance',k,len(h),h.n.sum(),h[fields].mean().to_numpy())
    print('Chronological splits. Fit later Gaia only, check earlier images.')
    for year, cutoff in [(2016,2191),(2017,2557),(2018,2922)]:
        q = evaluate(cutoff=cutoff)
        h = contrasts(q)
        early = by_visit(h[h.t < cutoff-.1])
        print(year, len(q.d.y), q.speed, q.s.delta, q.w.delta, len(early), early.n.sum(),
              early.block.nunique(), early[fields].mean().to_numpy())
    years = (61399-55197-r.d.p[0])/365.25
    J = -np.c_[np.eye(2),np.eye(2)*years]/(1-r.d.fs)
    print('Linear forecast 2026-12-25. Blend minus source, East and North in mas,'
          ' marginal standard errors, separation')
    print(J@r.v, np.sqrt(np.diag(J@r.C@J.T)), np.linalg.norm(J@r.v))
    print('Computing conditional trajectory sensitivity')
    traj = trajectories(r)
    good = traj[(traj.visits>=10)&(traj.blocks>=5)]
    ratio = good.actual.abs()/np.minimum(abs(good.positive),abs(good.negative))
    print(len(traj), 'trajectories,',len(good),'with >=10 visits, >=5 blocks')
    print('Absolute asymmetry over weaker injected response, quantiles')
    print(ratio.quantile([0,.5,.95,1]))
    if write:
        for tab, name in [(traj,'trajectories'),(tests,'models'),(a.reset_index(),'matches')]:
            tab.to_csv(HERE/f'{name}.csv',index=False,float_format='%.9g')
    else:
        for tab, name in [(traj,'trajectories'),(tests,'models'),(a.reset_index(),'matches')]:
            ref = pd.read_csv(HERE/f'{name}.csv')
            pd.testing.assert_frame_equal(tab.reset_index(drop=True),ref,
                check_dtype=False,check_exact=False,atol=1e-5,rtol=1e-5)
        print('Verified all three result tables')


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--write',action='store_true',help='regenerate result tables')
    main(cli.parse_args().write)
