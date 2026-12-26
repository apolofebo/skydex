from pathlib import Path
import numpy as np,pandas as pd, json, erfa
from astropy.time import Time
from astropy.utils import iers
from jplephem.spk import SPK
iers.conf.auto_download=False
au=149597870.7
jd=2400000.5
ep=57744.
gm=np.array([.00029591220828559115,4.9125001948893e-11,7.2434523326441e-10,8.9970113901999e-10,9.5495486955508e-11,2.8253458408339e-7,8.459706073245e-8,1.292024825783e-8,1.524357347885e-8])
names=['FMG1505','FMG1503','FMG1540','FMG1463']
def read():
 rows=[]
 for val in Path('selected.txt').read_text().splitlines():
  name=val[:7];l=val[8:]
  m=Time(l[15:25].replace(' ','-')).mjd+float('0'+l[25:32].strip())
  ra=15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600)
  dec=(int(l[45:47])+int(l[48:50])/60+float(l[51:56])/3600)*(-1 if l[44]=='-' else 1)
  rows.append([name,'ITF',l[5:12].strip(),m,l[77:80],ra,dec,.20,l[65:71].strip()])
 a=pd.read_csv('linking.csv')
 for r in a.itertuples():
  rows.append([r.fmg_name,'HSC',r.exposure,r.mjd_mid_utc,str(r.station),r.ra_deg,r.dec_deg,max(.07,r.pos_err_arcsec),str(r.mag)+r.band])
 return pd.DataFrame(rows,columns='name source label mjd site ra dec sigma mag'.split()).sort_values(['name','mjd'])
def setup(step=10.):
 eph=SPK.open('de440s.bsp')
 q=read()
 codes={l[:3]:[float(l[a:b]) for a,b in [(4,13),(13,21),(21,30)]] for l in Path('obscodes.txt').read_text().splitlines()}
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
 lo=int(np.floor((min(q.time)-5)/step));hi=int(np.ceil((max(q.time)+5)/step))
 grid=jd+ep+np.arange(lo*2,hi*2+1)*step/2
 pp=np.stack([eph[0,k].compute(grid).T/au for k in [10,1,2,3,4,5,6,7,8]],axis=1).reshape(len(grid),27)
 for j,a in enumerate(np.array_split(pp,3)):np.savetxt(f'planets{j}.csv',a,delimiter=',',fmt='%.11g')
 z=dict(lo=lo,hi=hi,step=step,gm=gm.tolist(),epoch=ep)
 Path('states.json').write_text(json.dumps(z,indent=2))
if __name__=='__main__':setup()
