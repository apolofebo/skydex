"""Measure hydrogen lines in DR17 visit spectra, without catalog velocities in the fit."""
import numpy as np,pandas as pd
from pathlib import Path
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
C=299792.458
N=np.array([11,13,14,15,16,17])
LAM=1.e10/(10967758.34*(1/16-1/N.astype(float)**2))
X=np.arange(-1600,1601,10)
def extract(path,bc):
 with fits.open(path,memmap=False) as f:
  flux,error,mask,wave=[f[i].data.ravel() for i in (1,2,3,4)]
 ok=np.isfinite(wave+flux+error)&(error>0)&(error<1e9)&(flux>0)&((mask&0x40ff)==0)
 idx=np.flatnonzero(ok);j=idx[np.argsort(wave[idx])]
 Y=[]
 for lam in LAM:
  v=C*np.log(wave[j]/lam)+bc
  w=np.interp(X,v,flux[j])
  d=np.searchsorted(v,X).clip(1,len(v)-1)
  w[(v[d]-v[d-1]>40)|(X<v[0])|(X>v[-1])]=np.nan
  Y.append(w)
 return np.array(Y)
def profile(y):
 a=np.isfinite(y)
 if a.sum()<.7*len(y):return X*0.+np.nan
 keep=a.copy()
 for _ in range(3):
  cont=np.polyval(np.polyfit(X[keep]/1600,y[keep],1),X/1600)
  if np.min(cont)<=0:return X*0.+np.nan
  r=y/cont
  mad=1.4826*np.nanmedian(abs(r-np.nanmedian(r)))
  keep=a&(abs(r-1)<=max(4*mad,.12))
  if keep.sum()<50:return X*0.+np.nan
 weight=gaussian_filter1d(a*1.,9)
 smooth=gaussian_filter1d(np.where(a,r,0.),9)/np.maximum(.01,weight)
 smooth[weight<.80]=np.nan
 return smooth
def measure(Y):
 P=np.array([profile(y) for y in Y])
 a=(abs(X)<=1200)&np.isfinite(P)
 k=np.where(a,P,9.).argmin(axis=1)
 dep=1-P[np.arange(len(P)),k];dep[~a.any(axis=1)]=np.nan
 vel=X[k].astype(float);vel[~(dep>=.025)]=np.nan
 v=np.nanmedian(vel) if np.isfinite(vel).any() else np.nan
 n=int((abs(vel-v)<=120).sum())
 return P,np.r_[vel,dep,v,n]
def run(d,cache):
 profiles=[];A=[];res=[]
 for r in d.itertuples():
  y=extract(cache/r.visit,r.bc)
  p,t=measure(y)
  res.append(t);profiles.append(p);A.append(y)
 out=pd.DataFrame(res,columns=[f'br{i}' for i in N]+[f'depth{i}' for i in N]+['measured','support'])
 return pd.concat([d.reset_index(drop=True),out],axis=1),np.asarray(profiles),np.asarray(A)
