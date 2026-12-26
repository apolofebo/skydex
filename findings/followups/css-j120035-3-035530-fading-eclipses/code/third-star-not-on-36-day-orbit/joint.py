"""Do Gaia's velocities show the outer orbit that Gaia's positions ask for? Every orbit from the positions predicts the velocity swing of the pair (dark third star), up to one sign."""
import numpy as np,json,sys
from data import transits,v,pair,nu,kep
from multiprocessing import Pool
D=transits();t,psi,pf,y,er=D.T;S,C=np.sin(psi),np.cos(psi);YR=365.25;B=np.stack([S,C,t/YR*S,t/YR*C,pf],1)
R=v[v.valid];tr=R.m.values-57936.375;vr,ve=R.v.values,R.e.values;I=np.c_[np.ones(len(R)),pair(R.m.values)];SJ=np.array([0,3,6,10,15,20.])   # extra velocity scatter, km/s
def rvlike(v_,O):
    """log likelihood of velocities after removing O (km/s; rows = cases), mean and swing of the pair free (K 62 +- 15), averaged over the extra scatter"""
    L=[]
    for s in SJ:
        w=1/np.hypot(ve,s);A=np.r_[I*w[:,None],[[0,1/15.]]];Q=np.linalg.qr(A)[0];z=np.c_[(v_-O)*w,np.full(len(O),62/15.)];c=(z**2).sum(1)-((z@Q)**2).sum(1);L.append(-.5*c+np.log(w).sum())
    L=np.array(L);m=L.max(0);return m+np.log(np.exp(L-m).mean(0))
def orbits(P,n,rng,jit,emax=.6,draws=4):
    """random shapes at period P: weights from the positions, and the velocity curve of each"""
    e=rng.uniform(0,emax,n);ph=rng.random(n);w=1/np.hypot(er,jit);E=kep(2*np.pi*(t[None]/P-ph[:,None]),e[:,None]);X=np.cos(E)-e[:,None];Y=np.sqrt(1-e*e)[:,None]*np.sin(E)
    M=np.concatenate([np.broadcast_to(B,(n,*B.shape)),np.stack([X*C,X*S,Y*C,Y*S],-1)],-1)*w[:,None];N=np.einsum('kni,knj->kij',M,M);b=np.einsum('kni,n->ki',M,y*w);q=np.linalg.solve(N,b[...,None])[...,0];c=((y*w)**2).sum()-(q*b).sum(1);ld=-.5*np.linalg.slogdet(N)[1]+np.log(w).sum()
    Lc=np.linalg.cholesky(np.linalg.inv(N));T=q[:,None]+np.einsum('kij,kdj->kdi',Lc,rng.normal(size=(n,draws,9)));pl=T[...,4];A_,B_,F,G=np.moveaxis(T[...,5:],-1,0)
    u=(A_**2+B_**2+F**2+G**2)/2;vv=A_*G-B_*F;a=np.sqrt(u+np.sqrt(np.maximum(u*u-vv*vv,0)));ci=np.clip(vv/a**2,-1,1);si=np.sqrt(1-ci**2);om=.5*(np.arctan2(B_-F,A_+G)+np.arctan2(-B_-F,A_-G))   # argument of periastron, up to 180 deg
    K=2*np.pi*a/pl*si/(P/YR)*4.740470/np.sqrt(1-e*e)[:,None];f=nu(2*np.pi*(tr[None]/P-ph[:,None]),e[:,None])[:,None];o=K[...,None]*(np.cos(f+om[...,None])+(e[:,None]*np.cos(om))[...,None])
    return -.5*c+ld,o,K,a/pl,ci,e
def window(a):
    lo,hi,n,seed,shuf=a;rng=np.random.default_rng(seed);tot=[];tv=[];Ks=[];wt=[]
    vs=[vr]+[rng.permutation(vr-I@KQ(vr))+I@KQ(vr) for _ in range(shuf)]
    LW=[];LR=[];cm=[]
    for P in 1/np.linspace(1/hi,1/lo,n):
        for jit in(.012,.04,.08):
            l,o,K,ap,ci,e=orbits(P,250,rng,jit);oo=np.concatenate([o,-o],1).reshape(-1,len(vr));LW.append(np.repeat(l,8));Ks.append(np.concatenate([K,K],1).ravel());LR.append(np.stack([rvlike(x,oo) for x in vs]))
    LW=np.concatenate(LW);LR=np.concatenate(LR,1);Ks=np.concatenate(Ks);w=np.exp(LW-LW.max());w/=w.sum();r0=np.array([rvlike(x,np.zeros((1,len(vr))))[0] for x in vs]);bf=[float(np.log(w@np.exp(LR[i]-r0[i]))) for i in range(len(vs))];j=(LR[0]+LW).argmax();z=w*np.exp(LR[0]-LR[0].max());z/=z.sum()
    q=lambda x,w:np.interp([.16,.5,.84],np.cumsum(w[x.argsort()]),np.sort(x)).round(1).tolist()
    return dict(lo=lo,hi=hi,pos_evidence=float(LW.max()+np.log(np.exp(LW-LW.max()).mean())),K=q(Ks,w),K_after=q(Ks,z),lnB=bf[0],best_gain=float(LR[0].max()-r0[0]),shuffled=bf[1:])
def KQ(v_):w=1/np.hypot(ve,6);return np.linalg.lstsq(I*w[:,None],v_*w,rcond=None)[0]
W=[(34.8,37.2),(63.5,68.5),(150,168)]
if __name__=='__main__':
    print('no outer orbit: ln like',rvlike(vr,np.zeros((1,len(vr)))));J=[(lo,hi,16,i,200) for i,(lo,hi) in enumerate(W)]
    with Pool(3) as p:O=p.map(window,J)
    for r in O:s=np.array(r['shuffled']);print('%.0f-%.0f d'%(r['lo'],r['hi']),'predicted swing',r['K'],'after',r['K_after'],'ln B from velocities %.2f best %.2f'%(r['lnB'],r['best_gain']),'positions %.1f'%r['pos_evidence'],'shuffled: median %.2f 95%% %.2f, share above %.3f'%(np.median(s),np.quantile(s,.95),np.mean(s>=r['lnB'])),flush=True)
    json.dump(O,open('joint.json','w'))
