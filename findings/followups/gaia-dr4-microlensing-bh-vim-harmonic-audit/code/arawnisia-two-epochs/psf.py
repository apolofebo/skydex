import numpy as np,pandas as pd
from pathlib import Path
from scipy.ndimage import shift,spline_filter,map_coordinates
from scipy.optimize import least_squares
from functools import lru_cache
@lru_cache(None)
def coords(n):
 y,x=np.mgrid[:n,:n]-n//2
 return x,y,np.hypot(x,y)
def align(z):
 n=len(z)
 x,y,r=coords(n)
 # robust centroid estimate weighted by core
 bg=np.median(z[(r>n*.36)&(r<n*.48)])
 z=z-bg
 c=np.array([0.,0.])
 for _ in range(7):
  w=np.exp(-((x-c[0])**2+(y-c[1])**2)/(2*2.2**2))*z
  c+=1.35*(np.array([(w*x).sum(),(w*y).sum()])/w.sum()-c)
 z=shift(z,-c[::-1],order=3,mode='constant')
 return z/z[r<5].sum(),c
def template(z):
 s=[align(p) for p in z]
 a=np.median([p for p,c in s],axis=0)
 return a/a.max()
def offset(m,date,fs=.89):
 return -(m[:2]+(date-(2010+3526.25585/365.25))*m[2:])/(1-fs)/1000
def prepare(f,cat,m):
 data=np.load(f)
 stamps=data['stamps'].astype(float)
 scale=float(data['scale'])
 xy=data['xy']
 ii=data['ii']
 yr=float(data['ym'])
 dxy=data['dxy']
 rot=data['rot']
 sel=cat.loc[ii]
 color=sel.bp_rp.to_numpy()
 G=sel.phot_g_mean_mag.to_numpy()
 x,y,r=coords(stamps.shape[1])
 b=np.median(stamps[:,r*scale>4],axis=1)
 pk=stamps[:,r*scale<1].max(axis=1)-b
 order=np.argsort((sel.distance.values/150)**2+((G-G[0])/1.7)**2+((color-color[0])/1.4)**2)
 good=(ii>2)&(pk>.24*pk[0])&(pk<4.2*pk[0])&np.isfinite(stamps).all(axis=(1,2))
 # disjoint test and reference stars
 which=order[good[order]][:80]
 prof=template(stamps[which[::2]])
 normal=stamps[which[1::2]]
 dp=np.linalg.solve(rot,offset(m,yr))
 return prof,stamps[0],dxy,dp,normal,ii[which[1::2]],ii[which[::2]],rot,yr
class Fit:
 def __init__(self,psf,dxy,dp,scale,rad=2.55):
  self.psf=psf;self.scale=scale
  self.dp=dp;self.dxy=dxy
  n=len(psf)
  x,y,r=coords(n)
  self.x,self.y,self.r=x,y,r
  self.mask=r*scale<=rad
  self.q=spline_filter(psf,order=3)
  self.pix=np.array([y[self.mask],x[self.mask]])+n//2
  self.yy=np.array([y.ravel(),x.ravel()])+n//2
 def at(self,c):
  return map_coordinates(self.q,self.pix-np.asarray(c)[::-1,None],order=3,prefilter=False)
 def full(self,c):
  return map_coordinates(self.q,self.yy-np.asarray(c)[::-1,None],order=3,prefilter=False).reshape(self.psf.shape)
 def solve(self,image,dp=None,fix=None,neighbors=True,verbose=False):
  if dp is None:dp=self.dp
  a=image[self.mask]
  pbase=[np.ones(len(a))]
  if neighbors:
   pbase.extend(self.at(d) for d in self.dxy)
  def res(c,output=False):
   primary=self.at(c);comp=self.at(c+dp)
   X=np.array([primary,comp]+pbase if fix is None else [(1-fix)*primary+fix*comp]+pbase).T
   b=np.linalg.lstsq(X,a,rcond=1e-10)[0]
   r=a-X@b
   if output:
    if fix is not None:b=np.r_[b[0]*(1-fix),b[0]*fix,b[1:]]
    return b,r
   return r
  s=least_squares(res,[0.,0.],bounds=(-2.5,2.5),ftol=1e-7,xtol=1e-6,max_nfev=18)
  b,r=res(s.x,True)
  f=b[1]/b[:2].sum()
  if verbose:return s.x,b,r
  return f,np.sqrt(np.mean(r**2))/b[:2].sum()
