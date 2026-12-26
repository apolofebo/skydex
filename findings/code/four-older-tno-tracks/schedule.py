"""Generate additional DE440s geometry for nightly 2027 search windows at Subaru."""
import json
from prepare import np,pd,Path,SPK,erfa,Time,jd,au,ep
from astropy.utils import iers
iers.conf.auto_max_age=None
def build():
 eph=SPK.open('de440s.bsp')
 day=pd.DataFrame([[name,when] for name in ['FMG1463','FMG1503','FMG1505','FMG1540'] for when in (['2027-03-07','2027-03-21','2027-04-04'] if name=='FMG1463' else ['2027-09-06','2027-09-20','2027-10-04'])],columns=['name','day'])
 t=Time([s+'T10:00:00' for s in day.day],scale='utc')
 t.delta_ut1_utc=0.
 date=t.tdb.jd
 earth=(eph[0,3].compute(date)+eph[3,399].compute(date)).T/au
 l=next(l for l in open('obscodes.txt') if l.startswith('T09'))
 lon,c,s=[float(l[a:b]) for a,b in [(4,13),(13,21),(21,30)]]
 p=np.array([c*np.cos(np.deg2rad(lon)),c*np.sin(np.deg2rad(lon)),s])*6378.137/au
 mat=erfa.c2t06a(t.tt.jd1,t.tt.jd2,t.ut1.jd1,t.ut1.jd2,0.,0.)
 earth+=np.einsum('nji,j->ni',mat,p)
 day[['observer_x','observer_y','observer_z']]=earth
 day['time']=date-jd-ep
 day.to_csv('observer2027.csv',index=False)
 z=json.load(open('states.json'));h=z['step']
 last=int(np.ceil((max(day.time)+5)/h))
 grid=jd+ep+np.arange(z['hi']*2+1,last*2+1)*h/2
 pp=np.stack([eph[0,k].compute(grid).T/au for k in [10,1,2,3,4,5,6,7,8]],axis=1).reshape(len(grid),27)
 np.savetxt('planets2027.csv',pp,delimiter=',',fmt='%.11g')
if __name__=='__main__':build()
