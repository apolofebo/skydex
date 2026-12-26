"""Shape of both eclipses of ELG-11 with an eccentric orbit: sizes relative to the orbit, tilt, eccentricity."""
import numpy as np,json,emcee
from multiprocessing import Pool
j=json.load(open('times.json'));P,TA,TB=j['P'],j['TA'],j['TB'];EXP={14:1800,40:600}
mu,wg=np.polynomial.legendre.leggauss(40);rr=(mu+1)/2;wg=wg/2
def loss(z,k,u1,u2):
    z=np.abs(z)[:,None];r=rr[None];c=(r*r+z*z-k*k)/(2*r*np.maximum(z,1e-9));a=np.where(z>=r+k,0,np.where(k>=z+r,np.pi,np.where((r>=z+k)|(z<1e-9),0,np.arccos(np.clip(c,-1,1)))));m=np.sqrt(1-r*r);I=1-u1*(1-m)-u2*(1-m)**2
    return (a*2*r*I*wg).sum(1)/(np.pi*(1-u1/3-u2/6))
def Mconj(e,w,f):Q=2*np.arctan2((1-e)**.5*np.sin(f/2),(1+e)**.5*np.cos(f/2));return Q-e*np.sin(Q)
def sepn(t,h,k,inc,tc):   # projected distance in units of a; tc = star 1 eclipsed
    e=np.hypot(h,k);w=np.arctan2(k,h);M=2*np.pi*(t-tc)/P+Mconj(e,w,np.pi/2-w);M=(M+np.pi)%(2*np.pi)-np.pi;Q=M+e*np.sin(M)
    for _ in range(12):Q=Q-(Q-e*np.sin(Q)-M)/(1-e*np.cos(Q))
    f=2*np.arctan2((1+e)**.5*np.sin(Q/2),(1-e)**.5*np.cos(Q/2));return (1-e*np.cos(Q))*np.sqrt(1-np.sin(inc)**2*np.sin(w+f)**2)
X=[]
for s,c in((14,TA),(40,TA+17*P),(40,TB+17*P),(60,TB+30*P)):
    d=np.load(f's{s}.npz');second=abs(((c-TA)/P+.5)%1-.5)>.05;hw=.27 if second else .12;t,f=d['t'],d['ap1.6'];w=abs(t-c)<.55;t,f=t[w],f[w];o=abs(t-c)>hw;co=np.polyfit(t[o]-c,f[o],1);f=f/np.polyval(co,t-c);sg=1.4826*np.median(abs(f[o]-1));k=abs(t-c)<hw+.06;n=int(round((c-(TB if second else TA))/P));t,f=t[k]-n*P,f[k]
    if s==60:b=np.floor(t*288);U,ii=np.unique(b,return_inverse=True);q=np.bincount(ii);t,f=np.bincount(ii,t)/q,np.bincount(ii,f)/q;sg=sg/np.median(q)**.5
    X.append((second,t,f,sg,EXP.get(s,300)/86400,s))
N=['s','ratio','inc','h','k','J','u1','dt','l3','m14','m40','m40b'];ND=12;PS=np.array([.03,.03,.12])
def model(p,i):
    s,q,inc,h,k,J,u,dt,l3=p[:9];r1=s/(1+q);r2=s-r1;sec,t,f,sg,ex,_=X[i];o=np.linspace(-.42,.42,5 if ex>.003 else 3)*ex;z=sepn((t[:,None]+o[None]).ravel(),h,k,inc,TA+dt);L2=J*q*q
    l=(L2*loss(z/r2,1/q,u,.2) if sec else loss(z/r1,q,u,.2))/(1+L2)*(1-l3);return 1-l.reshape(len(t),-1).mean(1)*(p[9+i] if i<3 else 1)
lo=np.array([.01,.5,1.5,-.9,-.5,.5,.1,-.01,0,.7,.7,.5]);hi=np.array([.1,2,np.pi/2,.2,.9,1.6,.8,.01,.2,1.3,1.3,1.5])
pri=lambda p:np.r_[(p[6]-.42)/.08,p[8]/.01,(p[9:]-1)/PS]
def lp(p):
    if (p<lo).any() or (p>hi).any() or np.hypot(p[3],p[4])>.9:return -np.inf
    return -np.log(np.hypot(p[3],p[4]))-.5*(pri(p)**2).sum()-.5*sum((((X[i][2]-model(p,i))/(X[i][3]*SC[i]))**2).sum() for i in range(len(X)))
SC=np.ones(len(X))
if __name__=='__main__':
    from scipy.optimize import least_squares
    best=None;sc=np.array([.002,.1,.003,.01,.02,.05,.05,.001,.005,.02,.02,.05])
    for q0 in(.8,.93,1.07,1.25):
        for i0 in(1.555,1.565):
            for k0 in(.4,.5):
                p0=np.array([.026,q0,i0,-.42,k0,1.,.42,0,.001,1,1,1]);f=lambda y:np.r_[np.concatenate([(X[i][2]-model(p0+y*sc,i))/X[i][3] for i in range(len(X))]),pri(p0+y*sc)];r=least_squares(f,np.zeros(ND),loss='soft_l1',f_scale=3,bounds=((lo-1e-9-p0)/sc,(hi+1e-9-p0)/sc));pp=p0+r.x*sc;print(q0,i0,k0,round(2*r.cost,1),np.round(pp,4),'e',np.hypot(pp[3],pp[4]).round(4),flush=True)
                if best is None or r.cost<best[0]:best=(r.cost,pp)
    p=np.clip(best[1],lo+1e-7,hi-1e-7)
    for i in range(len(X)):SC[i]=max(1,np.sqrt((((X[i][2]-model(p,i))/X[i][3])**2).mean()))
    print('n',[len(x[1]) for x in X],'scale',SC.round(2),'noise',[round(x[3],4) for x in X])
    with Pool(12) as pool:
        S=emcee.EnsembleSampler(48,ND,lp,pool=pool,moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)]);x=p+.1*sc*np.random.default_rng(1).normal(size=(48,ND));x=np.clip(x,lo+1e-6,hi-1e-6);S.run_mcmc(x,8000)
    c=S.get_chain(discard=3000,thin=20,flat=True);pc=lambda v:np.percentile(v,[2.5,16,50,84,97.5]).tolist();print('acc',S.acceptance_fraction.mean(),'tau',S.get_autocorr_time(quiet=True).max());O={n:pc(c[:,i]) for i,n in enumerate(N)};O['e']=pc(np.hypot(c[:,3],c[:,4]));O['omega1']=pc(np.degrees(np.arctan2(c[:,4],c[:,3])));O['inc_deg']=np.degrees(O['inc']).tolist();O['light_ratio']=pc(c[:,5]*c[:,1]**2);O['best']=p.tolist();O['misfit']=2*best[0];O['n']=int(sum(len(x[1]) for x in X))
    for k,v in O.items():print(k,np.round(v,5))
    json.dump(O,open('shape.json','w'),indent=1)
