from pathlib import Path
import numpy as np,pandas as pd
import json,erfa
from astropy.time import Time
from astropy.utils import iers
from jplephem.spk import SPK
import test_orbits as dyn
iers.conf.auto_download=False
au=149597870.7
ep=61200.
jd=2400000.5
eph=SPK.open('de440s.bsp')
def obs():
 data=[]
 lines=json.load(open('mpc.json'))[0]['OBS80'].splitlines()
 Path('old.txt').write_text('\n'.join(lines)+'\n')
 for i,l in enumerate(lines):
  assert len(l)>=80 and l[14]=='C'
  date=Time(l[15:25].replace(' ','-')).mjd+float('0'+l[25:32].strip())
  r=15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600)
  d=(int(l[45:47])+int(l[48:50])/60+float(l[51:56])/3600)*(-1 if l[44]=='-' else 1)
  data.append([date,l[77:80],f'MPC{i+1:02d}',r,d,l[70]])
 return pd.DataFrame(data,columns='mjd site label ra dec band'.split())
def prepare(add=None):
 q=obs()
 if add is not None:q=pd.concat([q,add],ignore_index=True)
 codes={}
 for line in Path('obscodes.txt').read_text().splitlines():
  if line[:3] in set(q.site):codes[line[:3]]=[float(line[a:b]) for a,b in [(4,13),(13,21),(21,30)]]
 t=Time(q.mjd.to_numpy(),format='mjd',scale='utc')
 date=t.tdb.jd
 earth=(eph[0,3].compute(date)+eph[3,399].compute(date)).T/au
 lon,c,s=np.array([codes[k] for k in q.site]).T
 p=np.c_[c*np.cos(np.deg2rad(lon)),c*np.sin(np.deg2rad(lon)),s]*6378.137/au
 mat=erfa.c2t06a(t.tt.jd1,t.tt.jd2,t.ut1.jd1,t.ut1.jd2,0.,0.)
 earth+=np.einsum('nji,nj->ni',mat,p)
 q[['observer_x','observer_y','observer_z']]=earth
 q['time']=date-jd-ep
 q.to_csv('observations.csv',index=False)
 step=10.;lo=int(np.floor((min(q.time)-5)/step));hi=max(0,int(np.ceil((max(q.time)+5)/step)))
 grid=jd+ep+np.arange(lo*2,hi*2+1)*step/2
 pp=np.stack([eph[0,k].compute(grid).T/au for k in [10,1,2,3,4,5,6,7,8]],axis=1).reshape(len(grid),27)
 for j,a in enumerate(np.array_split(pp,2)):np.savetxt(f'planets{j}.csv',a,delimiter=',',fmt='%.11g')
 z=dyn.start(pd.read_csv('elements.csv').query("name=='2003 SS422' and solution=='JPL'"))[0].reshape(2,3)@dyn.ROT
 meta=dict(step=step,lo=lo,hi=hi,gm=dyn.GM.tolist(),seed=z.flatten().tolist(),frozen=z.flatten().tolist())
 Path('states.json').write_text(json.dumps(meta,indent=2))
if __name__=='__main__':
 p=pd.read_csv('pointings.csv')
 a=pd.DataFrame(dict(site='W84',ra=p.pta,dec=p.ptd,mjd=p.mjd,label=p.key,band=p.band))
 prepare(a)
 import orbit as o
 w=np.arange(len(o.q))<50
 for ss in [o.z['seed'],o.solve(w.astype(float))]:
  r=o.res(ss);print(o.elements(ss));print(np.sqrt(np.mean(r[w]**2)),np.max(abs(r[w])),r[~w][0],r[~w][-1])
