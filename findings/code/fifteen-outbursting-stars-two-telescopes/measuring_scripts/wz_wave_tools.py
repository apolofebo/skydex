import numpy as np
from scipy.interpolate import LSQUnivariateSpline
GOOD=0b1010111111
def load(fn,rmsmax=None):
    z=np.load(fn); q=(z["q"]&GOOD)==0; return {k:z[k] for k in z.files},q
def spl(t,f,w,dk,edge=None):
    # smooth curve: cubic spline, knots every dk days, robust; gaps respected
    k=np.arange(t[0]+dk,t[-1]-dk*.6,dk); k=np.array([a for a in k if ((t>a-dk/2)&(t<a+dk/2)).sum()>4]); W=w.copy()
    for _ in range(4):
        while True:
            try: s=LSQUnivariateSpline(t,f,k,W,k=3); break
            except Exception:
                n=[((t>=a)&(t<b)).sum() for a,b in zip(np.r_[t[0]-1,k],np.r_[k,t[-1]+1])]; j=int(np.argmin(n)); k=np.delete(k,min(j,len(k)-1))
        r=(f-s(t))*w; sg=1.4826*np.median(abs(r-np.median(r))); W=w*(abs(r)<4.5*sg)
    return s(t),W>0
def gls(t,y,w,fr,nh=1,poly=1):
    # power = fraction of weighted variance explained by nh harmonics beyond a polynomial of degree poly
    tt=t-t.mean(); P=np.vander(tt/np.ptp(tt),poly+1)*w[:,None]; Q,_=np.linalg.qr(P); Y=y*w; Y=Y-Q @ (Q.T @ Y); S0=Y @ Y; out=np.zeros(len(fr))
    for i,f in enumerate(fr):
        A=[]; 
        for h in range(1,nh+1): A+= [np.cos(2*np.pi*f*h*tt),np.sin(2*np.pi*f*h*tt)]
        A=np.array(A).T*w[:,None]; A=A-Q @ (Q.T @ A); q,r=np.linalg.qr(A); c=q.T @ Y; out[i]=c @ c/S0
    return out
def harm(t,y,w,f,nh,t0,poly=1):
    tt=t-t0; A=[np.ones_like(tt)]+[tt**k for k in range(1,poly+1)]
    for h in range(1,nh+1): A+=[np.cos(2*np.pi*f*h*tt),np.sin(2*np.pi*f*h*tt)]
    A=np.array(A).T; c,*_=np.linalg.lstsq(A*w[:,None],y*w,rcond=None); r=(y-A @ c)*w; s2=(r @ r)/(len(t)-A.shape[1]); C=np.linalg.inv((A*w[:,None]).T @ (A*w[:,None]))*s2
    i=poly+1; amp=[np.hypot(c[i+2*h],c[i+2*h+1]) for h in range(nh)]; e=[np.sqrt((C[i+2*h,i+2*h]+C[i+2*h+1,i+2*h+1])/2) for h in range(nh)]; ph=[(np.arctan2(c[i+2*h+1],c[i+2*h])/2/np.pi/(h+1))%(1/(h+1)) for h in range(nh)]
    return np.array(amp),np.array(e),np.array(ph),r @ r,c
