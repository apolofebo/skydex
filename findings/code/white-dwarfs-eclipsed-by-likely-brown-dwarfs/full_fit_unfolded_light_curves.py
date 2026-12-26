# first version of the fit (TESS exposure corrected from 158 to 200 s on 2026-12-25); the published sizes now come from fit_with_5s_light.py
# joint TESS + Gaia (G, BP, RP) eclipse fit with white dwarf mass and radius priors, for the other two dark-companion systems
import sys;sys.path.insert(0,'code')
import numpy as np,pandas as pd,joint,nbls,json,emcee
from fit56 import ecl
from scipy.optimize import minimize
CFG={'6749':dict(s=6749397344519292672,Ph=3.3556,M1=(.64,.04),R1=(.0128,.0008),off=(.0,.0)),
     '6708':dict(s=6708812072537951232,Ph=2.9066,M1=(.49,.05),R1=(.0178,.0016),off=(.0,.0)),
     '5820':dict(s=5820897123901659392,Ph=1.93285,M1=(.45,.12),R1=(.0150,.0025),off=(.0,.2)),
     '5621':dict(s=5621623354466444800,Ph=1.8109,M1=(.40,.05),R1=(.0195,.0025),off=(.02,.13))}
# single Pan-STARRS exposures near the eclipse (barycentric mid-time, relative flux, error, seconds)
_p=pd.read_csv('img/ps1rel_6749.csv') if __import__('os').path.exists('img/ps1rel_6749.csv') else None
if _p is not None:
    _w=pd.read_parquet('img/ps1warp_6749.parquet').set_index('mjd');_k=_p[(abs(_p['min'])<9)&_p.rel.notna()]
    CFG['6749']['extra']=[(60126.17492689097+_w['cyc'][r.mjd]*0.13981601897565185,r.rel,max(r.erel,{'z':.2,'y':.2,'i':.07}.get(r.filt,.03)),r.exp) for r in _k.itertuples()]
# SkyMapper DR4 100 s exposures near the eclipse (barycentric mid-time, flux relative to the rest of the orbit)
def _sm(n,band,o0):
    d=pd.read_csv(f'img/smphot_{n}.csv');o=json.load(open(f'fold_{n}.json'));d=d[(abs(d['min'])<9)&(d.image_type=='main')&d.band.isin(list(band))]
    from astropy.time import Time;from astropy.coordinates import SkyCoord,EarthLocation
    t=Time(d.mjd_obs.values+d.exptime.values/2/86400,format='mjd',scale='utc',location=EarthLocation.from_geodetic(149.0672,-31.2733,1165));b=t.utc.mjd+t.light_travel_time(SkyCoord(*o0,unit='deg')).value
    return [(x,r.rel,max(r.erel,.03),r.exptime) for x,r in zip(b,d.itertuples())]
if __import__('os').path.exists('img/smphot_6749.csv'):CFG['6749']['extra']=CFG['6749'].get('extra',[])+_sm('6749','g',(303.455411,-30.009786))
if __import__('os').path.exists('img/smphot_6708.csv'):CFG['6708']['extra']=_sm('6708','gruv',(280.209321,-45.217869))
class S:
    def __init__(q,n):
        c=q.c=CFG[n];s=c['s'];d=pd.read_parquet(f'tcb/{s}.parquet');d=nbls.hp(d);d=d[d.f>-12*d.e];g=q.g=joint.gaia(s);R=joint.refine(d,c['Ph']/24);L=joint.lock(g,R);q.P0=L['P'];q.E0=R['tc'];q.hw=max(L['hw'],.01);q.d=d
        q.t=d.t.values;q.Y=d.f.values;q.w=1/d.e.values**2;q.idx=[(d.sec==z).values for z in d.sec.unique()];q.gt=g.t.values;q.gr=g.r.values;q.gs=np.hypot(np.asarray(g.s,float)*.55,.012)
        q.n=np.ptp(np.r_[q.t,q.gt])/q.P0;q.st=q.hw*q.P0/q.n/3;q.S0=[(q.w[i].sum(),(q.w[i]*q.Y[i]).sum(),(q.w[i]*q.Y[i]**2).sum()) for i in q.idx]
        q.tb,q.bp,q.tr,q.rp=[g[k].values for k in('tb','bp','trp','rp')]
    def a(q,M1,M2=.05):return ((M1+M2)*(q.P0/365.25)**2)**(1/3)*215.032
    def chi(q,th,full=False):
        p,c0,M1,R1,R2,ci,refl,dg=th;P=q.P0+p*q.st;t0=q.E0+c0*q.hw*P;a=q.a(M1);r1=R1/a;x=R2/a;ph=((q.t-t0)/P+.5)%1-.5;nr=abs(ph)<x/6.28*1.3+3/1440/P;m=np.ones(len(ph))
        if nr.any():m[nr]=ecl(q.t[nr],P,t0,r1,x/r1,ci/r1,200/86400.)
        C=0;A=[]
        for i,(sw,sy,syy) in zip(q.idx,q.S0):
            X=m[i]-1;wx=q.w[i]*X;sx=wx.sum();sxx=(wx*X).sum();sxy=(wx*q.Y[i]).sum();v=max(sxx-sx*sx/sw,1e-9);Am=max(0,(sxy-sx*sy/sw)/v);C+=syy-sy*sy/sw-2*Am*(sxy-sx*sy/sw)+Am*Am*v;A.append(Am)
        gm=ecl(q.gt,P,t0,r1,x/r1,ci/r1,40/86400.);gg=(gm*(1-refl*np.cos(2*np.pi*(q.gt-t0)/P))+dg)/(1+dg);cg=np.minimum(((q.gr-gg)/q.gs)**2,25).sum()
        for tt,vv,of in((q.tb,q.bp,q.c['off'][0]),(q.tr,q.rp,q.c['off'][1])):
            k=np.isfinite(vv)&(abs(((tt-t0)/P+.5)%1-.5)*P*1440<10)
            if k.any():bm=ecl(tt[k],P,t0,r1,x/r1,ci/r1,4/86400.);cg+=np.minimum(((vv[k]-bm*(1-of)-of)/.12)**2,9).sum()
        for tm,ff,ee,xt in q.c.get('extra',[]):cg+=min(((ff-ecl(np.array([tm]),P,t0,r1,x/r1,ci/r1,xt/86400.)[0])/ee)**2,16)
        return (C,cg,A,P,t0,a) if full else C+cg
    def lp(q,th):
        p,c0,M1,R1,R2,ci,refl,dg=th
        if not(.15<M1<1.2 and .004<R1<.05 and R1<R2<.4 and 0<=ci<.5 and abs(refl)<.3 and -.02<dg<.3):return -np.inf
        c=q.c;v=q.chi(th);return -.5*v-.5*((M1-c['M1'][0])/c['M1'][1])**2-.5*((R1-c['R1'][0])/c['R1'][1])**2-.5*(dg/.03)**2
