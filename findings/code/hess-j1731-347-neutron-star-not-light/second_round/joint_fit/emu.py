# emu.py: emulator of the image chi-square and of the loss curves from Psi(v): PCA of ln Psi at 16 v, cubic polynomial in the leading components
from dust import *
from itertools import combinations_with_replacement as CW
def terms(Z,deg):
    # all monomials up to degree deg; built from the lower degree (fast)
    n=Z.shape[1]; o=[np.ones((len(Z),1)),Z]; prev=[Z[:,i:i+1] for i in range(n)]   # prev[i]: monomials whose smallest index is i
    for d in range(2,deg+1):
        prev=[Z[:,i:i+1]*np.concatenate(prev[i:],1) for i in range(n)]; o+=prev
    return np.concatenate(o[:deg+1] if deg<2 else o,1)
class Poly:
    """y(q) = polynomial in PCs of ln Psi"""
    def __init__(s,P,y,npc=7,deg=3,w=None,lam=1e-3,log=True):
        s.log=log; L=np.log(np.maximum(P,1e-4)) if log else P; w=np.ones(len(L)) if w is None else w; s.mu=np.average(L,axis=0,weights=w); U,S,V=np.linalg.svd((L-s.mu)*np.sqrt(w)[:,None],full_matrices=False)
        s.V=V[:npc].T; s.sd=np.sqrt(np.average(((L-s.mu)@s.V)**2,axis=0,weights=w)); s.deg=deg; X=terms(s.z(P),deg); W=np.sqrt(w)[:,None]; y=np.asarray(y).reshape(len(P),-1)
        s.c=np.linalg.solve((X*W).T@(X*W)+lam*np.eye(X.shape[1]),(X*W).T@(y*W))
    def z(s,P): return ((np.log(np.maximum(P,1e-4)) if s.log else P)-s.mu)@s.V/s.sd
    def __call__(s,P): return terms(np.clip(s.z(P),-9,9),s.deg)@s.c
LO=np.array([1.40,-2.,-4,-4,-4,-4,.85,0,.20]); HI=np.array([4.0,1.5,4,4,4,4,.985,.8,.35]); XSC=3.5
def lnprior(q):
    q=np.atleast_2d(q); ok=((q>=LO)&(q<=HI)).all(1); return np.where(ok,-.5*(q[:,1]/.35)**2-.5*(q[:,2:6]**2).sum(1),-np.inf)
