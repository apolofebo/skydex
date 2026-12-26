"""Conditional search corridors for @pmcao’s Roman CT1. Run beside orbit.py and its data."""
from pathlib import Path
import hashlib
import numpy as np
import pandas as pd
from astropy.coordinates import EarthLocation
from astropy.time import Time
from astropy.utils import iers
from functools import cache
from orbit import A, T, O, d, gm, c, sec, au, angle, axes, fit, make, predict, unit

iers.conf.auto_download=False
iers.conf.auto_max_age=None
site=EarthLocation.from_geodetic(-70.74942,-30.24463,2647)
filename='de440s.bsp'
@cache
def kernel():
    from jplephem.spk import SPK
    assert hashlib.sha256(Path(filename).read_bytes()).hexdigest()=='c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2'
    return SPK.open(filename)
sigma=.015
third=.07
z0=fit(d,0)[0]

def norm(x):
    return np.linalg.norm(x,axis=-1,keepdims=True)

def ephemeris(m):
    """MJD UTC to TDB time and Earth centre and observatory barycentric positions."""
    k=kernel()
    tm=Time(np.atleast_1d(m),format='mjd',scale='utc')
    jd=tm.tdb.jd
    b=k[0,3].compute(jd).T/au
    earth=b+k[3,399].compute(jd).T/au
    offset=site.get_gcrs_posvel(tm)[0].xyz.to_value('au').T
    return tm.tdb.mjd,earth,earth+offset

