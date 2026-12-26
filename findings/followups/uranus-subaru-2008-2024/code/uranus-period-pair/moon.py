from geom import *
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
gmu=5794556.4*86400**2/au**3
tgrid=np.arange(52700.,62200.,3.)
def ep(i,t):return eph[0,i].compute(t+2400000.5).T/au
u=CubicSpline(tgrid,ep(7,tgrid))
forcing=CubicSpline(tgrid,np.stack([ep(k,tgrid) for k in [10,5,6,8]],axis=1)-u(tgrid)[:,None,:])
mu=np.array([gm,2.8253458408339e-7,8.459706073245e-8,1.524357347885e-8])
def acc(t,s):
 p=forcing(t);x=s[:3];r=p-x
 return np.r_[s[3:],-gmu*x/norm(x)**3+mu@(r/norm(r)[:,None]**3-p/norm(p)[:,None]**3)]
def propagate(t0,x0,t):
 y=np.tile(x0,(len(t),1))
 for sign in [-1,1]:
  keep=sign*(t-t0)>0
  if keep.any():
   sol=solve_ivp(acc,(t0,t0+sign*max(sign*(t-t0))),x0,method='DOP853',atol=1e-14,rtol=1e-11,dense_output=True)
   y[keep]=sol.sol(t[keep]).T
 return y
def obs(d):
 t,o,_,_=sky(d.mjd_utc.to_numpy(),d.station)
 q,e,n=axes(d.ra_deg.values,d.dec_deg.values)
 te=t.copy()
 for i in range(3):
  te=t-norm(u(te)-o)/173.1446327
 def residual(t0,x0):
  y=propagate(t0,x0,te)
  dt=t-te-norm(u(te)+y[:,:3]-o)/173.1446327
  z=unit(u(te+dt)+y[:,:3]+dt[:,None]*y[:,3:]-o)-q
  return np.c_[(z*e).sum(1),(z*n).sum(1)]*sec
 return residual
cat=pd.read_csv('sources/catalog.csv')
data=pd.read_csv('sources/astrometry.csv')
def state(r):return r.epoch_mjd_tdb,np.array([r.x_au,r.y_au,r.z_au,r.vx_au_d,r.vy_au_d,r.vz_au_d])
