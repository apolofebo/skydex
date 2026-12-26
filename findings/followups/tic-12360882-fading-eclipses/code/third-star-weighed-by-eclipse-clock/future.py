"""Uncertainty of the three-body solution and what it predicts for the coming eclipses."""
from nbody import *
import emcee,tilt as W
FLIP=json.load(open("solutions.json"))[0][1]
def lnp(p):
    if (p<LO).any() or (p>HI).any():return -np.inf
    r=res(p,FLIP);return -np.sum(9*(np.sqrt(1+r*r/9)-1))
g=json.load(open('tilt.json'))['p'];geo=np.array(g)
YRS=np.array([2025.6,2026.5,2027.6,2028.5,2029.5,2030.5,2031.5]);bt=lambda y:(y-2000)*365.25+2451545-2457000
GG=TC[:7,7:]@np.linalg.inv(CT);GL=np.linalg.cholesky(TC[:7,:7]-GG@TC[7:,:7]+np.eye(7)*1e-12)
def predict(p,flip=0,seed=None):
    _,inc=model(p,flip,tq=te[:1]);inc=np.minimum(inc,180-inc);geo=np.array(g);geo[:7]+=GG@(inc-ti)+(GL@np.random.default_rng(seed).normal(size=7) if seed is not None else 0)   # sizes that go with these tilts
    s=sim(p,flip);s.dt=.12;out=dict(depth={},end={});a=(G*M12/(2*np.pi/p[0])**2)**(1/3);S=geo[0];B=[];n0=int((bt(2025.)-p[1])/p[0])
    sp=.3024
    for n in range(n0,n0+1900,3):
        for h in(0,1):
            t,b,z=conj_fast(s,p[1]+(n+h*sp)*p[0]);B.append((t,h,b/a))
    B=np.array(B)
    for h in(0,1):
        q=B[B[:,1]==h];d=[]
        dist=lambda b:b
        for y in YRS:
            b=np.interp(bt(y),q[:,0],q[:,2]);e2=geo[2]**2+geo[3]**2;sg=1 if h==0 else -1;D=(1-e2)/(1+sg*geo[3]);out['depth'][f'{h}_{y}']=float(1-W.light(np.array([0.]),h,geo,b/D,1)[0])
        k=np.where(q[:,2]>S)[0];out['end'][h]=float(W.year(q[k[0],0])) if len(k) else 9999.
    return out
def pj(a):return predict(np.array(a[0]),*a[1:])
if __name__=='__main__':
    R=json.load(open('solutions.json'));top=[np.array(x) for c,f,x in R if f==R[0][1] and c<R[0][0]+15];rng=np.random.default_rng(2);W0=48
    x=np.array([top[0] if i<40 else top[1+i%max(1,len(top)-1) if len(top)>1 else 0] for i in range(W0)])+rng.normal(size=(W0,12))*XS*np.array([.05,.1,.2,.2,.3,.2,.1,.3,.2,.2,.2,.3])
    with Pool(14) as q:
        S=emcee.EnsembleSampler(W0,12,lnp,pool=q,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]);S.run_mcmc(x,4500);c=S.get_chain(discard=2000,thin=25,flat=True);l=S.get_log_prob(discard=2000,thin=25,flat=True);print('acc',S.acceptance_fraction.mean(),'tau',S.get_autocorr_time(quiet=True).max(),'best',-2*l.max())
        pc=lambda v:np.percentile(v,[2.5,16,50,84,97.5]).tolist();O={n:pc(c[:,i]) for i,n in enumerate(NM)};O['mutual']=pc([mutual(p) for p in c]);O['best']=c[l.argmax()].tolist();O['misfit']=-2*l.max()
        for k,v in O.items():print(k,np.round(v,4))
        P=q.map(pj,[(p.tolist(),FLIP,i) for i,p in enumerate(c[rng.choice(len(c),400)])],chunksize=5);O['depth']={k:pc([p['depth'][k] for p in P]) for k in P[0]['depth']};O['end']={h:pc([p['end'][h] for p in P]) for h in(0,1)}
        A=[(x,f) for c_,f,x in R if c_<R[0][0]+45];Q=q.map(pj,A);O['others']=[dict(misfit=R[i][0],mutual=float(mutual(np.array(A[i][0]))),end=Q[i]['end'],d27=[Q[i]['depth'][f'{h}_2027.6'] for h in(0,1)]) for i in range(len(A))]
    print(json.dumps(dict(depth={k:np.round(v,3).tolist() for k,v in O['depth'].items()},end={k:np.round(v,2).tolist() for k,v in O['end'].items()})));print([(round(o['misfit'],1),round(o['mutual']),{k:round(v,1) for k,v in o['end'].items()},np.round(o['d27'],3).tolist()) for o in O['others']])
    json.dump(O,open('future.json','w'),indent=1,default=float)
