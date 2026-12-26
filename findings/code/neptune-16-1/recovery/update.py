"""Gaussian sensitivity calculation in standardized JPL covariance coordinates."""
import numpy as np,pandas as pd
import orbit as o
import test_orbits as dyn
from pathlib import Path
def center():
 z=o.z['seed'];B=np.loadtxt('state_derivatives.csv',delimiter=',')
 D=np.stack([(o.res(z+b*.01)-o.res(z-b*.01))/.02 for b in B],axis=-1)
 return z,B,D
def select(d):
 base=(d.offset<.8)&(d.z>4)&(d.snr_proxy>5)&d.width.between(.6,1.45)
 return base,base&(d.z>5)&d.width.between(.7,1.30)
def fit(d,write=False):
 z,B,D=center()
 out={}
 for mask,tag in zip(select(d),['broad','strict']):
  m=d.loc[mask].copy()
  m['idx']=o.q.reset_index().set_index('label')['index'].loc[m.key].values
  m['dx']=(m.ra_fit-m.ra)*3600*np.cos(np.deg2rad(m.dec))
  m['dy']=(m.dec_fit-m.dec)*3600
  for sigma in [.12,.20,.35]:
   kind='night'
   group=list(m.groupby('date'))
   A=np.vstack([D[t.idx.values].mean(0) for _,t in group])
   r=np.hstack([t[['dx','dy']].values.mean(0) for _,t in group])
   C=np.linalg.inv(np.eye(6)+(A.T@A)/sigma**2)
   centerp=C@A.T@r/sigma**2
   dz=z+centerp@B; E=np.linalg.cholesky(C).T@B
   au=dyn.axis(dz[None,:])[0];u=np.linalg.norm((dyn.axis(dz+E)-dyn.axis(dz-E))/2)
   print(tag,sigma,len(m),len(group),round(au,4),round(u,5),round(np.sqrt(np.mean((A@centerp-r)**2)),4),'rms',round(np.sqrt(np.mean(m.offset**2)),3))
   if sigma==.20: out[tag]=(np.vstack([dz,E]),u)
   if write and sigma==.20:pd.DataFrame(np.vstack([dz,E]),columns='x y z vx vy vz'.split()).to_csv(tag+'.csv',index=False,float_format='%.17g')
   if tag=='strict' and sigma==.20:
    print('night means',r.round(3),'prediction difference', (A@centerp).round(3))
    print('formal original',np.linalg.norm((dyn.axis(z+B)-dyn.axis(z-B))/2))
 return out
if __name__=='__main__':
 fit(pd.read_csv('measured.csv'),True)
