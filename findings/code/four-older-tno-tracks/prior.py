"""Project Usatyuk's two-season published solution directly, without fitting to 2017."""
from orbit import np,pd,sec,z,eng,q,e,n,c0,json
from pathlib import Path

def freeze(raw):
 from jplephem.spk import SPK
 import hashlib
 a=json.loads(raw)['fit_own_all_attached']
 meta={k:a[k] for k in ('state_bary_au_au_per_day','covariance','epoch_jd_tdb')}
 meta.update(credit='Sergiy Usatyuk (@Rasbora1337) and COIAS, Skydex hsc-coias-itf-0010',source='https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/hsc-coias-itf-0010/link_0010.json',sha256=hashlib.sha256(raw).hexdigest())
 Path('prior.json').write_text(json.dumps(meta,indent=2)+'\n')
 T=a['epoch_jd_tdb']+np.arange(-12,145)*5.
 eph=SPK.open('de440s.bsp')
 pp=np.stack([eph[0,k].compute(T).T/149597870.7 for k in [10,1,2,3,4,5,6,7,8]],axis=1)
 np.savetxt('prior_planets.csv',pp.reshape(len(T),27),delimiter=',',fmt='%.12g')

def compare(write=False):
 a=json.loads(Path('prior.json').read_text())
 f=(q.name=='FMG1540').values
 S=np.array(a['state_bary_au_au_per_day'])
 C=np.array(a['covariance'])
 pl=np.loadtxt('prior_planets.csv',delimiter=',')
 dt=q.time.to_numpy()[f]+(2457744.5-a['epoch_jd_tdb'])
 assert dt.max()<720 and dt.min()>-59
 def res(st):
  out=np.zeros((f.sum(),3))
  eng(st,10.,-6,72,pl,z['gm'],len(dt),dt,z['observer'][f],out)
  v=(out-c0[f])*sec
  return np.c_[(v*e[f]).sum(1),(v*n[f]).sum(1)]
 h=np.array([1e-5]*3+[1e-8]*3)
 J=np.stack([(res(S+b)-res(S-b))/(2*k) for b,k in zip(np.diag(h),h)],axis=-1)
 cov=J@C@J.swapaxes(1,2)
 y=q[f][['label','mjd','sigma']].copy().reset_index(drop=True)
 y[['east','north']]=res(S)
 y['r']=np.hypot(y.east,y.north)
 y[['minor','major']]=np.sqrt(np.linalg.eigvalsh(cov))
 R=res(S)
 V=cov+np.eye(2)[None,:,:]*y.sigma.values[:,None,None]**2
 y['mahalanobis']=np.sqrt(np.einsum('ni,nij,nj->n',R,np.linalg.inv(V),R))
 y['season']=np.select([y.mjd<57388,y.mjd<57754],[2015,2016],2017)
 for k,u in y.groupby('season'):
  print('season',k,len(u),'RMS',np.sqrt(np.mean(u.r**2)))
 print(y[y.season==2017].to_string(index=False))
 if write:y.to_csv('season.csv',index=False,float_format='%.12g')
 return y

if __name__=='__main__':
 import sys
 if len(sys.argv)>1:freeze(Path(sys.argv[1]).read_bytes())
 compare(True)
