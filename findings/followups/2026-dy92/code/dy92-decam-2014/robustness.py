"""Signal tests on the 2014 motion. Displacements common to all dates."""
from pathlib import Path
import pandas as pd,numpy as np
def stat(y,mode):
 if mode=='raw':return np.nanmean(y,axis=1)
 if mode=='median':return np.nanmedian(y,axis=1)
 if mode=='clip':return np.nanmean(np.clip(y,-3,3),axis=1)
 if mode=='positive':return np.sum(y>0,axis=1)
def tests(write=False):
 v=pd.read_csv('controls_2014.csv');m=pd.read_csv('maps_2014.csv')
 z=v.to_numpy();grid=m.to_numpy()
 assert list(v)==list(m)
 assert np.max(abs(z[0]-grid[len(grid)//2]))<.0001
 d=np.array([int(x[8:10]) for x in v]); n=len(d)
 masks={'all':np.ones(n,dtype=bool),'odd exposures':np.arange(n)%2==0,'even exposures':np.arange(n)%2==1,'first two nights':d<3,'last three nights':d>=3}
 for j in range(1,6):masks['omit '+str(j)]=d!=j
 rows=[]
 for name,mask in masks.items():
  for mode in ['clip','median','raw','positive']:
   y=stat(z[:,mask],mode)
   valid=np.isfinite(z[1:,mask]).all(1)
   comp=y[1:][valid]
   med=np.median(comp);mad=1.4826*np.median(abs(comp-med))
   u=stat(grid[:,mask],mode).reshape(41,41)
   b,a=np.unravel_index(u.argmax(),u.shape)
   rows.append([name,mode,mask.sum(),len(comp),y[0],sum(comp>=y[0]),med,mad,(y[0]-med)/mad if mad>0 else np.nan,(20-a)*.125,(20-b)*.125,u.max()])
 t=pd.DataFrame(rows,columns='sample metric count valid value ge med mad ratio peakE peakN peak'.split())
 if write:t.to_csv('robust.csv',index=False,float_format='%.9g')
 print(t[(t.metric=='clip') | (t['sample']=='all')].round(3).to_string(index=False))
 print('target z',z[0].round(2))
 return t
if __name__=='__main__':tests(True)
