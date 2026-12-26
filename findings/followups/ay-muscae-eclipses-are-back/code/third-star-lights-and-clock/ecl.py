"""Light lost when one round star covers another (linear limb darkening)."""
import numpy as np
X,W=np.polynomial.legendre.leggauss(24)
def lost(d,R1,R2,u):   # part of the light of star 1 hidden behind star 2 at distance d
    d=np.atleast_1d(np.asarray(d,float));lo=np.clip(d-R2,0,R1);h=(R1-lo)/2;y=(X[None,:]+1)/2;q=1-(1-y)**2;r=lo[:,None]+2*h[:,None]*q;j=2*h[:,None]*(1-y)*W[None,:]
    with np.errstate(all='ignore'):a=np.arccos(np.clip((r**2+d[:,None]**2-R2**2)/(2*r*d[:,None]+1e-15),-1,1))
    I=1-u*(1-np.sqrt(np.clip(1-(r/R1)**2,0,1)));return np.where(d<R1+R2,(j*2*r*a*I).sum(1),0)/(np.pi*R1**2*(1-u/3))
def dim(ph,ci,rho,k,s,u=.25):   # ph in orbits from eclipse 1; rho=(R1+R2)/a; k=R2/R1; s=surface brightness of star 2 / star 1; star 1 is hidden at phase 0
    R1=rho/(1+k);R2=k*R1;d=np.sqrt(np.clip(1-(1-ci**2)*np.cos(2*np.pi*ph)**2,0,None));f=1/(1+s*k*k);c=np.cos(2*np.pi*ph)>0
    return np.where(c,f*lost(d,R1,R2,u),(1-f)*lost(d,R2,R1,u))
