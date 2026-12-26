"""Eclipses and Gaia velocities fitted together: shape, clock, orbit. The companion's surface gravity follows without knowing the host."""
import numpy as np,json,pandas as pd,sys,emcee
from scipy.optimize import least_squares
from multiprocessing import Pool
TB=2457000;P0,T0=13.5663,2461183.249-TB;G=2942.2062   # Rsun^3/Msun/day^2
tn,tw=np.polynomial.legendre.leggauss(24)
def loss(z,k,u1,u2=.2):
    """light hidden from a disc of radius 1 by a dark disc of radius k at distance z; nodes follow the hidden region"""
    z=np.abs(z);lo=np.clip(np.abs(z-k),0,1);hi=np.clip(z+k,0,1);F=lambda r:(lambda m:np.pi*((1-u1-u2)*r*r+(u1+2*u2)*2/3*(1-m**3)-u2/2*(1-m**4)))(np.sqrt(np.clip(1-r*r,0,1)))
    c0=np.where(k>z,F(np.minimum(np.maximum(k-z,0),1)),0);h=((hi-lo)/2)[:,None];th=tn*np.pi/2;r=((hi+lo)/2)[:,None]+h*np.sin(th);c=(r*r+(z*z)[:,None]-k*k)/(2*r*np.maximum(z,1e-9)[:,None]);a=np.arccos(np.clip(c,-1,1));m=np.sqrt(np.clip(1-r*r,0,1))
    return (c0+np.where(hi>lo,(2*a*r*(1-u1*(1-m)-u2*(1-m)**2)*h*np.cos(th)*np.pi/2*tw).sum(1),0))/(np.pi*(1-u1/3-u2/6))
A=np.load('lc.npy');D=pd.read_csv('dips.csv').dropna();ev=[]
for _,q in D.iterrows():
    c=T0+q.cycle*P0;k=(A[:,3]==q.sector)&(abs(A[:,0]-c)<.5);t,f=A[k,0],A[k,1];b=np.floor(t*96);U,i=np.unique(b,return_inverse=True);n=np.bincount(i);t=np.bincount(i,t)/n;f=np.bincount(i,f)/n;sd=A[k,2][0]/np.sqrt(n);o=abs(t-c)>.18;B=np.stack([np.ones(len(t)),t-c],1);co=np.linalg.lstsq(B[o]/sd[o,None],f[o]/sd[o],rcond=None)[0];s=max(1,np.std((f[o]-B[o]@co)/sd[o]));ev.append((int(q.cycle),t,f,sd*s,B,int(q.sector)))
R=pd.read_csv('targets_rv.csv');tr=R.t.values+2455197.5-TB;v=R.v.values;ve=R.e.values
import os
if os.environ.get('GALAH','0')=='1':tr=np.r_[tr,266.20];v=np.r_[v,12.03];ve=np.r_[ve,.5]   # GALAH DR4 spectrum of 2015-08-31; .5 km/s allows for the zero point
NM=['dT','dP','k','b','lnrho','sc','ss','K','gam','u1','jit']
def kep(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(8):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2))
def orb(p):
    e=p[5]**2+p[6]**2;w=np.arctan2(p[6],p[5]);return e,w
def rv(p,t):
    e,w=orb(p);f=np.pi/2-w;E=2*np.arctan2((1-e)**.5*np.sin(f/2),(1+e)**.5*np.cos(f/2));M0=E-e*np.sin(E);nu=kep(M0+2*np.pi*(t-T0-p[0])/(P0+p[1]),e);return p[8]+p[7]*(np.cos(nu+w)+e*np.cos(w))
def geom(p):
    e,w=orb(p);P=P0+p[1];ar=(G*np.exp(p[4])*P*P/(4*np.pi**2))**(1/3);d=(1-e*e)/(1+e*np.sin(w));ci=p[3]/(ar*d);return e,w,P,ar,d,ci
def lres(p):
    e,w,P,ar,d,ci=geom(p);vel=2*np.pi/P*ar*(1+e*np.sin(w))/(1-e*e)**.5;o=[]
    for n,t,f,s,B,sec in ev:
        x=t-(T0+p[0]+n*P);off=(-1/144,0,1/144) if sec==1 else (0,);y=1-np.mean([loss(np.hypot(p[3],vel*(x+u)),p[2],p[9]) for u in off],0);W=B/s[:,None];co=np.linalg.lstsq(W*y[:,None],f/s,rcond=None)[0];o.append(f/s-W@co*y)
    return np.concatenate(o)
