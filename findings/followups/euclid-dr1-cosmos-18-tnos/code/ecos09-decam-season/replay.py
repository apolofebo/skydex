"""Reconstruct the numeric findings using local tables only."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from grid import assess
from tests import stat,offsets,mesh,sumz
import numpy as np,pandas as pd
def replay():
 a=pd.concat([pd.read_csv('response'+str(j)+'.csv') for j in (0,1)],ignore_index=True)
 x,y=mesh()
 np.testing.assert_allclose(a.iloc[:,:2].values,np.c_[x,y],atol=1.e-10)
 v=a.values[:,2:]/1.e4
 s=stat(v)
 j=np.nanargmax(s[:,0]);assert abs(x[j]-.4)<1e-9 and abs(y[j]+1.8)<1e-9
 maxima=np.nanmax(s,axis=0)
 assert sum(maxima[1:]>=maxima[0])==0
 assert abs(maxima[0]-4.97)<.005 and j==np.nanargmax(v[:,0])
 print('Selected coordinates',a.values[j,:2],'peak',round(maxima[0],3),'vs',round(max(maxima[1:]),3),'control maxima')
 null=pd.read_csv('nightmax.csv').maximum.values
 assert len(null)==10000 and (null>=maxima[0]).sum()==4
 print('Per-night randomized maxima above observed',sum(null>=maxima[0]),'of',len(null))
 old=pd.read_csv('prior.csv')
 d=pd.read_csv('frames.csv')
 g=pd.read_csv('files.csv');assert set(g[g.status=='measured'].key)==set(d.key)
 q=[]
 for key in ['candidate','nominal']:
  f=pd.concat([pd.read_csv(key+str(i)+'.csv')for i in (0,1)],ignore_index=True)
  assert f.key.equals(d.key)
  w=f.values[:,1:].astype(float)/1000
  np.testing.assert_allclose(w[:,0],d[key],rtol=0,atol=.00051)
  q.append(w)
 q=np.stack(q,axis=1)
 h,i=assess(d,q)
 pd.testing.assert_frame_equal(h,pd.read_csv('checks.csv'),check_exact=False)
 pd.testing.assert_frame_equal(i,pd.read_csv('injections.csv'),check_exact=False)
 print(h[h['mode']=='base'].round(3).to_string(index=False))
 keep=d['sample'].isin(['search','late'])&(d.bad<=.08)
 no=keep&~d.key.isin(old.key)
 print('No file overlap',sum(no),'score',round(stat(sumz(q[no,0],d.w.values[no]))[0],2))
 assert len(d[keep])==99 and sum(no)==59
 ap=pd.read_csv('apertures.csv').set_index('key').loc[d.key[keep]].values
 scores=[]
 for name in ['search','late','season']:
  mask=(d['sample'][keep].values==name) if name!='season' else np.ones(sum(keep),bool)
  scores.append(stat(sumz(ap[mask],d.w.values[keep][mask]))[0])
 np.testing.assert_allclose(scores,[5.60,2.75,6.47],atol=.01)
 print('Circular-aperture check',np.round(scores,2))
 m=pd.read_csv('maps.csv')
 for f in ['search','early','late','all']:
  r=m.iloc[m[f].idxmax()]
  print('Maximum on 12 arcsec map',f,r.east,r.north)
 z=pd.read_csv('subaru.csv')
 mpc=pd.read_csv('positions.csv').query("site=='T09'")
 dt=abs(mpc.utc.values[:,None]-z.mid.values).min(axis=1)*86400
 assert len(dt)==9 and max(dt)<.427
 print('Maximum Subaru midpoint difference, seconds',round(max(dt),4))
 sel=((z.date>'2016-05-01')&(z.date<'2024-01-01')&(z.nominal_margin>150)&(z.alternate_margin>150))
 print('Subaru candidate frames to inspect',sel.sum(),z.date[sel].nunique(),'nights')
 check=pd.read_csv('rawcheck.csv')
 c=check.merge(z,left_on='frame',right_on='alternate_frame',suffixes=['_file','_list'])
 assert len(c)==43 and (c['DET-ID_file']==c.alternate_ccd).all()
 from hscmodel import estimate
 estimate()
 print('All checks complete')
if __name__=='__main__':replay()
