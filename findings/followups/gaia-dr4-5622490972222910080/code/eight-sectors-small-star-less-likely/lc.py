"""Transit times, depths, shape and search for a second eclipse in the TESS cutouts."""
import numpy as np,json
from tesspix import detrend
P0,T0=6.32655,1519.4700;S=[8,62,89,109,110,111]
def load(k='psf',S=S):
    o=[]
    for s in S:
        z=np.load(f's{s}.npz');o.append((s,z['t'],z[k],z['bg']))
    return o
def clean(raw,P,T,win=1.2,half=.13,extra=None):
    """trend fitted with the transits (and an optional second window) left out; outliers cut only outside those windows"""
    out=[]
    for s,t,f,bg in raw:
        ph=(t-T+P/2)%P-P/2;m=abs(ph)<half
        if extra is not None:m|=abs((t-T-extra+P/2)%P-P/2)<half
        t2,f2,sd=detrend(t,f,bg,m,win=win,clip=20);k=(abs(f2-1)<4*sd)|(abs((t2-T+P/2)%P-P/2)<half)&(abs(f2-.994)<.006+4*sd)
        out.append((s,t2[k],f2[k],sd))
    return out
_r=(np.arange(200)+.5)/200
def flux(z,k,u=(.22,.30)):
    z=np.atleast_1d(abs(z))[:,None];r=_r[None];mu=np.sqrt(1-r**2);I=(1-u[0]*(1-mu)-u[1]*(1-mu)**2)*r
    c=(z*z+r*r-k*k)/np.maximum(2*z*r,1e-9);a=np.arccos(np.clip(c,-1,1))/np.pi;return 1-(I*a).sum(1)/I.sum()
_g=np.linspace(0,.2,161);_c=[None,None]
def model(t,P,T,k,ar,b,ex,u=(.22,.30)):
    key=(P,k,ar,b,u)
    if _c[0]!=key:w=2*np.pi*_g/P;_c[1]=flux(ar*np.sqrt(np.sin(w)**2+(b/ar*np.cos(w))**2),k,u);_c[0]=key
    x=(t-T+P/2)%P-P/2;o=np.linspace(-.5,.5,9)*ex/86400 if ex>300 else [0]
    return sum(np.interp(abs(x+d),_g,_c[1],right=1) for d in o)/len(o)
