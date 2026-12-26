"""Transit-shape fit for a/R* (circular orbit, quadratic limb darkening). Needs batman-package and emcee. Run: python3 shape.py"""
from audit import *
import batman, emcee, json
for tic in (TIC,):
    ra,de,P,T0,T14,R,M,S=C[tic];dat=[]
    for s in S:
        t,o,bg,_=extract(tic,s,ra,de);x=(t-T0+P/2)%P-P/2
        a,b,sd=detrend(t,o['psf'],bg,abs(x)<.6*T14/24,clip=6);x=(a-T0+P/2)%P-P/2;m=abs(x)<.13
        exp=np.median(np.diff(t));d=x[m];f=b[m];h=np.floor(d*24*12);u=np.unique(h)  # 5-min phase bins
        X=np.array([d[h==k].mean() for k in u]);Y=np.array([f[h==k].mean() for k in u]);N=np.array([(h==k).sum() for k in u]);dat.append((X,Y,sd/np.sqrt(N),exp))
    def model(p):
        t0,rp,la,b,u1=p[:5];q=batman.TransitParams();q.t0=t0;q.per=P;q.rp=rp;q.a=np.exp(la);q.inc=np.degrees(np.arccos(min(1,b/q.a)));q.ecc=0;q.w=90;q.u=[u1,.15];q.limb_dark='quadratic'
        return [batman.TransitModel(q,X,supersample_factor=max(1,int(e*1440/3)),exp_time=e).light_curve(q) for X,_,_,e in dat]
    def lp(p):
        t0,rp,la,b,u1,j=p
        if not(abs(t0)<.02 and .03<rp<.4 and .7<la<3.5 and 0<=b<1+rp and 0<u1<.9 and .5<j<4):return -np.inf
        l=-.5*((u1-.45)/.1)**2
        for (X,Y,e,_),m in zip(dat,model(p)):
            c=np.sum(m*Y/e**2)/np.sum(m*m/e**2);l+=-.5*np.sum(((Y-c*m)/(e*j))**2)-len(Y)*np.log(j)
        return l
    a0=4.2083*(M*P*P)**(1/3)/R;p0=[0,.13,np.log(a0),.3,.45,1.1];rng=np.random.default_rng(2);np.random.seed(2)
    sm=emcee.EnsembleSampler(32,6,lp);sm.run_mcmc(np.array(p0)+rng.normal(size=(32,6))*[.001,.005,.03,.08,.04,.05],4000);c=sm.get_chain(discard=1500,thin=10,flat=True)
    aR=np.exp(c[:,2]);q=lambda v:'%.3f (%.3f-%.3f; 95%% %.3f-%.3f)'%tuple(np.percentile(v,[50,16,84,2.5,97.5]))
    rho=1.41*aR**3/(P*P*4.2083**3)  # solar mean density 1.41 g/cc
    r={'a_over_Rstar':aR,'b':c[:,3],'rp_over_rstar':c[:,1],'density_gcc':rho};r={k:[round(float(x),4) for x in np.percentile(v,[50,16,84,2.5,97.5])] for k,v in r.items()}
    print(tic,r,'(median, 16, 84, 2.5, 97.5 percentiles)');json.dump(r,open('shape.json','w'),indent=1)
