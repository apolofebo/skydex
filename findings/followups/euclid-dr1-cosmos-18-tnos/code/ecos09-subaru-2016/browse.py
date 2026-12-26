"""Euclid arm of the exploratory wide-area screen. Optional, run after generating itf.csv and compact.csv."""
import numpy as np,pandas as pd
from pathlib import Path
from scipy.spatial import cKDTree
from scipy.optimize import least_squares
from astropy.time import Time
au=149597870.7; day=86400.;scale=au/day; sec=206264.8062471; light=173.144632674;gm=.000296309
def norm(x): return np.linalg.norm(x,axis=-1)
def unit(x):return x/norm(x)[...,None]
def xyz(a,d):
 a,d=np.deg2rad(a),np.deg2rad(d)
 return np.stack([np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)],axis=-1)
def angles(y):
 y=unit(y)
 return np.stack([np.rad2deg(np.arctan2(y[...,1],y[...,0]))%360,np.rad2deg(np.arcsin(y[...,2]))],axis=-1)
def axes(a,d):
 a,d=np.deg2rad([a,d])
 return np.array([[-np.sin(a),np.cos(a),0],[-np.cos(a)*np.sin(d),-np.sin(a)*np.sin(d),np.cos(d)],[np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)]])
def elements(x,v):
 r=norm(x);h=np.cross(x,v)
 a=1/(2/r-norm(v)**2/gm);e=norm(np.cross(v,h)/gm-unit(x))
 inc=np.rad2deg(np.arccos(np.clip(unit(h)@[0,-.397777,.917482],-1,1)))
 return a,e,a*(1-e),inc
def orbit(x,v,dt):
 r=norm(x);f=-gm*x/r[...,None]**3
 j=-gm*(v-3*x*((x*v).sum(axis=-1)/r**2)[...,None])/r[...,None]**3
 t=dt[...,None]
 return x+t*(v+t*(f/2+t*j/6))
from basegeo import sky,eph
def targets():
 d=pd.read_csv('epochs.csv').rename(columns={'ra_deg':'a','dec_deg':'d','I_E_ab':'mag'})
 d['sig']=np.maximum(.035,.5/d.snr3)
 d['t']=Time(d.mjd_utc.values,format='mjd',scale='utc').tdb.mjd
 d[['ox','oy','oz']]=d[['euclid_ssb_x_au','euclid_ssb_y_au','euclid_ssb_z_au']]
 return d.sort_values(['trkSub','t'])
class Epoch:
 def __init__(self,g):
  self.t=g.t.values;self.t0=np.median(self.t)
  self.obs=g[['ox','oy','oz']].values
  self.o=self.obs[np.argmin(abs(self.t-self.t0))]
  self.ax=axes(g.a.mean(),g.d.mean()); self.ref=self.ax[2]
  self.dirs=xyz(g.a.values,g.d.values)
  self.sig=np.maximum(.010,g.sig.values)[:,None]
 def state(self,z):
  # barycentric state via projected angle perturbation
  x=self.o+z[...,2,None]*unit(self.ref+z[...,:2]@self.ax[:2]/sec)
  v=z[...,3:6]@self.ax/scale
  return x,v
 def errors(self,z):
  x,v=self.state(z);dt=self.t-self.t0
  for _ in range(3):
   p=orbit(x,v,dt)-self.obs
   dt=self.t-self.t0-(norm(p)-z[2])/light
  return (unit(p)-self.dirs)@self.ax[:2].T*sec
 def initial(self):
  dt=self.t-self.t0
  from scipy.linalg import lstsq
  def first(r):
   sky=self.obs+self.dirs*r
   x0,v0=np.linalg.lstsq(np.c_[0*dt+1.,dt],sky,rcond=None)[0]
   return np.r_[unit(x0-self.o)@self.ax[:2].T*sec,r,self.ax@v0*scale]
  z=first(40);z[5]=0
  return z
 def fit(self,vr,z0=None):
  if z0 is None:z0=self.initial()
  def err(x):return (self.errors(np.r_[x,vr])/self.sig).ravel()
  def jac(x):
   h=np.array([.001,.001,.0001,.0001,.0001])
   return np.column_stack([(err(x+y)-err(x-y))/(2*hh) for y,hh in zip(np.diag(h),h)])
  sol=least_squares(err,z0[:5],jac=jac,x_scale='jac',max_nfev=60)
  cov=np.linalg.inv(sol.jac.T@sol.jac)
  return np.r_[sol.x,vr],cov,np.sqrt(np.mean(sol.fun**2))
