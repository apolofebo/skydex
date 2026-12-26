"""Eclipsing pair: a hot limb-darkened star and a dark body lit by it. Phase 0 = dark body in front."""
import numpy as np,os
_r=(np.arange(120)+.5)/120
def cover(z,r1,r2,u):   # share of the hot star's light hidden by the dark disc
    z=np.atleast_1d(z)[:,None];r=_r[None]*r1;I=(1-u*(1-np.sqrt(1-_r[None]**2)))*_r[None];c=(z*z+r*r-r2*r2)/np.maximum(2*z*r,1e-9);a=np.arccos(np.clip(c,-1,1))/np.pi;return (I*a).sum(1)/I.sum()
def over(z,a,b):        # share of disc b hidden behind disc a (uniform)
    c1=np.clip((z*z+a*a-b*b)/np.maximum(2*z*a,1e-9),-1,1);c2=np.clip((z*z+b*b-a*a)/np.maximum(2*z*b,1e-9),-1,1);s=a*a*(np.arccos(c1)-c1*np.sqrt(1-c1**2))+b*b*(np.arccos(c2)-c2*np.sqrt(1-c2**2));return s/(np.pi*b*b)
G=np.linspace(0,.5,161)
def curve(r1,r2,inc,A,q,u=.25,alpha=1.25):
    i=np.radians(inc);c=np.cos(2*np.pi*G);z=np.sqrt(np.clip(1-(np.sin(i)*c)**2,0,None));al=np.arccos(np.clip(-np.sin(i)*c,-1,1))   # al: angle star-body-observer
    L=(1+np.cos(al))/2 if os.environ.get("LAW")=="cos" else (np.sin(al)+(np.pi-al)*np.cos(al))/np.pi
    ell=1-alpha*q*r1**3*np.sin(i)**2*np.cos(4*np.pi*G);f=ell*(1-np.where(c>0,cover(z,r1,r2,u),0))+A*L*(1-np.where(c<0,over(z,r1,r2),0));return f
def at(ph,f,width=0.):   # width: exposure (+bin) in cycles
    o=(np.arange(7)-3)/7*width if width else [0];x=0
    for d in o:p=(ph+d)%1;x=x+np.interp(np.minimum(p,1-p),G,f)
    return x/len(o)
eggl=lambda q:.49*q**(2/3)/(.6*q**(2/3)+np.log(1+q**(1/3)))   # Roche lobe of the body with mass ratio q (its mass / other)
