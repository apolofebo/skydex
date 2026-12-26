"""Geocentric astrometric track and positions conditional on the March–November association."""
import arc
from arc import *
from astropy.time import Time
from jplephem.spk import SPK
def build():
 eph=SPK.open('de440s.bsp')
 grid=np.arange(57424.,61550.,8.)
 points=np.stack([eph[0,i].compute(grid+2400000.5).T/149597870.7 for i in [10,1,2,3,4,5,6,7,8]],axis=1)
 arc.planet=CubicSpline(grid,points)
 z=pd.read_csv('fits.csv')['east north range vE vN vR'.split()].values
 cov=pd.read_csv('covariance.csv').values
 L=np.linalg.cholesky(cov)
 states=np.vstack([z,z[0]+L.T,z[0]-L.T])
 v0=np.array(state(states)).ravel()
 s1=solve_ivp(motion,(t0,57440.),v0,method='DOP853',rtol=4e-12,atol=3e-15,dense_output=True,max_step=92.)
 s2=solve_ivp(motion,(t0,61532.),v0,method='DOP853',rtol=4e-12,atol=3e-15,dense_output=True,max_step=92.)
 dates=['2026-12-26','2027-01-10','2027-01-25','2027-02-10','2027-02-25','2027-03-10','2027-03-25']
 tm=Time([a+'T06:00:00' for a in dates],scale='utc')
 def positions(t,sol):
  earth=(eph[0,3].compute(t+2400000.5)+eph[3,399].compute(t+2400000.5)).T/149597870.7
  dt=t[None,:]-50/c
  for _ in range(4):
   tau=dt.mean(axis=0)
   x,v=sol.sol(tau).reshape(2,-1,3,len(t)).transpose(0,1,3,2)
   delta=x+v*(dt-tau)[...,None]-earth
   dt=t[None,:]-norm(delta)/c
  y=unit(delta)
  return np.stack([np.rad2deg(np.arctan2(y[:,:,1],y[:,:,0]))%360,np.rad2deg(np.arcsin(y[:,:,2]))],axis=-1)
 a=positions(tm.tdb.mjd,s2);b=positions(tm.tdb.mjd+1/24,s2)
 rows=[]
 for i,t in enumerate(tm):
  xy=a[:,i];scale=np.array([np.cos(np.deg2rad(xy[0,1])),1])*3600.
  diffs=(xy[-12:-6]-xy[-6:])*scale/2
  val,vec=np.linalg.eigh(diffs.T@diffs)
  pa=np.rad2deg(np.arctan2(vec[0,1],vec[1,1]))%180
  r=norm((xy[:len(z)]-xy[0])*scale)
  rows.append([t.isot,t.mjd,*xy[0],*((b[0,i]-xy[0])*scale),*np.sqrt(val[::-1]),pa,r.max()])
 pd.DataFrame(rows,columns='utc mjd ra dec east_per_hour north_per_hour major_1sig minor_1sig PA_deg max_fit_shift'.split()).to_csv('forecast.csv',index=False)
 t=np.linspace(d.tdb.min(),d.tdb.max(),651)
 xy=positions(t,s1)[0]
 pd.DataFrame({'tdb':t,'ra':xy[:,0],'dec':xy[:,1]}).to_csv('curve.csv',index=False)
def against():
 # Evaluate held-out search on all 2016 March 4 and March 7 positions
 from ingest import station
 s=pd.read_csv('march.csv').rename(columns={'t':'utc'})
 f=pd.read_csv('fits.csv')
 files=[]
 for day,label in [(57451,'omit_Mar04'),(57454,'omit_Mar07')]:
  q=s[np.floor(s.utc)==day].copy()
  times=station(q[['utc']].drop_duplicates().copy(),SPK.open('de440s.bsp'))
  h=q.merge(times,on='utc')
  z=f[f.fit==label]['east north range vE vN vR'.split()].values[0]
  v0=np.array(state(z)).ravel()
  sol=solve_ivp(motion,(t0,57440.),v0,method='DOP853',rtol=4e-12,atol=3e-15,dense_output=True,max_step=92.)
  t=h.tdb.values;dt=t-50/c
  for _ in range(3):
   delta=sol.sol(dt)[:3].T-h[['x','y','z']].values
   dt=t-norm(delta)/c
  h['sep']=norm(unit(delta)-basis(h.a.values,h.d.values)[:,2])*sec
  g=h.nsmallest(12,'sep').copy();g['total']=len(h)
  print(label,len(h),g[['tag','sep']].head(6).to_numpy().tolist())
  files.append(g)
 pd.concat(files).to_csv('held_neighbors.csv',index=False)
if __name__=='__main__':build();against()
