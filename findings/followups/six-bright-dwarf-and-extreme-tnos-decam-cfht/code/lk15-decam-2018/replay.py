"""Run from any directory. --refit uses the JPL DE440s kernel specified in the README."""
import sys, os, json, hashlib
from pathlib import Path
import numpy as np
import pandas as pd
os.chdir(Path(__file__).resolve().parent)
read=pd.read_csv
link=Path('positions.csv').exists()
def rms(x):
    return np.sqrt(np.mean(x*x))
if link:
    d=read('positions.csv')
    a=read('cfmotion.csv')
    assert len(d)==51 and d.mjd.astype(int).nunique()==22
    scatter=rms(d[['east_prediction_error','north_prediction_error']].values)
    assert abs(scatter-.091)<.001
    print('Positions, nights, years, RMS per coordinate',len(d),d.mjd.astype(int).nunique(),np.ptp(d.mjd.values)/365.25,scatter)
    for pair in [('E','N'),('Ep','Np')]:
        print(pair, np.linalg.norm(np.diff(a[list(pair)].values[[0,-1]],axis=0)))
    for name in ['four-tests','direct-replacement']:
        q=read(name+'.csv')
        print(q[q.iloc[:,0].isin(['SR','DC','SRDC'])].to_string(index=False))
    p=read('ext_checked.csv')
    rng=np.random.default_rng(20261224)
    theta=rng.uniform(-np.pi,np.pi,4095)
    rho=np.sqrt(rng.uniform(1.5**2,5.5**2,4095))
    offsets=np.vstack([[0.,0.],np.c_[rho*np.cos(theta),rho*np.sin(theta)]])
    counts=np.zeros(len(offsets),int)
    for day,t in p.groupby(p.mjd.astype(int)):
        counts+=(np.linalg.norm(t[['dx','dy']].values[None]-offsets[:,None],axis=2).min(1)<.6)
    assert counts[0]==5 and counts[1:].max()==1
    a=read('cfpeaks.csv').rms.dropna()
    assert a.idxmin()==0 and len(a)==905
    j=read('augmented.csv').query('frame=="helio"')
    shifted=j.label.str.startswith('off')
    assert j[~shifted].span.max()<103 and j[shifted].span.min()>360
    print('Largest full angle span in the 12 in-family trials',j[~shifted].span.max())
else:
    x=read('2025LK15-measure.csv')
    good=(np.hypot(x.dx,x.dy)<.9)&x.rel.between(.7,1.35)&(x.sn>=6)&(x.n>=5)&(x.sig<.2)
    assert (good==x.ok).all()
    accepted=x[good&(x.mjd<59580)]
    assert len(accepted)==12 and accepted.mjd.astype(int).nunique()==7
    v=read('controls.csv').clip(-6,6).mean(axis=1)
    assert v.idxmax()==0 and len(v)==1024
    print('Mean forced response and largest shifted comparison',v.iloc[0],v.iloc[1:].max())
    print(read('lkstats.csv').query('sig==.20').to_string(index=False))
    assert read('lkhold.csv')['max'].max()<.221
if '--refit' in sys.argv:
    kernel=Path(os.environ.get('SPK','de440s.bsp'))
    if not kernel.exists():
        import urllib.request
        urllib.request.urlretrieve('https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp',kernel)
    if hashlib.sha256(kernel.read_bytes()).hexdigest()!='c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2':
        raise ValueError('Unexpected DE440s file')
    import orbit as o
    init=np.array(json.loads(Path('initial.json').read_text())['s'])
    if link:
        for key,name in [('S','2015FF490'),('R','2026DX90')]:
            raw=o.mpc(open(name+'.mpc'))
            assert np.allclose(raw[['ra','dec','mjd']],d[d.object==key][['ra','dec','mjd']],atol=1.e-8,rtol=0)
        for tag in ['SR','DC','SRDC']:
            include=d.object.isin(list(tag))
            y=d[include]
            sig=np.where(y.object=='C',np.sqrt(10)*.12,np.where(y.object=='D',.25,.12))
            s,c=o.fit(y,init,sig=sig)
            v=o.residuals(d,s)
            m=np.linalg.norm(v[~include],axis=1)
            print(tag,'elements',o.elements(s),'fit RMS',rms(v[include]),'test max',max(m,default=None))
            if tag=='SR':assert max(m)<.336
            if tag=='DC':assert max(m)<.570
            if tag=='SRDC':assert abs(o.elements(s)[0]-36.42757)<.0001
    else:
        prior=read('published.csv')
        prior['mjd']=o.Time(list(prior.utc)).mjd
        y=pd.concat([o.mpc(open('2025LK15.mpc')),prior,accepted],ignore_index=True)
        for key in ['seed','all',*list(accepted.mjd.astype(int).unique())]:
            mask=y.mjd>=59580 if key=='seed' else y.mjd.astype(int)!=key
            w=y[mask]
            s,c=o.fit(w,init,sig=np.where(w.site=='X05',.08,np.where(w.mjd<59580,.2,.09)))
            v=o.residuals(y,s)
            print(key,'elements',o.elements(s),'fit RMS',rms(v[mask]),'years',np.ptp(w.mjd.values)/365.25)
            if key not in ('seed','all'):assert np.linalg.norm(v[~mask],axis=1).max()<.222
print('Checks passed')
