"""Orbit projection and bounded circular alias scan. Wavelength or brightness unused."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.signal import find_peaks
ROOT=Path(__file__).resolve().parent
VIEWS=pd.read_csv(ROOT/'view48.csv')
V=VIEWS[['x','y','z']].to_numpy()
S=np.loadtxt(ROOT/'sun.csv',delimiter=',')
DIST=np.linalg.norm(V,axis=1)
AU=149597870.7
MAS=206264806.2471
DELAY=DIST*.00577551833
EPOCH=58133.07973460375-DELAY[0]
EVENT=61019.15350137126
def unit(v):
    return v/np.linalg.norm(v,axis=1)[:,None]
def frame(v):
    z=unit(v)
    x=unit(np.cross([0.,0.,1.],z))
    return np.stack([x,np.cross(z,x),z],axis=1)
FR=frame(V)
ROT=FR@FR[0].T
SOLAR=frame(S)@FR[0].T

def xyz(w,dt):
    per,axis,theta,c,lam=w[:5]
    k,h=w[5:] if len(w)>5 else (0.,0.)
    l=lam+2*np.pi*dt/per
    b=1/(1+np.sqrt(1-h*h-k*k))
    F=l.copy()
    if len(w)>5:
        for _ in range(7):
            F-=(F+h*np.cos(F)-k*np.sin(F)-l)/(1-h*np.sin(F)-k*np.cos(F))
    x=(1-b*h*h)*np.cos(F)+b*k*h*np.sin(F)-k
    y=(1-b*k*k)*np.sin(F)+b*k*h*np.cos(F)-h
    P=np.array([np.cos(theta),np.sin(theta),0])
    Q=np.array([-np.sin(theta)*c,np.cos(theta)*c,np.sqrt(1-c*c)])
    return axis*(x[:,None]*P+y[:,None]*Q)

def geometry(w,idx,mjd):
    p=xyz(w,np.asarray(mjd)-DELAY[idx]-EPOCH)
    return (np.einsum('ijk,ik->ij',ROT[idx],p),
            np.einsum('ijk,ik->ij',SOLAR[idx],p))

def mass(w):
    return 4*np.pi**2*(w[1]*1.e3)**3/6.67430e-11/(w[0]*86400)**2/1.e20

def ratios(w):
    p,q=geometry(w,[7],np.array([EVENT]))
    return [mass(w),np.linalg.norm(p[0,:2]),p[0,2],np.linalg.norm(q[0,:2]),q[0,2]]

class Orbit:
    def __init__(self,table):
        idx=VIEWS.visit.tolist()
        self.tab=table
        self.i=i=np.array([idx.index(v) for v in table.visit])
        self.dt=table.mjd.to_numpy()-DELAY[i]-EPOCH
        self.scale=MAS/(DIST[i,None]*AU)
        self.rot=ROT[i,:2]
        self.pos=table[['E','N']].to_numpy()
        self.err=table.sigma.to_numpy()[:,None]
    def predict(self,w):
        return np.einsum('ijk,ik->ij',self.rot,xyz(w,self.dt))*self.scale
    def resid(self,w):
        return ((self.predict(w)-self.pos)/self.err).ravel()
    def fit(self,w,ecc=False):
        n=2*int(ecc)
        if ecc and len(w)==5:
            w=np.r_[w,0.,0.]
        p=w[0]
        delta=.43*p*p/2910
        bounds=([p-delta,3000,-10,-.6,-20]+[-.35]*n,[p+delta,28000,10,.6,20]+[.35]*n)
        return least_squares(self.resid,w,bounds=bounds,x_scale='jac',max_nfev=100)
    def scan(self,top=100):
        # Projection axis follows the long axis of the observed offsets.
        u=np.linalg.svd(self.pos,full_matrices=False)[2][0]
        if u[0]<0:
            u=-u
        y=(self.pos@u)/self.err[:,0]
        freq=np.arange(1/40,1/1.8,.000003)
        parts=[]
        for f in np.array_split(freq,50):
            l=2*np.pi*f[:,None]*self.dt
            A=np.stack([np.cos(l),np.sin(l)],axis=2)*(self.scale/self.err)[None,:,:]
            c=np.linalg.pinv(A)@y
            chi2=np.sum(((A@c[:,:,None])[:,:,0]-y)**2,axis=1)
            parts.append(np.c_[chi2,1/f,c])
        grid=np.vstack(parts)
        minima=grid[find_peaks(-grid[:,0])[0]]
        seeds=[]
        for _,p,X,Y in minima[minima[:,0].argsort()[:top]]:
            for sign in [0,np.pi]:
                seeds.append(np.array([p,np.clip(np.hypot(X,Y),3200,26000),
                     np.arctan2(u[1],u[0])+sign,0.,np.arctan2(-Y,X)+sign]))
        return seeds
    def solve(self,seeds,ecc=False):
        records=[]
        for i,w in enumerate(seeds):
            f=self.fit(w,ecc)
            z=f.x
            h,k=z[5:] if len(z)>5 else (0.,0.)
            records.append([i,f.success,2*f.cost,*z[:5],h,k,np.hypot(h,k),*ratios(z)])
        names='seed ok score period_day axis_km angle cos_i phase k h ecc mass_1e20kg Dec10_km los_km sun_km sun_los_km'.split()
        return pd.DataFrame(records,columns=names).sort_values('score').reset_index(drop=True)
