"""Recompute the astrometric, image and uncertainty checks from included data."""
import os,sys
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from orbit import *
from scipy.ndimage import gaussian_filter,map_coordinates
old=q.label.str.startswith('MPC').values
im=pd.read_csv('images.csv')
t=im[~im.record].copy()
assert np.array_equal(q[~old].label,t.key)
def fit(mask,sig):
    s=solve(mask.astype(float),sig=sig)
    r=res(s)
    eps=np.array([1e-6]*3+[2e-10]*3)
    jac=np.stack([(res(s+h)-res(s-h))/(2*k) for h,k in zip(np.diag(eps),eps)],axis=2)
    J=(jac*(mask/sig)[:,None,None]).reshape(-1,6)
    C=np.linalg.inv(J.T@J)
    grad=np.array([(elements(s+h)['a']-elements(s-h)['a'])/(2*k) for h,k in zip(np.diag(eps),eps)])
    return s,np.linalg.norm(r,axis=1),np.sqrt(grad@C@grad)
def zmap(a):
    b=gaussian_filter(a,1.4)-gaussian_filter(a,7.)
    return (b-np.nanmedian(b))/(1.4826*np.nanmedian(abs(b-np.nanmedian(b))))
def run():
    wt=np.full(len(q),.16)
    s0,r0,std=fit(old,wt)
    print('Original fit, a, formal uncertainty',elements(s0)['a'],std)
    print('Arc, days before and after',np.ptp(q.mjd[old].values),np.ptp(q.mjd.values))
    print('Miss distances in arcsec',r0[~old],'radial RMS',np.sqrt(np.mean(r0[~old]**2)))
    assert np.allclose(r0[~old],t.dist,atol=.001)
    control=pd.read_csv('control_scores.csv')
    passed=(im.nref>=5)&(im.rms<.2)&(im.dist<.8)&im.rel.between(.6,1.45)&(im.sn>5)&(im.forced>4)
    assert np.array_equal(passed,im.used)
    print('MPC images retained',sum(passed&im.record),'of',sum(im.record))
    peaks=control[t.key].values
    passed=control[[k+'_ok' for k in t.key]].values.astype(bool)
    print('Pass counts',passed.sum(0),'all 3 shifted',passed[1:].all(axis=1).sum())
    print('Displaced tracks as high in median score',sum(np.median(peaks[1:],axis=1)>=np.median(peaks[0])))
    print('Maximum nights matched by a shift',passed[1:].sum(1).max())
    assert passed[0].all() and not passed[1:].all(axis=1).any()
    for sig in [.10,.16,.25,.35]:
        s,r,unc=fit(np.ones(len(q),bool),np.where(old,.16,sig))
        print('New error, orbit a, formal scatter, ratio',sig,elements(s)['a'],unc,std/unc)
        if sig==.16:
            print('Elements',elements(s))
            print('Updated RMS',np.sqrt(np.mean(r*r)))
    for i in np.where(~old)[0]:
        print('Omit',q.label[i],fit(np.arange(len(q))!=i,wt)[1][i])
    held=old & (q.mjd.values<59215)
    print('Without 2021, misses',fit(held,wt)[1][~old])
    ref=pd.read_csv('reference.csv')
    for key in t.key:
        print('DR10 grz, filtered at prediction',key,[round(zmap(ref[key+b].values.reshape(71,71))[35,35],2) for b in 'grz'])
    scale=[3600*np.cos(np.deg2rad(t.dec0.iloc[:2].mean())),3600]
    pred=t[['ra0','dec0']].values[:2]*scale
    obs=t[['ra','dec']].values[:2]*scale
    print('March movement predicted / measured',np.linalg.norm(pred[1]-pred[0]),np.linalg.norm(obs[1]-obs[0]))
    for j in range(2):
        v=np.loadtxt('field%d.csv'%j,delimiter=',')
        print('March fixed sky response',j,map_coordinates(zmap(v),(115-(pred-pred.mean(0))/.30).T[::-1],order=1))
if __name__=='__main__':
    run()
    from subtract import check
    check()
