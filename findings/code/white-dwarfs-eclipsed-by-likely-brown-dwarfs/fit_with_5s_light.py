# joint fit, version 2: Gaia 5-second CCD light + TESS (each sector folded into 10 s bins, smeared over the full frame) + single archive images
import numpy as np,pandas as pd,numba as nb,math,json,sys,glob,os,emcee,time,warnings;warnings.filterwarnings('ignore')
from ecl import ld,frac
from ccdread import read
from jfit import mod
RJ=0.10045
@nb.njit(fastmath=True,cache=True)
def modmin(m,ex,Pmin,r1,r2,ci,u,ns,uni):
    # same as mod() with time given in minutes from mid-eclipse, ex in minutes
    o=np.ones(len(m));w=(r1+r2)*1.1
    for i in range(len(m)):
        if abs(m[i])*2*math.pi/Pmin>w+math.pi*ex[i]/Pmin*1.05:continue
        s=0.
        for k in range(ns):
            ph=2*math.pi*(m[i]+ex[i]*((k+.5)/ns-.5))/Pmin;c=math.cos(ph)
            if c<0:s+=1.;continue
            sn=math.sin(ph);z=math.sqrt(sn*sn+ci*ci*c*c)/r1;s+=frac(z,r2/r1) if uni else ld(z,r2/r1,u)
        o[i]=s/ns
    return o
