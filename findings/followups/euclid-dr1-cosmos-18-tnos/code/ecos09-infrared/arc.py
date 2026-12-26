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
steps=np.array([.0005,.0005,.00002,.000005,.000005,.00002])
def linearize(z):
 q=np.vstack([z,z+np.diag(steps),z-np.diag(steps)])
 r=residual(q).reshape(13,-1)
 J=((r[1:7]-r[7:])/(2*steps[:,None])).T
 return r[0],J
seed=np.array([.332,.215,49.865,3.839,-.896,.844])
def fit(mask,es=.058,ss=.16,cs=0,ce=0,start=seed):
 idx=np.repeat(mask,2)
 var=np.where(d.site=='273',es**2,ss**2)
 cov=np.diag(var)
 for g in np.unique(np.floor(d.utc)):
  night=(np.floor(d.utc)==g).to_numpy()
  cov+=np.outer(night,night)*(ce if g>60000 else cs)**2
 chol=np.linalg.cholesky(np.kron(cov[np.ix_(mask,mask)],np.eye(2)))
 z=start.copy()
 for _ in range(8):
  r,J=linearize(z)
  B=solve_triangular(chol,J[idx],lower=True)
  b=solve_triangular(chol,r[idx],lower=True)
  dz=np.linalg.lstsq(B,-b,rcond=None)[0]
  if np.max(abs(dz))<1e-7:break
  z+=dz
 return z,r.reshape(-1,2),np.linalg.inv(B.T@B),J,b@b
def formal(z,cov):
 j=((elements(z+np.diag(steps))-elements(z-np.diag(steps)))/(2*steps[:,None])).T
 return np.sqrt(np.diag(j@cov@j.T))
def run():
 c1=d.utc.values<57452
 c2=(d.utc.values>57453)&(d.utc.values<57455)
 eu=d.site.values=='273'
 cases=[('all',~(c1&c2),{}),('omit_Mar04',~c1,{}),('omit_Mar07',~c2,{}),('night_offsets',~(c1&c2),dict(cs=.10,ce=.04)),('survey_weight',~(c1&c2),dict(es=.05)),('soft_subaru',~(c1&c2),dict(ss=.30)),('soft_euclid',~(c1&c2),dict(es=.10)),('early_euclid',d.utc.values<60640,{}),('late_euclid',~eu|(d.utc.values>=60639),{})]
 summary=[];arr=d[['site','id','utc']].copy()
 for name,mask,kwargs in cases:
  z,r,cov,J,chi=fit(mask,**kwargs)
  el=elements(z)[0];std=formal(z,cov)
  arr[name+'_E'],arr[name+'_N']=r.T
  a=np.sqrt(np.mean(norm(r[eu])**2));b=np.sqrt(np.mean(norm(r[~eu])**2))
  held=np.sqrt(np.mean(norm(r[~mask])**2)) if not mask.all() else np.nan
  worst=np.max(norm(r[~mask])) if not mask.all() else np.nan
  summary.append([name,mask.sum(),*z,*el,*std,a,b,held,worst,chi,2*mask.sum()-6])
  print(name,'elements',el.round(5),'sigmas',std.round(5),'rms',np.round([a,b,held,worst,chi],5),flush=True)
  if name=='all':
   pd.DataFrame(cov).to_csv('covariance.csv',index=False)
   x,v=state(z)
   pd.DataFrame([[t0,*x[0],*v[0]]],columns='mjd_tdb x y z vx vy vz'.split()).to_csv('state.csv',index=False)
 pd.DataFrame(summary,columns='fit count east north range vE vN vR a e q i r err_a err_e err_q err_i err_r euclid_rms subaru_rms held_rms held_max chi2 dof'.split()).to_csv('fits.csv',index=False)
 arr.to_csv('resid.csv',index=False)
if __name__=='__main__':run()