Q=None
def LP(t):return Q.lp(t)
def start(q):
    c=q.c;a=q.a(c['M1'][0]);b=[]
    for p in np.arange(-9,9.1,.75):
        for c0 in np.arange(-1,1.01,.2):
            for x in(.055,.075,.1,.14):b.append((q.chi([p,c0,c['M1'][0],c['R1'][0],x*a,.01,.02,.0]),p,c0,x*a))
    b.sort();out=[]
    for v,p,c0,R2 in b[:3]:
        x0=np.array([p,c0,c['M1'][0],c['R1'][0],R2,.02,.02,0.]);f=minimize(lambda u:-q.lp(np.r_[u[:5],abs(u[5]),u[6:]]) if np.isfinite(q.lp(np.r_[u[:5],abs(u[5]),u[6:]])) else 1e9,x0,method='Nelder-Mead',options=dict(maxiter=900,initial_simplex=x0+np.vstack([np.zeros(8),np.diag([.3,.08,.02,.0008,.15*R2,.03,.01,.01])])));out.append((f.fun,f.x))
    out.sort(key=lambda z:z[0]);x=out[0][1];x[5]=abs(x[5]);return x,out
if __name__=='__main__':
    from multiprocessing import Pool
    n=sys.argv[1];N=int(sys.argv[2]);Q=S(n);x,out=start(Q);print([round(o[0],1) for o in out],np.round(x,4),'tess/gaia',[round(v,1) for v in Q.chi(x,True)[:2]],np.round(Q.chi(x,True)[2],1),flush=True)
    rng=np.random.default_rng(1);nw=24;p0=x+rng.normal(size=(nw,8))*[.1,.03,.02,.0005,.002,.02,.003,.004];p0[:,5]=abs(p0[:,5]);p0[:,7]=p0[:,7].clip(-.015)
    with Pool(int(sys.argv[3])) as p:
        s=emcee.EnsembleSampler(nw,8,LP,pool=p,moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)]);s.run_mcmc(p0,N)
    c=s.get_chain(discard=N//3,flat=True);np.save(f'mc_{n}.npy',c);l=s.get_log_prob(discard=N//3,flat=True);np.save(f'mcl_{n}.npy',l);print('best',np.round(c[l.argmax()],5),-2*l.max())
    f=lambda v:np.round(np.percentile(v,[2.5,16,50,84,97.5]),4);P=Q.P0+c[:,0]*Q.st;T=Q.E0+c[:,1]*Q.hw*P
    for k,v in dict(M1=c[:,2],R1=c[:,3],R2=c[:,4],R2_RJ=c[:,4]/.10045,inc=np.degrees(np.arccos(c[:,5])),refl=c[:,6],dg=c[:,7]).items():print(k,f(v))
    print('P %.9f +- %.9f  T0 %.6f +- %.1f s'%(np.median(P),P.std(),np.median(T),T.std()*86400),'acc',s.acceptance_fraction.mean(),'tau',np.round(s.get_autocorr_time(quiet=True).max()))
