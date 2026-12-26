"""N-body replay of ECOS09 and H364715. Work from the supplied tables."""
import numpy as np,pandas as pd
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
from scipy.linalg import solve_triangular
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
d=pd.read_csv('positions.csv')
tab=pd.read_csv('planets.csv')
planet=CubicSpline(tab.t,tab.iloc[:,1:].values.reshape(-1,9,3))
gm=np.array([.00029591220828559115,4.9125001948893e-11,7.2434523326441e-10,8.9970113901999e-10,9.5495486955508e-11,2.825345842083778e-7,8.459715185680659e-8,1.292024916781969e-8,1.524358900784276e-8])
c=173.144632674;sec=206264.80624709636;scale=149597870.7/86400
def norm(x):return np.linalg.norm(x,axis=-1)
def unit(x):return x/norm(x)[...,None]
def basis(ra,dec):
 a,b=np.deg2rad(ra),np.deg2rad(dec);C,S=np.cos,np.sin
 return np.stack([np.stack(k,axis=-1) for k in [[-S(a),C(a),0*a],[-C(a)*S(b),-S(a)*S(b),C(b)],[C(a)*C(b),S(a)*C(b),S(b)]]],axis=-2)
axes=basis(d.ra.values,d.dec.values)
e=d[d.site=='273']
t0=np.median(e.tdb)-49.865/c
A=basis(e.ra.mean(),e.dec.mean())
obs=d[['x','y','z']].values
o=obs[(d.tdb-np.median(e.tdb)).abs().idxmin()]
def state(z):
 z=np.atleast_2d(z)
 x=o+z[:,2,None]*unit(A[2]+z[:,:2]@A[:2]/sec)
 v=z[:,3:]@A/scale
 return x,v
def elements(z):
 x,v=state(z);r=norm(x);h=np.cross(x,v);mu=gm.sum()
 a=1/(2/r-norm(v)**2/mu);ecc=norm(np.cross(v,h)/mu-unit(x))
 obl=np.deg2rad(84381.448/3600)
 i=np.rad2deg(np.arccos(unit(h)@[0,-np.sin(obl),np.cos(obl)]))
 return np.column_stack([a,ecc,a*(1-ecc),i,r])
def motion(t,y):
 r,v=y.reshape(2,-1,3)
 u=planet(t)[None,:,:]-r[:,None,:]
 a=(u*(gm/norm(u)**3)[...,None]).sum(axis=1)
 return np.r_[v.ravel(),a.ravel()]
def residual(z):
 x,v=state(z);y0=np.r_[x.ravel(),v.ravel()]
 out=np.empty((len(x),len(d),2))
 for end in (57450.,60643.):
  take=(d.tdb.values-t0)*(end-t0)>0
  s=solve_ivp(motion,(t0,end),y0,method='DOP853',rtol=4e-12,atol=3e-15,dense_output=True,max_step=92.)
  if not s.success:raise ValueError(s.message)
  t=d.tdb.to_numpy()[take];u=obs[take]
  dt=t-50/c
  for _ in range(4):
   # For iterations with different times per clone, interpolate a common midpoint
   # and apply the small differential light-time offset linearly.
   tau=dt if dt.ndim==1 else dt.mean(axis=0)
   r,v=s.sol(tau).reshape(2,-1,3,len(t)).transpose(0,1,3,2)
   delta=r+v*(dt-tau)[...,None]-u
   dt=t-norm(delta)/c
  out[:,take,:]=np.einsum('nij,knj->kni',axes[take,:2],unit(delta))*sec
 return out
