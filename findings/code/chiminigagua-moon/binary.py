import numpy as np,pandas as pd
from scipy.optimize import least_squares
AU=149597870.7;MAS=206264806.2471
h=pd.read_csv('view48.csv')
a=pd.read_csv('template.csv')
def unit(v):return v/np.linalg.norm(v,axis=1)[:,None]
def frame(v):
 z=unit(v);x=unit(np.cross([0,0,1.],z));return np.stack([x,np.cross(z,x),z],1)
v=h[['x','y','z']].values
d=np.linalg.norm(v,axis=1);M=frame(v);base=M[0]
G=M[:,:2]@base.T
t=a.mjd.values-d*.00577551833
epoch=t[0]
def orbit(w, dates=t, rot=G, dist=d):
    per, a, theta, cosi, lam = w[:5]
    k, h = w[5:] if len(w) > 5 else [0.0, 0.0]
    l = lam + 2 * np.pi * (dates - epoch) / per
    b = 1 / (1 + np.sqrt(1 - h * h - k * k))
    F = l.copy()
    for _ in range(6):
        F -= (F + h * np.cos(F) - k * np.sin(F) - l) / (
            1 - h * np.sin(F) - k * np.cos(F)
        )
    x = (1 - b * h * h) * np.cos(F) + b * k * h * np.sin(F) - k
    y = (1 - b * k * k) * np.sin(F) + b * k * h * np.cos(F) - h
    P = np.array([np.cos(theta), np.sin(theta), 0])
    Q = np.array(
        [-np.sin(theta) * cosi, np.cos(theta) * cosi, np.sqrt(1 - cosi * cosi)]
    )
    pos = a * (x[:, None] * P + y[:, None] * Q)
    return np.einsum("ijk,ik->ij", rot, pos) * MAS / (dist[:, None] * AU)


clear=np.array([0,1,3,6,8,9])
weak=np.array([2,4,7,10])
sigma=np.array([4,9,50,4,50,15,6,50,7,7,50])
obs=a[['east','north']].values
def fit(ini,ind=clear,upper=True,cen=obs,err=sigma):
 def fun(z):
  q=orbit(z)
  w=((q-cen)/err[:,None])[ind].ravel()
  if upper:w=np.r_[w,np.maximum(np.linalg.norm(q[weak],axis=1)-103,0)/10]
  return w
 p=ini[0];delp=.43*p*p/2910
 f=least_squares(fun,ini,bounds=([p-delp,3000,-10,-.6,-20]+[-.52]*(len(ini)-5),[p+delp,28000,10,.6,20]+[.52]*(len(ini)-5)),x_scale='jac',max_nfev=60)
 return np.r_[2*f.cost,f.x]
def mass(a,p):return 4*np.pi**2*(a*1e3)**3/6.67430e-11/(p*86400)**2/1e20
