"""Archive search seed, after the end of the earlier CT1 coverage study."""
from forecast import *
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from orbit import xyz
from jplephem.spk import SPK
k1091=SPK.open('de440s.bsp')
header=pd.read_csv('states.csv').sort_values('t0').drop_duplicates('t0')
X=header[['sx','sy','sz']].to_numpy()/au
V=header[['ux','uy','uz']].to_numpy()*86400/au
mh=Time(header.t0.values,format='mjd',scale='utc').tdb.mjd
grid=np.arange(61336.,61392.,.0125)
def path(p):return k1091[p[0],p[1]].compute(grid+2400000.5).T/au
r1=path((0,3))
sources=CubicSpline(grid,np.stack([path((0,i)) for i in (10,1,2,4,5,6,7,8)]+[r1+path((3,399)),r1+path((3,301))],axis=1))
mu=np.array([132712440041.279,22031.87,324858.59,42828.38,126712764.1,37940584.8,5794556.4,6836527.1,398600.44,4902.80])*86400**2/au**3
def step(t,y):
 v=sources(t)-y[:3]
 return np.r_[y[3:],(v*(mu/np.linalg.norm(v,axis=1)**3)[:,None]).sum(0)]
def estimate(idx,t):
 return solve_ivp(step,(mh[idx],max(t)),np.r_[X[idx],V[idx]],method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True).sol(t).T[:,:3]
for start,end in [(61337,61356),(61356,61382)]:
 i=np.flatnonzero(np.floor(mh)==start)[-1];j=np.flatnonzero(np.floor(mh)==end)
 err=np.linalg.norm(estimate(i,mh[j])-X[j],axis=1)
 print(start,end,'max km, max angular at 30 au',max(err)*au,max(err)*sec/30)
a=pd.read_csv('program1091.csv')
ts=np.r_[np.arange(61389.25,61389.5,.5/24),a.mjd_utc.values]
t=Time(ts,format='mjd',scale='utc').tdb.mjd
obs=estimate(-1,t)
# Fit A and BT tracks independently of observer propagation. Bound draw selection
# is the same as in forecast.py.
ww=sample(np.arange(-7,7.001,.25))
def pos(z):return predict(z,A,O[0],t,obs,T[0])
ref=pos(z0)
p=angle(ref)
print(p[0],p[8])
print([w.shape for w in ww])
points=xyz(a.ra_deg.values,a.dec_deg.values)
X0=np.vstack([np.full((12,3),np.nan),points])
rows=[]
for name,group in zip(['baseline','stress','rubin'],ww):
 f=transit(group)
 for j,ti in enumerate(t):
  sky=f(ti,obs[j])
  delta=(sky-ref[j])@axes(*p[j])[:2].T*sec
  span=np.max(np.linalg.norm(delta,axis=1))
  close=np.min(np.linalg.norm(sky-X0[j],axis=1))*sec
  rows.append([name,ts[j],*p[j],*np.quantile(np.linalg.norm(delta,axis=1),[.5,.995]),span,close])
out=pd.DataFrame(rows,columns='model mjd_utc roman_ra roman_dec median_radius radius995 max_radius nearest'.split())
print(out.groupby('model').agg({'max_radius':'max','nearest':'min','radius995':'max'}))
print(out[out.model=='baseline'].iloc[4])
out.to_csv('december.csv',index=False,float_format='%.12g')
