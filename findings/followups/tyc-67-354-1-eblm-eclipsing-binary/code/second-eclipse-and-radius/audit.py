"""TYC 67-354-1: second eclipse (depth, controls, position on the sky), joint fit of both eclipses.
Data: SPOC 2-minute light curves and pixel files (sectors 31 and 109); see get.sh. python3 audit.py"""
import numpy as np,json,batman,emcee
from astropy.io import fits
from astropy.wcs import WCS
P0,T0=3.580669,2148.09235;out={};rng=np.random.default_rng(7);HW=.35
def lc(s):
    h=fits.open(s+'_lc.fits');d=h[1].data;g=(d['QUALITY']==0)&np.isfinite(d['PDCSAP_FLUX']);t,f=d['TIME'][g].astype(float),d['PDCSAP_FLUX'][g].astype(float);return t,f/np.median(f)
L={s:lc(s) for s in('s0031','s0109')}
def windows(phase,excl=.085,hw=HW,need=.7):
    """one window per orbit centred on a phase: (sector, orbit, time from centre, flux, out-of-eclipse mask); both sides must be sampled and no other eclipse inside"""
    r=[]
    for s,(t,f) in L.items():
        for e in range(int((t[0]-T0)/P0)-2,int((t[-1]-T0)/P0)+3):
            tc=T0+(e+phase)*P0;w=abs(t-tc)<hw;x,y=t[w]-tc,f[w]
            pp=(t[w]-T0)/P0;c0=abs((pp+.5)%1-.5)*P0;c5=abs(pp%1-.5)*P0
            if phase%.5: k=(c0>.085)&(c5>.085);x,y=x[k],y[k]
            o=abs(x)>excl;n=(hw-excl)*720
            if min((o&(x<0)).sum(),(o&(x>0)).sum())<need*n or (~o).sum()<need*2*excl*720:continue
            r.append((s,e,x,y,o))
    return r
def depth(w,hi=.045):
    d=[]
    for s,e,x,y,o in w:
        c=np.polyfit(x[o],y[o],2);q=y/np.polyval(c,x);d.append(1-np.mean(q[abs(x)<hi]))
    return np.array(d)
W0,W5=windows(0.),windows(.5);d0,d5=depth(W0),depth(W5);err=lambda v:np.std(v,ddof=1)/len(v)**.5
out['primary']=dict(n=len(d0),depth_ppm=1e6*d0.mean(),err=1e6*err(d0));out['second']=dict(n=len(d5),depth_ppm=1e6*d5.mean(),err=1e6*err(d5),each=[(w[0],w[1]+.5,round(1e6*v)) for w,v in zip(W5,d5)],by_sector={s:1e6*np.mean([v for w,v in zip(W5,d5) if w[0]==s]) for s in L})
C=[]
for ph in np.arange(.13,.88,.01):
    if abs(ph-.5)<.125:continue
    w=windows(ph)
    if len(w)>4:C.append((ph,1e6*depth(w).mean(),len(w)))
