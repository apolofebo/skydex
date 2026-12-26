"""Rebuild dynamical inputs with JPL DE440s and archived Euclid and MPC records."""
import numpy as np,pandas as pd,erfa
from astropy.utils import iers
from astropy.time import Time
from jplephem.spk import SPK
from datetime import datetime
iers.conf.auto_download=False
iers.conf.auto_max_age=None
au=149597870.7
def subaru():
 d=pd.read_csv('raw.csv',keep_default_na=False)
 def parse(row):
  s=row.record
  yr,mo,day=s[15:32].split();day=float(day)
  t=(datetime(int(yr),int(mo),int(day))-datetime(1858,11,17)).days+day%1
  ra=15*(int(s[32:34])+int(s[35:37])/60+float(s[38:44])/3600)
  dec=(int(s[45:47])+int(s[48:50])/60+float(s[51:56])/3600)*(-1 if s[44:45]=='-' else 1)
  assert s[77:80]=='T09' and s[5:12]=='H364715'
  return [row.line,t,ra,dec,s[70],float(s[65:70])]
 return pd.DataFrame([parse(k) for k in d.itertuples()],columns='id utc ra dec band mag'.split())
def station(s,eph):
 t=Time(s.utc.values,format='mjd',scale='utc')
 b=t.tdb.jd
 lon=np.deg2rad(204.52396);site=np.array([.941711*np.cos(lon),.941711*np.sin(lon),.337239])*6378.137/au
 mat=erfa.c2t06a(t.tt.jd1,t.tt.jd2,t.ut1.jd1,t.ut1.jd2,0.,0.)
 earth=(eph[0,3].compute(b)+eph[3,399].compute(b)).T/au
 s[['x','y','z']]=earth+np.einsum('nji,j->ni',mat,site)
 s['site']='T09';s['tdb']=t.tdb.mjd;s['sigma']=.16
 return s
def rebuild():
 eph=SPK.open('de440s.bsp')
 s=station(subaru(),eph)
 e=pd.read_csv('euclid.csv').drop(columns='id').rename(columns={'vis_obs_id':'id','ra_deg':'ra','dec_deg':'dec','mjd_utc':'utc','I_E_ab':'mag','euclid_ssb_x_au':'x','euclid_ssb_y_au':'y','euclid_ssb_z_au':'z'})
 e['band']='VIS';e['site']='273';e['tdb']=Time(e.utc.values,format='mjd',scale='utc').tdb.mjd
 e['sigma']=.058
 out=pd.concat([s,e[s.columns]],ignore_index=True)
 out.to_csv('positions.csv',index=False)
 t=np.arange(57424.,60680.,8.)
 grid=pd.DataFrame(dict(t=t))
 for i in [10,1,2,3,4,5,6,7,8]:
  xyz=eph[0,i].compute(t+2400000.5).T/au
  grid[[str(i)+k for k in 'xyz']]=xyz
 grid.to_csv('planets.csv',index=False,float_format='%.13g')
if __name__=='__main__':rebuild()
