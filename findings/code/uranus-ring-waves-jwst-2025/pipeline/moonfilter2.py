"""moonfilter with known waves masked, false-alarm level from random phases, and the size limit against orbital radius. usage: moonfilter2.py real | rand seed"""
import sys; sys.path.insert(0,'work/wC'); from moonfilter import *
MASK=[('delta',2,-1),('delta',23,-1),('delta',44,-1),('delta',19,1),('delta',40,1),('delta',1,1),('delta',2,1),('epsilon',24,1),('epsilon',14,-1),('epsilon',12,1),('epsilon',26,-1),('epsilon',1,1),('epsilon',2,1),('epsilon',3,-1),('eta',3,-1),('gamma',6,-1),('gamma',3,-1),('gamma',1,1),('gamma',2,1)]
Z={};S={}
for v in (1,2):
    Z[v],S[v]=clean(load(v),F[v]['I0'])
    for q in MASK: S[v].pop(q,None)
    for q in [q for q in S[v] if q[0] in('6','5','4') and q[1]<5]: S[v].pop(q)
lam=np.arange(0,360,1.); E={m:np.exp(1j*np.radians(m*lam)) for m in range(0,62)}; grid=np.arange(560,1480,.005)
RAD=np.radians(1)
def scan(Z):
    out=np.zeros((len(grid),4))
    for q,ns in enumerate(grid):
        num=0.;den=0.
        for r,m,k,a in model(ns,S[1]):
            for v in (1,2):
                s=S[v].get((r,m,k))
                if s is None: continue
                c=Z[v][r,m,k]*(np.exp(1j*RAD*((m*ns*dt)%360)) if v==2 else 1.); num=num+(a/s**2)*(c.real*E[m].real-c.imag*E[m].imag); den+=a*a/s**2
        if den>0: sn=num/np.sqrt(den); o=np.argmax(sn); out[q]=(sn[o],num[o]/den,lam[o],den)
    return out
if __name__=='__main__':
    if sys.argv[1]=='real':
        B=scan(Z); np.save(W+'mf_real.npy',np.c_[grid,B]); o=np.argsort(-B[:,0]); seen=[]
        for q in o:
            if any(abs(grid[q]-x)<1.0 for x in seen): continue
            seen.append(grid[q]); ns=grid[q]; mu=B[q,1]/47000.**2; L=sorted(model(ns,S[1]),key=lambda t:-abs(t[3])/S[1][t[0],t[1],t[2]])[:4]; print('%9.3f  S/N %.1f  R %.1f km  lon %.0f  '%(ns,B[q,0],(max(mu,1e-20)/4.825e-14)**(1/3.),B[q,2]),', '.join('%s %d%s V1 %.3f%% (%.1f s) V2 %.3f%% (%.1f s)'%(r,m,'-+'[int(k>0)],abs(Z[1][r,m,k]),abs(Z[1][r,m,k])/S[1][r,m,k],abs(Z[2][r,m,k]),abs(Z[2][r,m,k])/S[2][r,m,k]) for r,m,k,a in L))
            if len(seen)>=14: break
    else:
        rng=np.random.default_rng(int(sys.argv[2])); X={v:{q:z*np.exp(1j*rng.uniform(0,2*np.pi)) for q,z in Z[v].items()} for v in (1,2)}; B=scan(X); np.save(W+'mf_rand%s.npy'%sys.argv[2],B[:,0]); print('random phases seed',sys.argv[2],'max S/N %.1f; count of separate peaks above 6: %d'%(B[:,0].max(),len(set(np.round(grid[B[:,0]>6]).astype(int)))))
