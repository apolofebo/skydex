import arc
from arc import *
from astropy.time import Time
from jplephem.spk import SPK
import erfa
from astropy.utils import iers
iers.conf.auto_download=False;iers.conf.auto_max_age=None
au=149597870.7
eph=SPK.open('de440s.bsp')
grid=np.arange(50200.,62000.,8.)
points=np.stack([eph[0,i].compute(grid+2400000.5).T/au for i in [10,1,2,3,4,5,6,7,8]],axis=1)
arc.planet=CubicSpline(grid,points)
z=pd.read_csv('fits.csv')['east north range vE vN vR'.split()].values
cov=pd.read_csv('covariance.csv').values
L=np.linalg.cholesky(cov)
states=np.vstack([z,z[0]+L.T,z[0]-L.T])
v0=np.array(state(states)).ravel()
s1=solve_ivp(motion,(t0,50210.),v0,method='DOP853',rtol=4e-12,atol=3e-15,dense_output=True,max_step=92.)
s2=solve_ivp(motion,(t0,61990.),v0,method='DOP853',rtol=4e-12,atol=3e-15,dense_output=True,max_step=92.)
codes={}
for line in Path('obscodes.txt').read_text().splitlines():
 try:codes[line[:3]]=[float(line[a:b]) for a,b in [(4,13),(13,21),(21,30)]]
 except:pass
def station(m,site):
 t=Time(m,format='mjd',scale='utc')
 earth=(eph[0,3].compute(t.tdb.jd)+eph[3,399].compute(t.tdb.jd)).T/au
 if isinstance(site,str):site=np.repeat(site,len(t))
 lon,C,S=np.array([codes.get(k,[0]*3) for k in site]).T
 p=np.c_[C*np.cos(np.deg2rad(lon)),C*np.sin(np.deg2rad(lon)),S]*6378.137/au
 mat=erfa.c2t06a(t.tt.jd1,t.tt.jd2,t.ut1.jd1,t.ut1.jd2,0.,0.)
 return t.tdb.mjd, earth+np.einsum('nji,nj->ni',mat,p)
def solve(t,ob):
 out=np.zeros((len(states),len(t),2))
 for sel,sol in [(t<t0,s1),(t>=t0,s2)]:
  if not sel.any():continue
  idx=np.where(sel)[0]
  for ii in np.array_split(idx,len(idx)//500+1):
   tt=t[ii];dt=tt[None,:]-50/c
   for _ in range(4):
    tau=dt.mean(axis=0)
    x,v=sol.sol(tau).reshape(2,-1,3,len(tt)).transpose(0,1,3,2)
    delta=x+v*(dt-tau)[...,None]-ob[ii]
    dt=tt[None,:]-norm(delta)/c
   y=unit(delta)
   out[:,ii,:]=np.stack([np.rad2deg(np.arctan2(y[:,:,1],y[:,:,0]))%360,np.rad2deg(np.arcsin(y[:,:,2]))],axis=-1)
 return out
def pred(m,site='500'):
 t,ob=station(m,site)
 return solve(t,ob)
def ellipse(q):
 b=q[0]
 scale=np.c_[3600*np.cos(np.deg2rad(b[:,1])),3600+0*b[:,1]]
 diffs=(q[-12:-6]-q[-6:])*scale[None,:,:]/2
 vals,vec=np.linalg.eigh(np.einsum('ijk,ijl->jkl',diffs,diffs))
 look=norm((q[:len(z)]-b[None,:,:])*scale[None,:,:]).max(axis=0)
 return np.column_stack([b,np.sqrt(vals[:,::-1]),np.rad2deg(np.arctan2(vec[:,0,1],vec[:,1,1]))%180,look])
def table(m,site='500'):
 return pd.DataFrame(ellipse(pred(m,site)),columns='ra dec major minor PA spread'.split())
