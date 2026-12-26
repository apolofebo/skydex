import numpy as np,pandas as pd
from scipy.optimize import least_squares
from astropy.time import Time
from pathlib import Path
au=149597870.7;sec=206264.80624709636;c=173.144632674
gm=.000296309
def unit(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
def axes(ra,dec):
 a,d=np.deg2rad([ra,dec])
 return np.array([[-np.sin(a),np.cos(a),0],[-np.cos(a)*np.sin(d),-np.sin(a)*np.sin(d),np.cos(d)],[np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)]])
def angle(x):
 x=unit(x);return np.column_stack([np.rad2deg(np.arctan2(x[:,1],x[:,0]))%360,np.rad2deg(np.arcsin(x[:,2]))])
def xyz(ra,dec):
 a,d=np.deg2rad([ra,dec]);return np.column_stack([np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)])
def states(d):
 s=d.merge(pd.read_csv('states.csv').drop_duplicates('file'),how='left',on='file')
 dt=(s.mjd-s.t0).values*86400
 o=(s[['sx','sy','sz']].values+s[['ux','uy','uz']].values*dt[:,None])/au
 return Time(s.mjd.to_numpy(),format='mjd',scale='utc').tdb.mjd,o
def make(z,a,o):
 X=(a[2]+(z[0]*a[0]+z[1]*a[1])/sec)
 return o+z[2]*unit(X),(z[3]*a[0]+z[4]*a[1]+z[5]*a[2])/1731.456836
def forward(x,v,td):
 f=-gm*x/np.linalg.norm(x)**3
 j=-gm*(v-3*x*(x@v)/(x@x))/np.linalg.norm(x)**3
 return x+td[:,None]*(v+td[:,None]*(f/2+td[:,None]*j/6))
def predict(z,a,o,t,ot,t0):
 x,v=make(z,a,o)
 dt=t-t0
 for _ in range(4):
  y=forward(x,v,dt)-ot
  dt=t-t0-(np.linalg.norm(y,axis=1)-z[2])/c
 return unit(y)
d=pd.read_csv('two.csv')
T,O=states(d)
A=axes(d.ra_psf.iloc[0],d.dec_psf.iloc[0])
def fit(d,vr,start=None):
 t,ot=states(d)
 vec=xyz(d.ra_psf.values,d.dec_psf.values)
 def res(z):
  p=predict(z,A,O[0],t,ot,T[0]);return ((p-vec)@A[:2].T*sec).ravel()
 def fixed(z):return res(np.r_[z,vr])
 def jac(z):
  hs=[1e-4,1e-4,1e-5,1e-5,1e-5,1e-5][:len(z)]
  return np.column_stack([((fixed if vr is not None else res)(z+u)-(fixed if vr is not None else res)(z-u))/(2*h) for h,u in zip(hs,np.diag(hs))])
 if start is None:start=np.array([0,0,36,4,-2,0])
 ans=least_squares(fixed if vr is not None else res,start[:5] if vr is not None else start,jac=jac,x_scale='jac',max_nfev=45)
 z=np.r_[ans.x,vr] if vr is not None else ans.x
 return z,res(z).reshape(-1,2)
def elements(z):
 x,v=make(z,A,O[0]);r=np.linalg.norm(x);h=np.cross(x,v)
 a=1/(2/r-v@v/gm);e=np.linalg.norm(np.cross(v,h)/gm-unit(x))
 i=np.rad2deg(np.arccos(unit(h)@[0,-.397777,.917482]));return [a,e,a*(1-e),i]
if __name__=='__main__':
 for vr in [-4,-3,-2,-1,0,1,2,3,4,None]:
  z,r=fit(d,vr);print(vr,z.round(4),np.round(elements(z),3),round(np.sqrt((r*r).mean()),5),round((r*r).sum()/.012**2,2))
