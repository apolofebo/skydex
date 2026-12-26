"""Shape of both eclipses of ELG-13 with an eccentric orbit: sizes relative to the orbit, tilt, eccentricity."""
import numpy as np,json,emcee
from multiprocessing import Pool
j=json.load(open('times.json'));P,TA,TB=j['P'],j['TA'],j['TB'];EXP={2:1800,29:600,30:600}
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
for s,c in((29,TB+14*P),(30,TA+15*P),(30,TB+15*P),(69,TA+36*P),(104,TB+55*P),(105,TA+56*P),(107,TA+57*P),(107,TB+57*P)):
    d=np.load(f's{s}.npz');t,f=d['t'],d['ap1.6'];w=abs(t-c)<.4;t,f=t[w],f[w];o=abs(t-c)>.17;co=np.polyfit(t[o]-c,f[o],1);f=f/np.polyval(co,t-c);sg=1.4826*np.median(abs(f[o]-1));k=abs(t-c)<.22
    second=abs(((c-TA)/P+.5)%1-.5)>.05;n=int(round((c-(TB if second else TA))/P));X.append((second,t[k]-n*P,f[k],sg,EXP.get(s,200)/86400,s))
N=['s','ratio','inc','h','k','J','u1','dt','l3']
def model(p,i):
    s,q,inc,h,k,J,u,dt,l3=p;r1=s/(1+q);r2=s-r1;sec,t,f,sg,ex,_=X[i];o=np.linspace(-.42,.42,5 if ex>.003 else 3)*ex;z=sepn((t[:,None]+o[None]).ravel(),h,k,inc,TA+dt);L2=J*q*q
    l=(L2*loss(z/r2,1/q,u,.2) if sec else loss(z/r1,q,u,.2))/(1+L2)*(1-l3);return 1-l.reshape(len(t),-1).mean(1)
def lp(p):
    s,q,inc,h,k,J,u,dt,l3=p
    if not(.01<s<.1 and .6<q<1.6 and 1.5<inc<=np.pi/2 and np.hypot(h,k)<.8 and .5<J<1.6 and 0<u<.8 and abs(dt)<.01 and 0<=l3<.3):return -np.inf
    L=-.5*((u-.40)/.08)**2-.5*(l3/.01)**2-np.log(np.hypot(h,k))
    # surface brightness and size tied loosely: both stars lie on one main sequence
    return L-.5*sum((((X[i][2]-model(p,i))/(X[i][3]*SC[i]))**2).sum() for i in range(len(X)))
SC=np.ones(len(X))
if __name__=='__main__':
    from scipy.optimize import least_squares
    best=None
    for q0 in(.8,.9,1.,1.1,1.25):
        for i0 in(1.555,1.562):
            p0=np.array([.036,q0,i0,-.31,.13,1.,.4,0,.001]);sc=np.array([.002,.1,.003,.01,.02,.05,.05,.001,.005]);r=least_squares(lambda y:np.r_[np.concatenate([(X[i][2]-model(p0+y*sc,i))/X[i][3] for i in range(len(X))]),((p0+y*sc)[6]-.4)/.08,((p0+y*sc)[8])/.01],np.zeros(9),bounds=((np.array([.01,.6,1.5,-.6,-.4,.5,0,-.01,-1e-6])-p0)/sc,(np.array([.1,1.6,np.pi/2,.1,.6,1.6,.8,.01,.3])-p0)/sc));pp=p0+r.x*sc;print(q0,i0,round(2*r.cost,1),np.round(pp,4))
            if best is None or r.cost<best[0]:best=(r.cost,pp)
    p=best[1];
    for i in range(len(X)):SC[i]=max(1,np.sqrt((((X[i][2]-model(p,i))/X[i][3])**2).mean()))
    print('n',sum(len(x[1]) for x in X),'scale',SC.round(2))
    with Pool(8) as pool:
        S=emcee.EnsembleSampler(36,9,lp,pool=pool,moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)]);x=p+.2*rngn if (rngn:=np.random.default_rng(1).normal(size=(36,9))*np.array([3e-4,.03,5e-4,2e-4,.005,.01,.03,1e-4,.003])) is not None else 0;x[:,2]=np.minimum(x[:,2],np.pi/2-1e-5);x[:,8]=abs(x[:,8]);S.run_mcmc(x,5000)
    c=S.get_chain(discard=2000,thin=20,flat=True);print('acc',S.acceptance_fraction.mean(),'tau',S.get_autocorr_time(quiet=True).max());O={n:np.percentile(c[:,i],[2.5,16,50,84,97.5]).tolist() for i,n in enumerate(N)};e=np.hypot(c[:,3],c[:,4]);O['e']=np.percentile(e,[2.5,16,50,84,97.5]).tolist();O['omega1']=np.percentile(np.degrees(np.arctan2(c[:,4],c[:,3])),[2.5,16,50,84,97.5]).tolist();O['inc_deg']=np.degrees(O['inc']).tolist();O['light_ratio']=np.percentile(c[:,5]*c[:,1]**2,[2.5,16,50,84,97.5]).tolist();O['best']=p.tolist();O['chi2']=2*best[0];O['n']=int(sum(len(x[1]) for x in X))
    for k,v in O.items():print(k,np.round(v,5))
    np.savetxt('shape_chain.csv',c[::4],'%.7g',',',header=','.join(N),comments='');json.dump(O,open('shape.json','w'),indent=1)
