"""Two physical models. TWIN: 2.07 d, two similar stars, both eclipses. SINGLE: 1.035 d, one eclipse per orbit by a dim companion. What must each show between the dips?"""
import numpy as np,pandas as pd,json,emcee
from multiprocessing import Pool
from period import d,T0
exec(open('loss.py').read())
E=json.load(open('period.json'));eph=E['eph'];fl=d.band.map(dict(r=.018,g=.022)).values;t=d.t.values;y=d.rel.values;e=np.hypot(d.rerr.values,fl);R=(d.band=='r').values;O={}
def lc(P,t0,s,k,ci,J,u):   # star 1 radius s/(1+k) in units of the separation; circular orbit
    ph=2*np.pi*(t-t0)/P;r1=s/(1+k);z=np.sqrt(np.sin(ph)**2+(ci*np.cos(ph))**2);front=np.cos(ph)>0;near=z<s*1.001;f=np.ones(len(t));L2=J*k*k
    q=near&front;f[q]-=loss(z[q]/r1,k,u)/(1+L2);q=near&~front
    if q.any():f[q]-=L2*loss(z[q]/(k*r1),1/k,u)/(1+L2)
    return f
def model(p,twin):
    s,k,ci,Jr,Jg,dt,lr,lg,lq,ct,ar,ag=p;er=tide(p,0) if PHYS else lq;eg=tide(p,1) if PHYS else ct;P=eph[1] if twin else eph[1]/2;x=2*np.pi*(t-eph[0]-dt)/P;y_=np.where(R,lc(P,eph[0]+dt,s,k,ci,Jr,.5),lc(P,eph[0]+dt,s,k,ci,Jg,.65))
    return y_*np.where(R,lr,lg)*(1-np.where(R,er,eg)*np.cos(2*x)-np.where(R,ar,ag)*np.cos(x))   # tidal wave (two humps per orbit) and heating or beaming wave
PHYS=True
def roche(q):return .49*q**(2/3)/(.6*q**(2/3)+np.log(1+q**(1/3)))   # share of the separation that star of mass ratio q can fill
def tide(p,b):   # half-size of the tidal wave of two stars: strength * mass ratio * radius^3
    s,k,ci,Jr,Jg=p[:5];q=np.exp(p[8]);r1=s/(1+k);r2=r1*k;L=(Jg if b else Jr)*k*k;return p[9]*(1-ci*ci)*(q*r1**3+L*r2**3/q)/(1+L)
def lp(p,twin):
    s,k,ci,Jr,Jg,dt,lr,lg,er,eg,ar,ag=p;pq=0
    if PHYS:
        q=np.exp(er);r1=s/(1+k);r2=r1*k
        if not((.7<q<1.43) if twin else (.02<q<1.5)) or r2>roche(q) or r1>roche(1/q) or not .6<eg<2.2:return -np.inf
        pq=-.5*((eg-1.35)/.2)**2;er=eg=0
    if not(.05<s<.95 and (.6 if twin else .1)<k<(1.67 if twin else 1.0) and 0<=ci<s and (.3 if twin else 0)<=Jr<(3 if twin else 1.2) and (.3 if twin else 0)<=Jg<(3 if twin else 1.2) and abs(dt)<.05):return -np.inf
    r=(y-model(p,twin))/e/SC;return -np.sum(4*(np.sqrt(1+r*r/4)-1))-.5*((lr-1)/.02)**2-.5*((lg-1)/.02)**2-.5*((er**2+eg**2+ar**2+ag**2)/(.003 if twin and PHYS else .1)**2)+pq
SC=1.
pc=lambda v:np.percentile(v,[2.5,16,50,84,97.5]).round(5).tolist()
if __name__=='__main__':
    from scipy.optimize import minimize
    rng=np.random.default_rng(6);SC=np.sqrt(E['two']/len(d));N='s k cosi Jr Jg dt lr lg lnq_or_tide_r strength_or_tide_g heat_r heat_g'.split()
    for nm,twin,st,PHYS in(('twin',True,[.35,1.,.18,1,1,0,1,1,0,1.35,0,0],True),('single',False,[.6,.5,.36,.05,.05,0,1,1,-1.2,1.35,0,0],True),('twin_free',True,[.35,1.,.18,1,1,0,1,1,0,0,0,0],False),('single_free',False,[.6,.5,.36,.05,.05,0,1,1,0,0,0,0],False)):
        globals().update(PHYS=PHYS);w=np.array([.01,.05,.01,.03,.03,.002,.003,.003,.003,.003,.003,.003]);w[8:10]=(.1,.1) if PHYS else (.003,.003);x=np.array(st)+w*rng.normal(size=(48,12));x[:,2:5]=abs(x[:,2:5]);x=np.array([q if np.isfinite(lp(q,twin)) else np.array(st)+.01*w for q in x])+1e-6*rng.normal(size=(48,12))
        with Pool(12) as p:S=emcee.EnsembleSampler(48,12,lp,args=(twin,),pool=p,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.StretchMove(),.3)]);S.run_mcmc(x,5000)
        c=S.get_chain(discard=2000,thin=20,flat=True);l=S.get_log_prob(discard=2000,thin=20,flat=True);o={n:pc(c[:,i]) for i,n in enumerate(N)};o['r1']=pc(c[:,0]/(1+c[:,1]));o['r2']=pc(c[:,0]*c[:,1]/(1+c[:,1]));o['L2_r']=pc(c[:,3]*c[:,1]**2/(1+c[:,3]*c[:,1]**2));P=eph[1]*(1 if twin else .5);o['rho_total_sun']=pc(3*np.pi/(6.674e-8*(P*86400)**2)/1.41*1/(c[:,0]/(1+c[:,1]))**3);o['best_lnp']=float(l.max());o['best']=c[l.argmax()].tolist();o['tau']=float(S.get_autocorr_time(quiet=True).max())
        # the tide that round-star theory asks for: about 1.2 * q * (R1/a)^3 * sin(i)^2 for star 1
        r1=c[:,0]/(1+c[:,1]);r2=r1*c[:,1];si=1-c[:,2]**2
        o['tide_expected_q1']=pc(1.3*(r1**3+c[:,3]*c[:,1]**2*r2**3)/(1+c[:,3]*c[:,1]**2)*si);r=(y-model(np.array(o['best']),twin))/e;o['chi2']=float(np.sum(8*(np.sqrt(1+(r/SC)**2/4)-1)));o['n']=len(y);o['tide_r']=pc([tide(q,0) for q in c[::5]]) if PHYS else o['lnq_or_tide_r'];O[nm]=o;print(nm);[print('  ',a,b) for a,b in o.items() if a!='best']
    json.dump(O,open('shape.json','w'),indent=1)
