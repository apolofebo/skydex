import numpy as np
tn,tw=np.polynomial.legendre.leggauss(24)
def loss(z,k,u1,u2=.2):
    """light hidden from a disc of radius 1 by a dark disc of radius k at distance z; nodes follow the hidden region"""
    z=np.abs(z);lo=np.clip(np.abs(z-k),0,1);hi=np.clip(z+k,0,1);F=lambda r:(lambda m:np.pi*((1-u1-u2)*r*r+(u1+2*u2)*2/3*(1-m**3)-u2/2*(1-m**4)))(np.sqrt(np.clip(1-r*r,0,1)))
    c0=np.where(k>z,F(np.minimum(np.maximum(k-z,0),1)),0);h=((hi-lo)/2)[:,None];th=tn*np.pi/2;r=((hi+lo)/2)[:,None]+h*np.sin(th);c=(r*r+(z*z)[:,None]-k*k)/(2*r*np.maximum(z,1e-9)[:,None]);a=np.arccos(np.clip(c,-1,1));m=np.sqrt(np.clip(1-r*r,0,1))
    return (c0+np.where(hi>lo,(2*a*r*(1-u1*(1-m)-u2*(1-m)**2)*h*np.cos(th)*np.pi/2*tw).sum(1),0))/(np.pi*(1-u1/3-u2/6))