def windows():
    k=kernel()
    # Approximate geometric altitudes. Use ellipsoid normal, neglect refraction.
    m=Time('2027-01-01').mjd+np.arange(90*144)/144.
    tm=Time(m,format='mjd',scale='utc')
    t,earth,top=ephemeris(m)
    above=EarthLocation.from_geodetic(-70.74942,-30.24463,102647)
    up=unit(above.get_gcrs_posvel(tm)[0].xyz.to_value('au').T-(top-earth))
    jd=tm.tdb.jd
    sun=k[0,10].compute(jd).T/au-top
    moon=(k[0,3].compute(jd)+k[3,301].compute(jd)).T/au-top
    obj=predict(z0,A,O[0],t,top,T[0])
    def alt(p):
        return np.rad2deg(np.arcsin((unit(p)*up).sum(axis=1)))
    f=pd.DataFrame(dict(mjd=m,target=alt(obj),sun=alt(sun),moon=alt(moon)))
    g=f[(f.target>=40)&(f.sun<=-18)&(f.moon<=-3)]
    rows=[]
    for _,grp in g.groupby(g.index.to_series().diff().ne(1).cumsum()):
        if len(grp)<10:
            continue
        r=grp.iloc[len(grp)//2]
        rows.append([r.mjd,tm[grp.index[0]].isot[:16],tm[grp.index[-1]].isot[:16],
                     (len(grp)-1)*10,grp.target.min(),r.target,r.sun,r.moon])
    return pd.DataFrame(rows,columns='mjd start_utc end_utc min_span low_alt mid_alt sun_alt moon_alt'.split())

def u_of_z(z):
    u=z.copy()
    u[2]=36/z[2]
    u[3:5]*=u[2]
    return u

def z_of_u(u):
    z=u.copy()
    z[...,2]=36/u[...,2]
    z[...,3:5]/=u[...,2:3]
    return z

def transit(z):
    x=O[0]+z[:,2:3]*unit(A[2]+z[:,:2]@A[:2]/sec)
    v=z[:,3:]@A/1731.456836
    f=-gm*x/norm(x)**3
    j=-gm*(v-3*x*(x*v).sum(1,keepdims=True)/norm(x)**2)/norm(x)**3
    def line(t,o):
        dt=t-T[0]
        for _ in range(4):
            y=x+dt*(v+dt*(f/2+dt*j/6))-o
            dt=t-T[0]-(norm(y)-z[:,2:3])/c
        return unit(y)
    return line

def jacobian(z):
    u=u_of_z(z)
    h=np.array([.01,.01,.0001,.0001,.0001,.01])
    def obs(w):
        return predict(z_of_u(w),A,O[0],T,O,T[0])
    jac=np.column_stack([((obs(u+q)-obs(u-q))@A[:2].T*sec/(2*step)).ravel()
                         for step,q in zip(h,np.diag(h))])
    return np.linalg.pinv(jac[:,:5]),jac,h

def matrices():
    # Each column represents one independent standard normal perturbation.
    tag=(d.visit.astype(str)+'_'+d.band).values
    mapping=np.eye(len(set(tag)))[np.unique(tag,return_inverse=True)[1]]
    base=sigma*np.eye(2*len(d))
    return base,np.column_stack([base,sigma*np.kron(mapping,np.eye(2))])

# Rubin alert 171312769488912588 from @pmcao, roman-cosmos-distant-object-ct1.
alert_sigma=.12
# Frozen TDB and X05 barycentric position [au] allow an offline check.
ta=np.array([61382.29811073226])
oa=np.array([[0.24042416498392932,0.8718058418841107,0.3779681573046441]])
aa=axes(150.210310,2.378197)

def at_alert(z):
    """Observed-minus-predicted direction, and gradient of predicted position."""
    u=u_of_z(z)
    _,_,h=jacobian(z)
    def pred(w):
        return predict(z_of_u(w),A,O[0],ta,oa,T[0])[0]@aa[:2].T*sec
    grad=np.stack([(pred(u+q)-pred(u-q))/(2*step) for q,step in zip(np.diag(h),h)],axis=1)
    return -pred(u),grad

def sample(vrs,n=256):
    rng=np.random.default_rng(260101)
    rub_rng=np.random.default_rng(260201)
    sets=[[],[],[]]
    family=[]
    errors=matrices()
    worst=0.
    profile=[]
    for vr in vrs:
        z,r=fit(d,vr)
        u=u_of_z(z)
        pinv,jac,_=jacobian(z)
        noise=rng.standard_normal((n,errors[1].shape[1]))
        off,gg=at_alert(z)
        # Conditional Gaussian update at fixed line-of-sight speed.
        b=gg[:,:5]@pinv
        cov=b@b.T*sigma**2
        inv=np.linalg.inv(cov+alert_sigma**2*np.eye(2))
        gain=sigma**2*pinv@b.T@inv
        x,v=make(z,A,O[0])
        if v@v<2*gm/np.linalg.norm(x):
            for stress,m in enumerate(errors):
                val,vec=np.linalg.eigh((b@m)@(b@m).T)
                lo,hi=np.sqrt(val)
                across,along=np.abs(off@vec)
                profile.append([vr,stress,*off,np.linalg.norm(off),along,hi,across,lo,
                     np.sqrt(max((across/3)**2-lo**2,0)),
                     *[across/np.hypot(lo,err) for err in [.05,.10,.12,.20,.30]]])
        for j,m in enumerate([*errors,errors[0]]):
            e=noise[:,:m.shape[1]]@m.T
            du=e@pinv.T
            if j==2:
                du+=(off+rub_rng.standard_normal((n,2))*alert_sigma-e@b.T)@gain.T
            trial=np.tile(u,(n,1))
            trial[:,:5]+=du
            # Correct the second-order departure from the intended linear prediction.
            ref=predict(z,A,O[0],T,O,T[0])
            def change(arr):
                f=transit(z_of_u(arr))
                return np.column_stack([(f(t,o)-v)@A[:2].T*sec for t,o,v in zip(T,O,ref)])
            trial[:,:5]+=(du@jac[:,:5].T-change(trial))@pinv.T
            zz=z_of_u(trial)
            x=O[0]+zz[:,2:3]*unit(A[2]+zz[:,:2]@A[:2]/sec)
            bound=(np.sum(zz[:,3:]**2,axis=1)<2*gm*1731.456836**2/norm(x).ravel())&(zz[:,2]>0)
            worst=max(worst,np.max(abs(change(trial)-du@jac[:,:5].T)))
            sets[j].append(zz[bound])
            family.append([vr,j,n,int(sum(bound)),*z[:5],(r*r).sum()/sigma**2])
    print('Maximum linear-response mismatch after refitting, arcsec',worst)
    pd.DataFrame(family,columns='vr model tried bound east north au ve vn chi2'.split()).to_csv('families.csv',index=False,float_format='%.10g')
    prof=pd.DataFrame(profile,columns='vr stress east north total along sd_along across sd_across alert_sigma3 z050 z100 z120 z200 z300'.split())
    prof.to_csv('rubin_test.csv',index=False,float_format='%.9f')
    print(prof[prof.vr==0].T)
    return [np.concatenate(s) for s in sets]

def leverage(t,o):
    """Local effect of the 12 correlated Roman errors on a new sky position."""
    pinv,jac,h=jacobian(z0)
    u=u_of_z(z0)
    m=predict(z0,A,O[0],t,o,T[0])
    ax=np.stack([axes(ra,de)[:2] for ra,de in angle(m)])
    def obs(w):
        return predict(z_of_u(w),A,O[0],t,o,T[0])
    g=np.stack([np.einsum('ij,ikj->ik',obs(u+q)-obs(u-q),ax)*sec/(2*step)
                for q,step in zip(np.diag(h),h)],axis=-1)
    err=g[:,:,:5]@pinv
    slope=g[:,:,5]-err@jac[:,5]
    return [(err@e,slope) for e in matrices()]

def score(tests,ids):
    out=[]
    for err,slope in tests:
        e=np.vstack([err[i] for i in ids])
        s=np.concatenate([slope[i] for i in ids])
        cov=e@e.T+third**2*np.eye(len(s))
        out.append(1/np.sqrt(s@np.linalg.solve(cov,s)))
    return out

def nominal(m):
    t,g,o=ephemeris(m)
    return predict(z0,A,O[0],t,o,T[0])

def table(m,sets):
    t,earth,top=ephemeris(m)
    vectors=[predict(z0,A,O[0],t,o,T[0]) for o in [earth,top]]
    mid=angle(vectors[1])
    ax=np.stack([axes(ra,de)[:2] for ra,de in mid])
    delta=nominal(m+1/288.)-nominal(m-1/288.)
    rates=np.einsum('ij,ikj->ik',delta,ax)*sec*6
    tests=leverage(t,top)
    propagation=[transit(s) for s in sets]
    records=[]
    for j,mjd in enumerate(m):
        line=Time(mjd,format='mjd',scale='utc').isot[:16]
        rec=dict(utc=line,mjd=mjd,geo_ra=angle(vectors[0][j:j+1])[0,0],
            geo_dec=angle(vectors[0][j:j+1])[0,1],site_ra=mid[j,0],site_dec=mid[j,1],
            rate_e=rates[j,0],rate_n=rates[j,1])
        for loc,obs in enumerate([earth[j],top[j]]):
            loc_name=['geo','site'][loc]
            v=vectors[loc][j]
            a=axes(*angle(v[None,:])[0])[:2]
            sample=[(f(t[j],obs)-v)@a.T*sec for f in propagation]
            major=np.linalg.eigh(np.cov(sample[0].T))[1][:,-1]
            if major[0]<0:
                major=-major
            minor=np.array([-major[1],major[0]])
            rec[loc_name+'_pa']=np.degrees(np.arctan2(*major))
            for model,p in zip(['','_stress'],sample):
                xy=np.abs(p@np.stack([major,minor]).T)
                lim=np.quantile(xy,.995,axis=0)
                rec[loc_name+'_long'+model]=lim[0]
                rec[loc_name+'_wide'+model]=lim[1]
                assert np.mean((xy<=lim).all(1))>=.989
            # Separate conditional strip and centre if the Rubin alert is real.
            conditional=sample[2]
            cen=np.median(conditional,axis=0)
            major2=np.linalg.eigh(np.cov(conditional.T))[1][:,-1]
            if major2[0]<0:
                major2=-major2
            minor2=np.array([-major2[1],major2[0]])
            xy=np.abs((conditional-cen)@np.stack([major2,minor2]).T)
            lim=np.quantile(xy,.995,axis=0)
            ra,de=angle(unit(v+cen@a/sec)[None,:])[0]
            for key,value in zip(('ra','dec','pa','long','wide'),[ra,de,np.degrees(np.arctan2(*major2)),*lim]):
                rec[loc_name+'_if_'+key]=value
            assert np.mean((xy<=lim).all(1))>=.989
        rec['sig_vr'],rec['sig_vr_stress']=score(tests,[j])
        rec['km_s_shift']=np.linalg.norm(tests[0][1][j])
        records.append(rec)
    return pd.DataFrame(records),tests

def main():
    epoch,_,site_position=ephemeris(61382.29731)
    assert np.max(abs(epoch-ta))<1e-8
    assert np.max(abs(oa-site_position))<1e-8
    sets=sample(np.arange(-7,7.001,.25))
    for arr in sets:
        print('Bound',len(arr),'radial limits',arr[:,5].min(),arr[:,5].max(),
            'distance quantiles',np.quantile(arr[:,2],[.005,.5,.995]))
    nights=windows()
    n=len(nights)
    m0=Time('2026-12-15').mjd
    archive=m0+np.arange((Time('2027-04-01').mjd-m0))*1.+.25
    archive=np.unique(np.r_[archive,m0+np.arange(24)/24,m0+10+np.arange(24)/24,61382.29731])
    out,tests=table(np.r_[nights.mjd.values,archive],sets)
    full=pd.concat([nights.drop(columns='mjd'),out.iloc[:n]],axis=1)
    pairs=[]
    for i in full[full.utc.str.startswith('2027-01')].index:
        for j in full[full.utc.str.startswith('2027-02')].index:
            pairs.append([full.utc[i],full.utc[j],*score(tests,[i,j])])
    combos=pd.DataFrame(pairs,columns='january february sig_vr sig_vr_stress'.split()).sort_values('sig_vr')
    for name,frame in [('pairs_window',combos),('nights',full),('daily',out.iloc[n:])]:
        frame.to_csv(name+'.csv',index=False,float_format='%.9f')
    print('Pair estimates',combos.head().to_string(index=False))
    print(full[['utc','min_span','mid_alt','site_long','site_wide','sig_vr','sig_vr_stress']].round(3).to_string(index=False))
    print(out.iloc[n:][out.iloc[n:].utc.isin(['2026-12-15T06:00','2026-12-25T06:00'])].T)
    print(full[full.utc.isin(['2027-01-07T06:40','2027-01-19T07:30','2027-02-28T02:30'])].T)
if __name__=='__main__':
    main()
