import numpy as np, functools
from scipy.special import ive
from data import *; from theory import modes,DN,DKn
D=load(); T5=np.array([EP[0],EP[1],EP[2],EP[3],EP[5]])-EP[2]; lI=lambda x: np.log(ive(0,x))+x
S1=-DN
LU=np.linspace(np.log(1e-3),np.log(3e3),400)
@functools.lru_cache(None)
def htab(prof='uni',N=120,mode=0):
    # k=-1 convention: eigen = -S1*j*W*h ; lowest state (outer). u=Sigma/(W^2 j); for asymmetric profile use flipped
    o=[]
    for lu in LU: x,e,v,r=modes(1001,-1,np.exp(lu)*1000,1.,N=N,prof=prof); o.append(e[mode]/(1001*DN-DKn))
    return np.array(o)
def h(u,prof='uni',mode=0): return np.interp(np.log(u),LU,htab(prof,120,mode))
def arr(keys): return np.array([q[0] for q in keys]),np.array([q[1] for q in keys])
def law(keys,Sig,W=3.38,x0=0.,prof='uni'):
    m,k=arr(keys); j=m+k; return S1*j*(k*W*h(Sig/(W*W*np.maximum(j,.5)),prof)-x0)
def keys_(m0=1,m1=50,ks=(-1,1)): return [q for q in sorted(D) if m0<=q[0]<=m1 and q[1] in ks and q not in((6,-1),(1,-1))]
def phases(keys,DD=None,infl=INF):
    """merged 5 dates; P phase, s0 measurement sigma (rad)"""
    DD=DD or D; m,k=arr(keys); w0=m*N0+k*K0; P=np.zeros((len(keys),5));s=np.full((len(keys),5),9.)
    for i,q in enumerate(keys):
        z=DD[q][:,0];e=DD[q][:,1].real*infl/INF
        a=z[3]*0 if z[3]!=z[3] else z[3]; w3,w4=1/e[3]**2,1/e[4]**2; zz=(w3*z[3]+w4*z[4])/(w3+w4); ee=(w3+w4)**-.5
        for c,(x,y) in enumerate(((z[0],e[0]),(z[1],e[1]),(z[2],e[2]),(zz,ee),(z[5],e[5]))): P[i,c]=np.angle(x); s[i,c]=y/abs(x)
    P=(P-np.radians(np.multiply.outer(w0,T5)%360)); return P,s
def conc(s,floor):
    t=np.hypot(s,np.radians(floor)); return np.where(t<.8,1/t**2,2*np.exp(-np.minimum(t,5)**2/2)/(1-np.exp(-np.minimum(t,5)**2)*0))
def ll(P,K,dw,out=.1,per=False,use=slice(None)):
    P=P[:,use];K=K[:,use]; R=np.abs((K*np.exp(1j*(P-np.radians(np.multiply.outer(dw,T5[use]))))).sum(-1)); L=lI(R)-lI(K).sum(1)
    if out: L=np.log((1-out)*np.exp(np.clip(L,-600,600))+out)
    return L if per else L.sum()
SG=np.exp(np.arange(np.log(10),np.log(400),.02))
