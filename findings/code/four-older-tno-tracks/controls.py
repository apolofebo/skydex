"""Replay shifted-position and angular-gate controls using the coarse search table."""
import pandas as pd,numpy as np

def hits(x,radius=6):
 good=x[x.sep<radius]
 n=good.groupby('body').day.nunique()
 return len(good),len(n),sum(n>=2)

def displaced(x,lo,hi,n=16384):
 # Independent draw for each orbit, used unchanged across all dates for that orbit.
 rng=np.random.default_rng(20261226)
 trials=np.zeros((n,3),dtype=int)
 for body,z in x.sort_values(['body','day','track']).groupby('body'):
  phi=rng.uniform(0,2*np.pi,n)
  r=np.sqrt(rng.uniform(lo*lo,hi*hi,n))
  a,b=r*np.cos(phi),r*np.sin(phi)
  count=np.zeros(n,dtype=int)
  for _,v in z.groupby('day'):
   match=(v.east.to_numpy()[:,None]+a)**2+(v.north.to_numpy()[:,None]+b)**2<36
   trials[:,0]+=match.sum(axis=0)
   count+=match.any(axis=0)
  trials[:,1]+=count>0
  trials[:,2]+=count>1
 return trials

def run(write=False):
 x=pd.read_csv('eligible.csv',dtype={'site':str,'tag':str})
 assert len(x)==409 and not (x.site=='705').any() and (x.drift<1.5).all() and (x.ext>180).all()
 l=x[x.cl=='L1']
 all_rates=pd.read_csv('alternate.csv')
 assert np.allclose(l.sep,np.hypot(l.east,l.north))
 rows=[]
 for name,sub in [('L1',l),('L1_no_rate_cut',all_rates),('named',x[x.cl=='named']),('other',x[x.cl=='other'])]:
  for radius in [3.,4.,5.,6.,8.,10.]:
   rows.append([name,radius,*hits(sub,radius)])
 a=pd.DataFrame(rows,columns='sample radius matches targets multiple_dates'.split())
 hist=[]
 for name,sub in [('L1',l),('L1_no_rate_cut',all_rates)]:
  for low,high in [(12,60),(60,400)]:
   tests=displaced(sub,low,high)
   for i,metric in enumerate(['tracks','targets','multiple_dates']):
    for count,value in enumerate(np.bincount(tests[:,i])):
     hist.append([name,low,high,metric,count,value])
 b=pd.DataFrame(hist,columns='sample inner outer metric count frequency'.split())
 if write:a.to_csv('thresholds.csv',index=False);b.to_csv('displacements.csv',index=False)
 print(a[(a['sample']=='L1')|(a.radius==6)].to_string(index=False))
 print(b[b.metric=='multiple_dates'].to_string(index=False))
 return a,b
if __name__=='__main__':run(True)
