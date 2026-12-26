"""Total eclipse and transit fitted together: ZTF g, r, i and Gaia G, BP, RP. Star sizes relative to the orbit, tilt, shape, and each star's share of the light."""
import numpy as np,pandas as pd,json,emcee,sys
from multiprocessing import Pool
from scipy.optimize import least_squares
P0,TT=33.08083,2458324.981;REF=2459600.
mu,wg=np.polynomial.legendre.leggauss(40);rr=(mu+1)/2;wg=wg/2
def loss(z,k,u1,u2):
    z=np.abs(z)[:,None];r=rr[None];c=(r*r+z*z-k*k)/(2*r*np.maximum(z,1e-9));a=np.where(z>=r+k,0,np.where(k>=z+r,np.pi,np.where((r>=z+k)|(z<1e-9),0,np.arccos(np.clip(c,-1,1)))));m=np.sqrt(1-r*r);I=1-u1*(1-m)-u2*(1-m)**2
    return (a*2*r*I*wg).sum(1)/(np.pi*(1-u1/3-u2/6))
def sep(t,P,h,k,inc,tc):   # projected distance / a, and True when star "hot" is behind; tc = hot star eclipsed
    e=np.hypot(h,k);w=np.arctan2(k,h);C=lambda f:(lambda Q:Q-e*np.sin(Q))(2*np.arctan2((1-e)**.5*np.sin(f/2),(1+e)**.5*np.cos(f/2)))
    M=2*np.pi*(t-tc)/P+C(np.pi/2-w);M=(M+np.pi)%(2*np.pi)-np.pi;Q=M+e*np.sin(M)
    for _ in range(10):Q=Q-(Q-e*np.sin(Q)-M)/(1-e*np.cos(Q))
    f=2*np.arctan2((1+e)**.5*np.sin(Q/2),(1-e)**.5*np.cos(Q/2));return (1-e*np.cos(Q))*np.sqrt(1-np.sin(inc)**2*np.sin(w+f)**2),np.sin(w+f)>0
UH=dict(zg=.6,zr=.45,zi=.35,g=.45,bp=.55,rp=.37);UC=dict(zg=.9,zr=.75,zi=.6,g=.7,bp=.8,rp=.6);B=list(UH)
def load(nm='b'):
    z=pd.read_csv(nm+'_ztf.csv');z=z[z.catflags==0].copy();z['f']=10**(-.4*(z.mag-z.groupby('oid').mag.transform('median')));z['s']=z.magerr*z.f*.921;D={}
    ph=((z.hjd-TT)/P0+.25)%1-.25
    out=(abs(ph)>.04)&(abs(ph-.5)>.04);z['f']/=z.oid.map(z[out].groupby('oid').f.median())
    for b in B[:3]:q=z[z.filtercode==b];D[b]=[q.hjd.values-REF,q.f.values,q.s.values]
    g=pd.read_csv(nm+'_gaia.csv')
    for b in B[3:]:
        q=g[np.isfinite(g[b+'_flux'])&(g[b+'_flux']>0)];t=q.g_obs_time.values+2455197.5;ph=((t-TT)/P0+.25)%1-.25;o=(abs(ph)>.04)&(abs(ph-.5)>.04);m=np.median(q[b+'_flux'].values[o]);D[b]=[t-REF,q[b+'_flux'].values/m,q[b+'_flux_error'].values/m]
    for b in B:
        t,f,s=D[b];ph=((t+REF-TT)/P0+.25)%1-.25;o=(abs(ph)>.04)&(abs(ph-.5)>.04);sc=1.4826*np.median(abs(f[o]-1));e0=np.median(s[o]);j=np.sqrt(max(sc**2-e0**2,1e-6));w=(abs(ph)<.06)|(abs(ph-.5)<.07);sg=np.hypot(s,j)
        ok=(abs(f-1)<1.3)&w;D[b]=[t[ok],f[ok],sg[ok]]
    return D
N=['dP_1e3','dT','s','k','cosi','h','kk']+['L_'+b for b in B]+['n_'+b for b in B]
def model(p,b,t):
    P=P0+p[0]*1e-3;tc=TT-REF+38*P0+p[1];s,k=p[2],p[3];rc=s/(1+k);rh=s-rc;i=B.index(b);L=p[7+i];z,back=sep(t,P,p[5],p[6],np.arccos(p[4]),tc)
    l=np.where(back,L*loss(z/rh,rc/rh,UH[b],.1),(1-L)*loss(z/rc,k,UC[b],0.));return p[13+i]*(1-l)
def resid(p,D):return np.concatenate([(D[b][1]-model(p,b,D[b][0]))/D[b][2] for b in B])
p0=np.r_[0,0,.17,.38,.01,0.,0.,.83,.66,.55,.61,.71,.56,np.ones(6)];sc=np.r_[.5,.01,.005,.03,.02,.003,.05,np.full(6,.02),np.full(6,.005)]
lo=np.r_[-20,-.5,.05,.05,0,-.3,-.6,np.zeros(6),np.full(6,.9)];hi=np.r_[20,.5,.4,1.5,.2,.3,.6,np.ones(6),np.full(6,1.1)]
def fit(D,start=p0,loss_='soft_l1'):
    best=None
    for ci in(.005,.04):
        for kk in(-.1,.1):
            q=start.copy();q[4]=ci;q[6]=kk;r=least_squares(lambda y:resid(q+y*sc,D),np.zeros(19),loss=loss_,f_scale=2.,bounds=((lo-q)/sc,(hi-q)/sc))
            if best is None or r.cost<best[0]:best=(r.cost,q+r.x*sc)
    return best
def lp(p):
    if (p<lo).any() or (p>hi).any():return -np.inf
    r=resid(p,D);return -np.sum(4*(np.sqrt(1+r*r/4)-1))/SC2
if __name__=='__main__':
    D=load();print({b:len(D[b][0]) for b in B});c,p=fit(D);n=sum(len(D[b][0]) for b in B);r=resid(p,D);SC2=max(1,2*c/(n-19));print('cost',2*c,'n',n);print(dict(zip(N,p.round(4))))
    for b in B:r=(D[b][1]-model(p,b,D[b][0]))/D[b][2];print(b,'chi',np.sqrt(np.median(r*r)/.455).round(2))
    with Pool(12) as pool:
        S=emcee.EnsembleSampler(48,19,lp,pool=pool,moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)]);x=p+.3*sc*np.random.default_rng(1).normal(size=(48,19));x[:,4]=abs(x[:,4]);S.run_mcmc(x,12000)
    c=S.get_chain(discard=4000,thin=40,flat=True);print('acc',S.acceptance_fraction.mean(),'tau',S.get_autocorr_time(quiet=True).max());pc=lambda v:np.percentile(v,[2.5,16,50,84,97.5]).tolist();O={n:pc(c[:,i]) for i,n in enumerate(N)}
    O['rc']=pc(c[:,2]/(1+c[:,3]));O['rh']=pc(c[:,2]*c[:,3]/(1+c[:,3]));O['e']=pc(np.hypot(c[:,5],c[:,6]));O['inc']=pc(np.degrees(np.arccos(c[:,4])));O['P']=pc(P0+c[:,0]*1e-3);O['T0']=pc(TT+38*(P0)+c[:,1]);O['best']=p.tolist();O['n']=n;O['scale']=SC2
    for k,v in O.items():print(k,np.round(v,5) if v is not None else '')
    np.savetxt('chain.csv',c[::3],'%.6g',',',header=','.join(N),comments='');json.dump(O,open('orbit.json','w'),indent=1)
