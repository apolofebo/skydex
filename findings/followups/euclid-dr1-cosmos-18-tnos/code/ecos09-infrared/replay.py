"""Local replay of Euclid ECOS09 infrared stacks."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
import numpy as np,pandas as pd
def mad(x):return 1.4826*np.median(abs(x-np.median(x)))
def summarize():
 d=pd.read_csv('nirm.csv')
 assert len(d)==39 and d.groupby('id').size().eq(3).all()
 ids=np.sort(d.id.unique())
 rows=[]
 for k in [30,45,60,75,90]:
  f=pd.read_csv('ap%02d.csv'%k)
  assert f.columns[2:].to_list()==[str(s.id)+s.band for s in d.itertuples()]
  radius=np.hypot(f.east,f.north)*.30
  b=(radius>=2)&(radius<=7);o=int(np.argmin(radius))
  raw=f.to_numpy()[:,2:]*1e-5
  m=raw-np.median(raw[b],axis=0)
  cases={'all':d.id>0,'Y':d.band=='Y','J':d.band=='J','H':d.band=='H','odd':d.id.isin(ids[::2]),'even':d.id.isin(ids[1::2]),'initial':d.id!=4948}
  for j in ids:cases['omit'+str(j)]=d.id!=j
  for key,i in cases.items():
   r=np.median(m[:,i],axis=1)
   p=r[b];bi=r[o]-np.median(p);idx=r.argmax()
   rows.append(dict(radius=k/100,sample=key,n=i.sum(),positive=(m[o,i]>0).sum(),median=r[o],control_median=np.median(p),noise=mad(p),score=bi/mad(p),higher=int(sum(p>=r[o])),count=len(p),peak_east=.3*f.east[idx],peak_north=.3*f.north[idx]))
 return pd.DataFrame(rows)
if __name__=='__main__':
 s=summarize();print(s[(s['sample']=='all')|((s.radius==.30)&(s['sample'].str.len()<7))].round(4).to_string(index=False))
 for k in [.30,.6]:
  p=s[(s.radius==k)&s['sample'].str.startswith('omit')];print('omit one visit',k,p.score.min(),p.score.max())
 if Path('summary.csv').exists():
  pd.testing.assert_frame_equal(pd.read_csv('summary.csv'),s,check_exact=False)
  print('All 100 aperture checks agree.')
 else:s.to_csv('summary.csv',index=False)

def ground():
 d=pd.read_csv('w84-files.csv').set_index('key')
 for label in ['2024','jan','late']:
  f=pd.concat([pd.read_csv(p).set_index(['east','north'])for p in sorted(Path('.').glob('w84-'+label+'*.csv'))],axis=1)
  m=d.loc[f.columns];w=m.weight.clip(0,1.25).to_numpy()
  t=f.to_numpy()@w/1e3
  q=f.index.get_loc((0,0))
  assert np.max(abs(f.iloc[q].to_numpy()/1e3-m.raw.clip(-3,3)))<.00051
  z=(t[q]-np.median(np.delete(t,q)))/mad(np.delete(t,q))
  print('W84',label,len(w),m.date.nunique(),'nights',round(z,3),'exceed',sum(t>=t[q])-1,'of',len(t)-1)
if __name__=='__main__':ground()
