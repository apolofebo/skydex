import pandas as pd,numpy as np
from scipy.interpolate import CubicSpline
def norm(v):return np.linalg.norm(v,axis=-1)
gm=np.array([.00029591220828559115,4.9125001948893e-11,7.2434523326441e-10,8.9970113901999e-10,9.5495486955508e-11,2.8253458408339e-7,8.459706073245e-8,1.292024825783e-8,1.524357347885e-8])
pl=np.fromfile("planets.bin").reshape(-1,9,3);planet=CubicSpline(np.arange(len(pl))*4+38200,pl)
def accel(x,t):
 d=planet(t)-x[...,None,:]
 return ((gm/norm(d)**3)[...,None]*d).sum(-2)
def go(x,v,t,T,n):
 h=(T-t)/n;H=h[...,None]
 for _ in range(n):
  a=accel(x,t);b=accel(x+v*H/2,t+h/2);c=accel(x+v*H/2+H**2*a/4,t+h/2);g=accel(x+v*H+H**2*b/2,t+h)
  x,v=x+v*H+H**2*(a+b+c)/6,v+H*(a+2*b+2*c+g)/6
  t=t+h
 return x,v
def states():
 f=pd.read_csv('Table_S1_catalogue.csv')
 f=f[f.x_au.notna()].reset_index(drop=True)
 return f,f[['x_au','y_au','z_au']].values,f[['vx_au_d','vy_au_d','vz_au_d']].values,f.epoch_mjd_tdb.values
if __name__=='__main__':
 f,x,v,t=states()
 a,b=go(x,v,t,61200,530)
 np.c_[a,b].tofile('initial.bin')
