"""resonance radius of the wave families from the phase advance between the visits (zero intercept), with bootstrap errors"""
import sys; sys.path.insert(0,'work/wC'); from wf import *
F={v:pickle.load(open(W+'fine_v%d.pkl'%v,'rb')) for v in (1,2)}; dt=2460955.765057-2460708.5680738916
INF={'gamma':1.4,'epsilon':4.,'eta':1.2,'alpha':1.1}
def get(v,i,k,m): f=F[v]; n=len(f['r']); q=np.flatnonzero((f['r']==i)&(f['k']==k)&(f['m']==m)); return None if not len(q) else (f['u'][q[0]]-1j*f['u'][n+q[0]],f['e'][q[0]]*INF.get(RN[i],1))
rng=np.random.default_rng(1)
for ring,k,lo,hi in (('gamma',-1,4,50),('gamma',-1,4,25),('gamma',1,0,50),('gamma',1,1,25),('gamma',-2,4,40),('gamma',0,3,30),('5',-1,6,20),('5',0,4,14),('6',0,5,20),('eta',0,3,30),('delta',-1,2,23),('epsilon',-1,10,30)):
    i=RN.index(ring); L=[]
    for m in range(lo,hi+1):
        a,b=get(1,i,k,m),get(2,i,k,m)
        if a is None or b is None or m+k<=0: continue
        s1,s2=abs(a[0])/a[1],abs(b[0])/b[1]
        if min(s1,s2)<2: continue
        res=np.angle(np.conj(b[0]/a[0])*np.exp(-1j*np.radians((m*ND[i]+k*KP[i])*dt)))     # p2-p1-w dt (rad)
        L.append((m+k,res,1/(1/s1**2+1/s2**2+.35**2)))
    j,res,w=np.array(L).T; x=np.arange(-.16,.16,.0004)*dt      # deg of n dt
    def best(sel): Z=(w[sel][:,None]*np.cos(res[sel][:,None]-np.radians(np.outer(j[sel],x)))).sum(0)/w[sel].sum(); q=np.argmax(Z); return x[q],Z[q]
    x0,c0=best(np.arange(len(j))); bs=np.array([best(rng.integers(0,len(j),len(j)))[0] for _ in range(200)]); f=-1/dt/ND[i]/1.5*RA[i]; med=np.median(bs); sd=1.4826*np.median(np.abs(bs-med)); perm=np.array([ (lambda rr:np.max((w[:,None]*np.cos(rr[:,None]-np.radians(np.outer(j,x)))).sum(0))/w.sum())(rng.uniform(-np.pi,np.pi,len(j))) for _ in range(500)])
    print('%8s k=%+d m %d-%d: %d waves, resonance radius - ring centre = %+.2f +- %.2f km, coherence %.2f (random phases give up to %.2f; chance %.4f)'%(ring,k,lo,hi,len(j),x0*f,abs(sd*f),c0,np.percentile(perm,99),np.mean(perm>=c0)))