def tessfold(files,P,T0,win=14.,bw=10.):
    """files: list of (sector label, t, f, w, dt). returns arrays sector index, minutes, flux, weight, exposure minutes, mid time per sector"""
    R=[]
    for j,(lab,t,f,w,dt) in enumerate(files):
        o=np.argsort(t);t,f,w=t[o],f[o],w[o];x=((t-T0)/P+.5)%1-.5;ecl=abs(x)*P*1440<4.5+dt*1440/2
        # running median of out-of-eclipse points (2 h; 6 h for slow frames), then a wave at the orbital period
        W=max(7,int((2 if dt<.004 else 8)/24/dt)|1);g=pd.Series(np.where(ecl,np.nan,f));b=g.rolling(W,center=True,min_periods=max(3,W//5)).median().interpolate(limit_direction='both').values
        y=f-b;ok=np.isfinite(y)&(w>0);t,x,y,w,ecl=[v[ok] for v in(t,x,y,w,ecl)]
        k=~ecl
        for _ in range(4):
            A=np.c_[np.ones(len(x)),np.cos(2*np.pi*x),np.sin(2*np.pi*x)];s=np.sqrt(w[k]);c=np.linalg.lstsq(A[k]*s[:,None],y[k]*s,rcond=None)[0];z=(y-A@c)*np.sqrt(w);sd=1.4826*np.median(abs(z[k]));k=(~ecl)&(abs(z)<4*sd)
        y=y-A@c;w=w/sd**2;good=ecl|(abs(z)<4.5*sd);good&=(y*np.sqrt(w)<6)
        m=x*P*1440;n=good&(abs(m)<win+dt*1440/2);h=np.floor((m[n]+60)/(bw/60)).astype(int);u,i=np.unique(h,return_inverse=True);sw=np.bincount(i,w[n]);sy=np.bincount(i,w[n]*y[n]);sm=np.bincount(i,w[n]*m[n])
        R.append(pd.DataFrame(dict(s=j,m=sm/sw,y=sy/sw,w=sw,x=dt*1440,tm=np.average(t[n],weights=w[n]))))
    return pd.concat(R,ignore_index=True)
@nb.njit(fastmath=True,cache=True)
def amp(Y,w,m,sec,ns):
    C=0.;out=np.zeros(ns)
    for q in range(ns):
        sw=sy=syy=sx=sxx=sxy=0.
        for i in range(len(Y)):
            if sec[i]!=q:continue
            X=m[i]-1;sw+=w[i];sy+=w[i]*Y[i];syy+=w[i]*Y[i]*Y[i];sx+=w[i]*X;sxx+=w[i]*X*X;sxy+=w[i]*X*Y[i]
        v=max(sxx-sx*sx/sw,1e-9);A=max(0.,(sxy-sx*sy/sw)/v);C+=syy-sy*sy/sw-2*A*(sxy-sx*sy/sw)+A*A*v;out[q]=A
    return C,out
class Sys:
    def __init__(q,sid,P,T0,M1,R1,M2=(.055,.015),extra=None,tess=None,u=.25,ccd='ccd',floor=.008,sm=True,mr=None):
        q.mr=mr   # (radius grid, mass grid, scatter): cooling-model mass for a radius
        q.sid=sid;q.P0=P;q.T0=T0;q.M1=M1;q.R1=R1;q.M2=M2;q.u=u;d=q.g=read(sid,ccd);x=((d.mjd-T0)/P+.5)%1-.5;d['min']=x*P*1440;bad=(d.fl&1152)!=0
        if bad.mean()<.9:d=d[~bad]
        o=d[abs(d['min'])>8];ph=2*np.pi*(o.mjd-T0)/P;A=np.c_[np.ones(len(o)),np.cos(ph)];w=1/np.hypot(o.re,.01);k=np.ones(len(o),bool)
        for _ in range(4):
            c=np.linalg.lstsq((A*w.values[:,None])[k],(o.r.values*w.values)[k],rcond=None)[0];z=(o.r.values-A@c)*w.values;k=abs(z)<4*1.4826*np.median(abs(z))
        q.c=c;q.refl=-c[1]/c[0];n=d[(abs(d['min'])<9)&((d.ccd>0)|sm)];sc=1.4826*np.median(abs((o.r.values-A@c)/o.re));q.es=max(sc,1.)
        q.gt=n.mjd.values;b=c[0]+c[1]*np.cos(2*np.pi*(n.mjd.values-T0)/P);q.gy=n.r.values/b;q.ge=np.hypot(n.re.values*q.es,np.where(n.ccd==0,.02,floor));q.gx=np.where(n.ccd==0,2.9,4.42)/86400;q.gtr=n.tr.values;q.gccd=n.ccd.values
        q.ex=extra;q.has=tess is not None
        if q.has:
            q.T=tess;q.ns=int(tess.s.max())+1;q.tm=tess.tm.values;q.cyc=np.round((q.tm-T0)/P);q.m=tess.m.values;q.y=tess.y.values;q.w=tess.w.values;q.sx=tess.x.values;q.s=tess.s.values
        q.sp=3e-9
    def a(q,M1,P,M2):return ((M1+M2)*(P/365.25)**2)**(1/3)*215.032
    def parts(q,th,full=False):
        dp,dt,M1,R1,R2,ci,dg,M2=th;P=q.P0+dp*q.sp;t0=q.T0+dt/86400;a=q.a(M1,P,M2);ci=abs(ci)
        m=mod(q.gt,q.gx,P,t0,R1/a,R2/a,ci,q.u,3,False);c2=(((q.gy-(m*(1-dg)+dg))/q.ge)**2);c3=0.;c4=0.;A=None
        if q.has:
            sh=(dt/86400+q.cyc*(P-q.P0))*1440;mt=modmin(q.m-sh,q.sx,P*1440,R1/a,R2/a,ci,0.,15,True);c3,A=amp(q.y,q.w,mt,q.s,q.ns)
        if q.ex is not None:
            e=q.ex;mm=mod(e.t.values,e.x.values,P,t0,R1/a,R2/a,ci,q.u,15,False);z=((e.f.values-mm)/e.e.values)**2;c4=np.minimum(z,16).sum()
        if full:return m*(1-dg)+dg,(mm if q.ex is not None else None),A
        return c2.sum(),c3,c4
    def lp(q,th):
        dp,dt,M1,R1,R2,ci,dg,M2=th
        if not(.15<M1<1.3 and .003<R1<.06 and R1<R2<.5 and -.6<ci<.6 and -.02<dg<.3 and abs(dt)<200 and .005<M2<.3):return -np.inf
        if abs(ci)*q.a(M1,q.P0,M2)>R1+R2:return -np.inf
        c=sum(q.parts(th));pm=((M1-q.M1[0])/q.M1[1])**2 if q.mr is None else ((M1-np.interp(R1,q.mr[0],q.mr[1]))/q.mr[2])**2
        return -.5*(c+pm+((R1-q.R1[0])/q.R1[1])**2+(dg/.005)**2+((M2-q.M2[0])/q.M2[1])**2)
Q=None
def LP(t):return Q.lp(t)
def run(q,N=3000,nw=32,seed=1,verbose=True,discard=.35):
    global Q;Q=q;from scipy.optimize import minimize
    best=None
    for ci in (.01,.05,.1,.15):
        for R2 in (.08,.11,.15):
            a=q.a(q.M1[0],q.P0,q.M2[0])
            if ci*a>R2:continue
            x0=np.array([0,0,q.M1[0],q.R1[0],R2,ci,0.,q.M2[0]]);S=x0+np.vstack([np.zeros(8),np.diag([.5,4,.03,.001,.01,.02,.002,.005])]);f=minimize(lambda x:-q.lp(x) if np.isfinite(q.lp(x)) else 1e12,x0,method='Nelder-Mead',options=dict(maxiter=900,initial_simplex=S))
            if best is None or f.fun<best.fun:best=f
    x=best.x.copy();x[5]=abs(x[5])
    if verbose:print(q.sid,'best',np.round(x,4),'chi2 gaia,tess,img',np.round(q.parts(x),1),'n',len(q.gt),len(q.m) if q.has else 0,len(q.ex) if q.ex is not None else 0,flush=True)
    rng=np.random.default_rng(seed);sc=np.array([.3,1.,.02,.0004,.003,.01,.002,.008]);p0=np.array([x+rng.normal(size=8)*sc for _ in range(nw)])
    for i in range(nw):
        f=1.
        while not np.isfinite(q.lp(p0[i])):p0[i]=x+rng.normal(size=8)*sc*f*.6;f*=.8
    s=emcee.EnsembleSampler(nw,8,LP,moves=[(emcee.moves.DEMove(gamma0=2.38/np.sqrt(16)*.7),.75),(emcee.moves.DESnookerMove(),.15),(emcee.moves.StretchMove(),.1)]);s.run_mcmc(p0,N)
    c=s.get_chain(discard=int(N*discard),flat=True).copy();c[:,5]=abs(c[:,5]);l=s.get_log_prob(discard=int(N*discard),flat=True)
    P=q.P0+c[:,0]*q.sp;T=q.T0+c[:,1]/86400;a=q.a(c[:,2],P,c[:,7]);r1=c[:,3]/a;r2=c[:,4]/a;b=c[:,5]
    def cont(r):return np.arcsin(np.sqrt(np.clip((r*r-b*b)/(1-b*b),0,1)))*P*86400/np.pi     # full duration for contact at distance r
    out=dict(sid=q.sid,P=np.median(P),eP=P.std(),T0=np.median(T),eT0=T.std()*86400,refl=q.refl,chi=[float(v) for v in q.parts(c[l.argmax()])],n=[len(q.gt),len(q.m) if q.has else 0,len(q.ex) if q.ex is not None else 0],best=c[l.argmax()].tolist(),lp=float(l.max()))
    # surface gravity-free observables: total duration, totality, ingress
    for k,v in dict(M1=c[:,2],R1=c[:,3],R2RJ=c[:,4]/RJ,inc=np.degrees(np.arccos(b)),b=b*a/c[:,4],a=a,dg=c[:,6],M2=c[:,7],T14=cont(r1+r2),T23=cont(r2-r1),T50=cont(r2),k=c[:,4]/c[:,3]).items():out[k]=[round(float(z),5) for z in np.percentile(v,[2.5,16,50,84,97.5])]
    out['tau']=float(np.max(s.get_autocorr_time(quiet=True)));out['acc']=float(s.acceptance_fraction.mean());return out,c,l