C=np.array(C);out['controls']=dict(n=len(C),phases=[C[:,0].min(),C[:,0].max()],scatter=C[:,1].std(),max_abs=abs(C[:,1]).max(),deepest=C[:,1].max())
print(json.dumps(out,indent=1,default=float))
# ---------- pixels: which star loses light in each eclipse
for s in('s0031','s0109'):
    h=fits.open(s+'_tp.fits');d=h[1].data;F=d['FLUX'].astype(float);t=d['TIME'].astype(float);ok=(d['QUALITY']==0)&np.isfinite(t)&(np.isfinite(F).mean((1,2))>.5);F,t=F[ok],t[ok];wc=WCS(h[2].header);x0,y0=wc.all_world2pix(54.790301,3.093655,0)
    for nm,ph in(('primary',0),('second',.5)):
        I=[]
        for e in range(int((t[0]-T0)/P0)-1,int((t[-1]-T0)/P0)+2):
            tc=T0+(e+ph)*P0;x=t-tc;o=(abs(x)>.085)&(abs(x)<.2);i=abs(x)<.045
            if min((o&(x<0)).sum(),(o&(x>0)).sum(),i.sum())<40:continue
            A=np.stack([np.ones(o.sum()),x[o]],1);c=np.linalg.lstsq(A,F[o].reshape(o.sum(),-1),rcond=None)[0];I.append((c[0]-F[i].reshape(i.sum(),-1).mean(0)).reshape(F.shape[1:]))
        I=np.array(I);D=np.nanmean(I,0);yy,xx=np.mgrid[:D.shape[0],:D.shape[1]];w=np.hypot(xx-x0,yy-y0)<2.6
        def cen(D):   # Gaussian fit to the difference image
            from scipy.optimize import least_squares
            m=w&np.isfinite(D);f=lambda p:(p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/2/p[3]**2)+p[4]-D)[m];p=least_squares(f,[np.nanmax(D[m]),x0,y0,.8,0],bounds=([0,x0-3,y0-3,.4,-1e4],[1e6,x0+3,y0+3,1.6,1e4])).x;return p[1]-x0,p[2]-y0
        c=cen(D);b=np.array([cen(np.nanmean(I[rng.integers(0,len(I),len(I))],0)) for _ in range(200)]).std(0)
        out[f'pixels_{s}_{nm}']=dict(offset_px=c,err=b.tolist(),n=len(I));print(s,nm,np.round(c,3),np.round(b,3),len(I))
# ---------- joint fit
par=batman.TransitParams();par.limb_dark='quadratic';par.t0=0.;par.per=P0
AL=[(0,)+w for w in W0]+[(1,)+w for w in W5]
T=[w[3]+T0+(w[2]+.5*w[0])*P0 for w in AL];sig=[1.4826*np.median(abs(np.diff(w[4])))/2**.5 for w in AL]
allt=np.concatenate(T);ally=np.concatenate([w[4] for w in AL]);ix=np.cumsum([0]+[len(x) for x in T]);prim=np.concatenate([np.full(len(x),w[0]) for x,w in zip(T,AL)])==0
def model(p,t,prim,exp=2/1440,ss=3):
    """p = dT0(min), dP(1e-6 d), k, b, ln rho*(cgs), ecosw, esinw, u1, u2, depth2 (ppm)"""
    dt,dP,k,b,lr,ec,es,u1,u2,d2=p;P=P0+dP*1e-6;t0=T0+dt/1440;e=np.hypot(ec,es);om=np.degrees(np.arctan2(es,ec));aR=(6.674e-8*np.exp(lr)*(P*86400)**2/3/np.pi)**(1/3)*OUT_M
    ci=b/aR*(1+es)/(1-e*e)
    if not 0<=ci<.5:return None
    par.per=P;par.t0=t0;par.rp=k;par.a=aR;par.inc=np.degrees(np.arccos(ci));par.ecc=e;par.w=om;par.u=[u1,u2];par.fp=d2*1e-6;f=np.ones(len(t))
    par.t_secondary=t0+P*(.5+2/np.pi*ec)
    if e>0:
        m=batman.TransitModel(par,t[:1]);par.t_secondary=m.get_t_secondary(par)
    f[prim]=batman.TransitModel(par,t[prim],exp_time=exp,supersample_factor=ss).light_curve(par)
    f[~prim]=batman.TransitModel(par,t[~prim],transittype='secondary',exp_time=exp,supersample_factor=ss).light_curve(par)-par.fp;return f
OUT_M=(1+.2)**(1/3)   # (M1+M2)/M1 in Kepler's law
XB=[np.stack([np.ones(len(w[3])),w[3],w[3]**2],1) for w in AL];QB=[np.linalg.qr(x)[0] for x in XB]
def chi(p,red=1.):
    m=model(p,allt,prim)
    if m is None:return np.inf
    c=0
    for i in range(len(AL)):
        a,b=ix[i],ix[i+1];y,mm=ally[a:b],m[a:b];q=np.linalg.qr(XB[i]*mm[:,None])[0];r=y-q@(q.T@y);c+=(r*r).sum()/sig[i]**2
    return c
