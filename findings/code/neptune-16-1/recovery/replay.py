"""Run inside or outside this folder. Refit archived tables without network calls."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
import numpy as np,pandas as pd
import update as u
import orbit as o
m=pd.read_csv('measured.csv')
c=pd.read_csv('coverage.csv')
s=pd.read_csv('scores.csv')
assert set(c.key[c.result=='measured'])==set(m.key)==set(s.columns)
assert len(c)==44 and len(m)==21
print(c.result.value_counts())
a=s[m.key].to_numpy().T
assert np.allclose(a[:,0],m.z,atol=5e-5) and np.all(np.isfinite(a))
for band,expected in zip('rig',[(17,0),(3,0),(49,49)]):
 for cap,count in zip([np.inf,3],expected):
  x=np.array([np.median(np.clip(a[ii],-cap,cap),axis=0) for _,ii in m[m.band==band].groupby('date').groups.items()])
  q=x.mean(0)
  greater=sum(q[1:]>=q[0])
  print(band,len(x),'nights cap',cap,'mean',round(q[0],4),'controls >= prediction',greater,'of',len(q)-1)
  assert greater==count
z=pd.read_csv('fixed.csv').z.to_numpy().reshape(3,2)
print('October, November fields per exposure',z.round(3))
assert z[0,0]>7 and z[1,0]>7 and z[2,1]>8 and abs(z[:2,1]).max()<1 and abs(z[2,0])<1
strict=m.loc[u.select(m)[1]]
assert list(strict.key)==list(pd.read_csv('cutouts.csv').columns)
assert len(strict)==5 and strict.date.nunique()==3
print('old endpoint to new in days',m.mjd.max()-o.q.mjd[:50].max())
print('full selection')
fits=u.fit(m)
print('only nights with crossed fields')
two=u.fit(m[m.date>='2024-10-30'])
for data,target in [(fits,.14573),(two,.15860)]:
 assert abs(data['strict'][1]-target)<.00002
for tag,(new,sigma) in fits.items():
 assert np.allclose(new,pd.read_csv(tag+'.csv').to_numpy(),atol=1e-10,rtol=2e-6)
# Different orbit fit, same archival observations. No newly measured data used here.
p=o.solve((np.arange(len(o.q))<50).astype(float))
idx=o.q.reset_index().set_index('label')['index'].loc[strict.key].to_numpy()
obs=np.c_[(strict.ra_fit-strict.ra)*3600*np.cos(np.deg2rad(strict.dec)),(strict.dec_fit-strict.dec)*3600]
for name,st in [('JPL',o.z['seed']),('MPC unweighted refit',p)]:
 dif=obs-o.res(st)[idx]
 print(name,'radial RMS, max in arcsec',np.sqrt(np.mean((dif**2).sum(1))),np.linalg.norm(dif,axis=1).max())
 assert np.max(np.linalg.norm(dif,axis=1))<.70
from dynamics import ensemble
masks=[]
for tag in ['catalog','strict']:
 a,b=[pd.read_csv(f'{tag}_{h}_2000000.csv') for h in [-.5,.5]]
 for z in (a,b):assert np.max(abs(z.a0-u.dyn.axis(ensemble(tag))))<.0002 and z.maxjump.max()<20
 w=(a.span<360)&(b.span<360)
 print(tag,'backward, forward, both',sum(a.span<360),sum(b.span<360),sum(w))
 assert sum(w)==54 and len(w)==64
 masks.append(w)
assert (masks[0]&masks[1]).sum()==48
print('48 pass in both models, six change each way. Replay passed.')
inj=pd.read_csv('injections.csv')
r=np.hypot(inj.east,inj.north)
q=(inj.sn>5)&inj.width.between(.7,1.30)&(r<.8)
assert len(inj)==1280 and np.all(inj.groupby('added').size()==640)
print('Gaussian shape and centroid cuts only, before and after injection',inj[q].groupby('added').size())
print('radial quantiles 50,68,95,99% for retained injections',np.quantile(r[q&(inj.added>0)],[.5,.68,.95,.99]))
for band in 'ri':
 a=s[m.key].to_numpy().T
 nh=np.array([np.median(a[ii],axis=0) for _,ii in m[m.band==band].groupby('date').groups.items()])
 n=(nh>4).sum(0)
 print(band,'nights with median above four, target vs max spatial control',n[0],n[1:].max())
 assert n[0]>n[1:].max()==1