PR=None  # host density prior (ln rho, error)
def lnp(p,lc=True,vel=True):
    e=p[5]**2+p[6]**2
    if e>.8 or not .02<p[2]<.3 or not 0<=p[3]<1.2 or not -5<p[4]<2.5 or not 0<p[7]<60 or not 0<p[9]<.8 or not 0<=p[10]<15 or abs(p[0])>.2 or abs(p[1])>.01:return -np.inf
    l=-.5*((p[9]-.32)/.1)**2
    if PR:l-=.5*((p[4]-PR[0])/PR[1])**2
    if lc:l-=.5*(lres(p)**2).sum()
    if vel:s=ve**2+p[10]**2;l-=.5*((v-rv(p,tr))**2/s+np.log(s)).sum()
    return l
pc=lambda q:np.percentile(q,[2.5,16,50,84,97.5]).tolist()
def derive(c):
    r=[]
    for p in c:
        e,w,P,ar,d,ci=geom(p);r2=p[2]/ar;g=2*np.pi*(1-e*e)**.5*p[7]*1e5/(P*86400)/(r2**2*(1-ci*ci)**.5);r.append((e,np.degrees(w)%360,ar,np.degrees(np.arccos(ci)),np.log10(g),np.exp(p[4]),24*P/np.pi*np.sqrt(max((1+p[2])**2-p[3]**2,0))/ar*(1-e*e)**.5/(1+e*np.sin(w))))
    return np.array(r)
if __name__=='__main__':
    if len(sys.argv)>2:PR=(float(sys.argv[1]),float(sys.argv[2]))
    tag=sys.argv[3] if len(sys.argv)>3 else 'free'
    print('events',len(ev),'points',sum(len(q[1]) for q in ev));best=None
    for ss in(-.3,0,.3):
        q0=np.array([0,0,.088,.3,-1.4,.1,ss,12.3,21.4,.32,1.]);f=lambda p:np.r_[lres(p),(v-rv(p,tr))/ve,(p[9]-.32)/.1]+0
        r=least_squares(f,q0,x_scale=[.002,1e-5,.002,.1,.2,.1,.1,1,1,.1,1],bounds=([-.2,-.01,.02,0,-5,-.85,-.85,0,-50,0,0],[.2,.01,.3,1.2,2.5,.85,.85,60,90,.8,15]));print(ss,2*r.cost,r.x.round(4),flush=True)
        if best is None or r.cost<best.cost:best=r
    rng=np.random.default_rng(3);x=best.x+rng.normal(size=(36,11))*np.array([.0015,1e-5,.0008,.05,.05,.05,.05,.8,.6,.05,.3]);x[:,3]=abs(x[:,3]);x[:,10]=abs(x[:,10])
    with Pool(12) as q:
        S=emcee.EnsembleSampler(36,11,lnp,pool=q,moves=[(emcee.moves.DEMove(),.6),(emcee.moves.StretchMove(),.4)]);S.run_mcmc(x,5000)
    c=S.get_chain(discard=1500,thin=20,flat=True);d=derive(c);O={n:pc(c[:,i]) for i,n in enumerate(NM)};O|={n:pc(d[:,i]) for i,n in enumerate(['e','w','a_R1','incl','logg2','rho','T14'])};O['tau']=float(S.get_autocorr_time(quiet=True).max());b=c[S.get_log_prob(discard=1500,thin=20,flat=True).argmax()];O['best']=b.tolist();O['chi_lc']=float((lres(b)**2).sum());O['chi_rv']=float((((v-rv(b,tr))/ve)**2).sum())
    np.savetxt(f'chain_{tag}.csv',np.c_[c,d][::2],'%.6g',',',header=','.join(NM+['e','w','a_R1','incl','logg2','rho','T14']),comments='');json.dump(O,open(f'joint_{tag}.json','w'),indent=1)
    for k,q in O.items():print(k,np.round(q,5))