LD=((.27,.1),(.27,.1))   # broad limb-darkening prior, TESS band, Teff 5900-6100 K
def lp(p):
    dt,dP,k,b,lr,ec,es,u1,u2,d2=p
    if not(0<k<.4 and 0<=b<1.1 and -3<lr<3 and ec*ec+es*es<.09 and u1>0 and u1+u2<1 and u2>-.3):return -np.inf
    c=chi(p)
    if not np.isfinite(c):return -np.inf
    return -.5*c/BETA2-.5*((u1-LD[0][0])/LD[0][1])**2-.5*((u2-LD[1][0])/LD[1][1])**2-.5*np.log(ec*ec+es*es+1e-9)*0
BETA2=1.
if __name__=='__main__':
    from scipy.optimize import minimize
    p0=np.array([0,0,.17,.3,np.log(.8),0.,0.,.27,.27,1750.]);st=np.array([.5,1,.003,.1,.1,.001,.03,.05,.05,60])
    best=min((minimize(lambda q:min(-2*lp(p0+q*st),1e12),rng.normal(0,.5,10),method='Powell',options=dict(maxiter=20)) for _ in range(2)),key=lambda r:r.fun);pb=p0+best.x*st;c=chi(pb);n=len(ally)-3*len(AL)-10
    # correlated noise: ratio of the scatter of 30-minute means to the white-noise expectation
    m=model(pb,allt,prim);be=[]
    for i in range(len(AL)):
        a,b=ix[i],ix[i+1];q=np.linalg.qr(XB[i]*m[a:b,None])[0];r=(ally[a:b]-q@(q.T@ally[a:b]))/sig[i];u=np.floor(AL[i][3]*48);be+=[r[u==v].mean()*(u==v).sum()**.5 for v in np.unique(u) if (u==v).sum()>8]
    BETA2=max(1,np.var(be));print('best',np.round(pb,4),'chi2/n',c/n,'red-noise variance factor',BETA2)
    from multiprocessing import Pool
    with Pool(11) as pool:
        S=emcee.EnsembleSampler(40,10,lp,pool=pool);x=pb+st*.1*rng.normal(size=(40,10));x[:,3]=abs(x[:,3]);S.run_mcmc(x,7000)
    s=S.get_chain(discard=1500,thin=5,flat=True);np.save('chain.npy',s);print('acc',S.acceptance_fraction.mean(),'tau',S.get_autocorr_time(quiet=True).max())
    N='dT0_min dP_1e-6d k b lnrho ecosw esinw u1 u2 depth2_ppm'.split();q=np.percentile(s,[16,50,84],0);out['fit']={a:(q[1,i],(q[2,i]-q[0,i])/2) for i,a in enumerate(N)};out['fit'].update(chi2_per_dof=c/n,red_noise=BETA2,best=pb.tolist())
    for a,v in out['fit'].items():print(a,np.round(v,4))
    F0=[]
    for (k,sec,e,x,y,o) in AL:
        c=np.polyfit(x[o],y[o],2);F0+=[(k,24*u,v) for u,v in zip(x,y/np.polyval(c,x))]
    F0=np.array(F0);rows=[]
    for k in(0,1):
        q=F0[F0[:,0]==k]
        for c in np.arange(-6,6.01,.25):
            w=abs(q[:,1]-c)<.125;tt=np.array([c/24+T0+.5*k*P0]);rows.append((k,c,100*q[w,2].mean(),100*q[w,2].std()/w.sum()**.5,100*float(model(pb,np.linspace(tt[0]-.125/24,tt[0]+.125/24,7),np.full(7,k==0)).mean())))
    np.savetxt('folded.csv',np.array(rows),'%.4f',',',header='second_eclipse,hours,flux_percent,err,model_percent',comments='')
    json.dump(out,open('results.json','w'),indent=1,default=float)
