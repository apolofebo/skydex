import numpy as np,pandas as pd,json
f=pd.read_csv('Table_S1_catalogue.csv')
f=f[f.x_au.notna()].reset_index(drop=True)
d=pd.read_csv('slow.csv',dtype={'site':str,'tag':str},keep_default_na=False)
g=pd.read_csv('tracks.csv',dtype={'site':str,'tag':str},keep_default_na=False).iloc[:len(d)]
print('S1',len(f),f.evidence_level.value_counts(dropna=False).to_dict())
p=pd.read_csv('pairs.csv')
p=p[p.track<len(d)].join(g,on='track').join(f,on='body')
p['sep']=np.hypot(p.east,p.north)
p['dv']=np.hypot(p.v-p.pv,p.w-p.pw)
p['drift']=p.dv*p.h
p['offset']=p.t-(pd.to_datetime(p.first_date_utc)-pd.Timestamp('1858-11-17')).dt.days
p['after']=p.t-(pd.to_datetime(p.last_date_utc)-pd.Timestamp('1858-11-17')).dt.days
p['ext']=np.maximum(-p.offset,p.after)
p['day']=np.floor(p.t)
p['cl']=np.where(p.evidence_level=='L1','L1',np.where(p.mpc_designation.notna(),'named','other'))
eligible=p[(p.obsok)&(p.site!='705')&(p.ext>180)&(p.drift<1.5)]

columns=['track','body','fmg_name','catalogue_name','cl','mpc_designation','unlinked_tracklet','tag','site','line','day','n','east','north','sep','drift','ext']
eligible[columns].to_csv('eligible.csv',index=False,float_format='%.12g')
extra=p[(p.obsok)&(p.site!='705')&(p.ext>180)&(p.cl=='L1')&(p.sep<430)]
extra[columns].to_csv('alternate.csv',index=False,float_format='%.12g')
y=eligible[(eligible.cl=='L1')&(eligible.sep<6)]
names=sorted(k for k,v in y.groupby('fmg_name') if v.day.nunique()>=2)
assert len(names)==4
print(len(d),len(f),len(p),len(eligible),len(y),len(names))
F=y[y.fmg_name.isin(names)]
idx={l:r for r in F.itertuples() for l in range(r.line,r.line+r.n)}
import gzip
with open('selected.txt','w') as w,open('aliases.txt','w') as ab:
 for i,l in enumerate(gzip.open('itf.gz','rt',errors='ignore'),1):
  if i in idx:
   r=idx[i]
   assert l[5:12].strip()==r.tag.strip() and l[77:80]==r.site
   print(r.fmg_name,l.rstrip('\n'),file=w)
  if l[5:12] in ['H223616','H221353','H489648','55C1087']:ab.write(l)
from pathlib import Path
ep=57744.
g=pd.read_csv('Table_S5_linked_detections.csv')
g[g.fmg_name.isin(names)].to_csv('linking.csv',index=False)

from project import states,go
f,x,v,t=states()
a,b=go(x,v,t,ep,165);w=f.fmg_name.isin(names)
m=f.loc[w,['fmg_name','catalogue_name','unlinked_tracklet','a_au','e','i_deg','q_au']].copy()
m[['x','y','z','vx','vy','vz']]=np.c_[a[w],b[w]]
m.to_csv('initial.csv',index=False)