def make():
 d=targets()
 d.to_csv('obs.csv',index=False);rows=[]
 for name,g in d.groupby('trkSub'):
  p=Epoch(g);z0,cov,rms=p.fit(0)
  print(name,len(g),z0.round(3),cov[2,2]**.5,round(rms,2),flush=True)
  for vr in np.arange(-5.5,5.6,.5):
   z,cov,rms=p.fit(vr,z0)
   s=cov[2,2]**.5
   for off in [-2.,0,2.]:
    e=z.copy()
    e[:5]+=cov[:,2]/s*off
    x,v=p.state(e)
    a,ec,q,inc=elements(x,v)
    rows.append([name,p.t0-e[2]/light,*e,off,s,rms,*x,*v,a,ec,q,inc])
 w=pd.DataFrame(rows,columns='id t0 east north range E N R step sigma rms x y z vx vy vz a e q inc'.split())
 w.to_csv('family.csv',index=False)
def kepler(x,v,dt):
 r=norm(x);a=1/(2/r-norm(v)**2/gm);n=np.sqrt(gm/a**3);M=n*dt
 h=np.sum(v*x,axis=-1)/np.sqrt(gm*a)
 z=M
 for j in range(10):
  c=np.cos(z);s=np.sin(z)
  dz=(z-(1-r/a)*s+h*(1-c)-M)/(1-(1-r/a)*c+h*s)
  z-=np.clip(dz,-1.,1.)
 return x*(1-a/r*(1-c))[...,None]+v*(dt-(z-s)/n)[...,None]
def proj(x,v,t0,t,ob):
 tt=t[None,:]-t0[:,None]
 dt=tt-norm(x)[:,None]/light
 pos=kepler(x[:,None,:],v[:,None,:],dt)
 y=pos-ob[None,:,:]
 return unit(y)
def load():
 d=pd.read_csv('itf.csv',dtype={'tag':str,'site':str},keep_default_na=False)
 w=pd.read_csv('slow.csv',dtype={'tag':str,'site':str},keep_default_na=False)
 z=w[w.line.isin(d.line)].copy()
 return z.reset_index(drop=True)
def rough():
 d=load()
 t,o,vel,ok=sky(d.t.values,d.site)
 dirs=xyz(d.ra.values,d.dec.values)
 family=pd.read_csv('family.csv')
 matches=[]
 for name,ff in family.groupby('id'):
  # range <2 sigma scans, bound only
  f=ff[(ff.e<1)&(ff.range>21)&(ff.q>2)].copy()
  if len(f)==0:continue
  x=f[['x','y','z']].values;v=f[['vx','vy','vz']].values
  t0=f.t0.values
  base=(f.R.abs()+f.step.abs()).argmin()
  nominal=proj(x[base:base+1],v[base:base+1],t0[base:base+1],t,o)[0]
  # geocentric preselection envelope
  radius=.10+.25*abs(t-t0[base])/365+2.e-2*(abs(t-t0[base])/365)**2
  ix=np.where(norm(nominal-dirs)*sec<radius*3600)[0]
  if not len(ix):continue
  j=proj(x,v,t0,t[ix],o[ix])
  sep=norm(j-dirs[ix])*sec
  a=sep.argmin(axis=0)
  m=d.iloc[ix].copy()
  m['name']=name
  m['row']=f.index.values[a]
  m['offset']=sep.min(axis=0);m['range']=f.range.values[a];m['dt']=t[ix]-t0[a]
  rate=(proj(x,v,t0,t[ix]+.01,o[ix]+.01*vel[ix])-j)*(sec/.24)
  rr=rate[a,np.arange(len(a))]
  actual=np.array([axes(k.ra,k.dec)[:2].T@[k.v,k.w] for k in m.itertuples()])
  m['veldiff']=norm(actual-rr)
  m['tolerance']=np.minimum(2.,.25+.45/m.h)
  m['score']=m.offset/(12+.001*np.abs(m.dt)+.000004*np.square(m.dt))
  matches.append(m)
  print(name,len(m),len(m[m.veldiff<m.tolerance]),np.round(m.offset.min(),2),flush=True)
 m=pd.concat(matches)
 m.to_csv('coarse.csv',index=False)
 print(m[m.veldiff<m.tolerance].nsmallest(12,'score')[['name','line','tag','site','n','mag','h','dt','offset','veldiff','score']].round(3).to_string(index=False))
if __name__=='__main__':
 d=pd.read_csv('compact.csv',dtype={'tag':str,'site':str},keep_default_na=False,quoting=3,on_bad_lines='skip')
 d=d[d.t>40000]
 d[(np.hypot(d.v,d.w)<12)&(d.h>.035)&(d.rms<.85)].to_csv('slow.csv',index=False)
 make()
 rough()
