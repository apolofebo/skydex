"""Re-fit all 18 Euclid candidates crossed with the nine same-season Subaru pairs."""
import pandas as pd,numpy as np
from scipy.optimize import least_squares
from arc import norm,unit,scale,sec,c,gm,basis
GM=gm.sum()
def two(x,v,dt):
 # Universal Kepler variable, series accurate over the short or low-anomaly arcs tested
 r=norm(x)[:,None];ainv=2/r-norm(v)[:,None]**2/GM
 h=np.sum(x*v,axis=-1)[:,None]/np.sqrt(GM)
 xi=dt*np.sqrt(GM)/r
 for i in range(9):
  z=xi*xi*ainv
  co=.5+z*(-1/24+z*(1/720+z*(-1/40320+z*(1/3628800+z*(-1/479001600+z*(1/87178291200))))))
  si=1/6+z*(-1/120+z*(1/5040+z*(-1/362880+z*(1/39916800+z*(-1/6227020800+z*(1/1307674368000))))))
  y=h*xi*xi*co+(1-ainv*r)*xi**3*si+r*xi-np.sqrt(GM)*dt
  slope=h*xi*(1-z*si)+(1-ainv*r)*xi*xi*co+r
  xi-=y/slope
  if np.max(abs(y))<1e-11:break
 return x[:,None,:]*(1.-xi*xi*co/r)[...,None]+v[:,None,:]*(dt-xi**3*si/np.sqrt(GM))[...,None]
def prepare():
 from ingest import SPK,station,Time
 e=pd.read_csv('epochs.csv').rename(columns={'ra_deg':'ra','dec_deg':'dec','mjd_utc':'utc','I_E_ab':'mag','euclid_ssb_x_au':'x','euclid_ssb_y_au':'y','euclid_ssb_z_au':'z'})
 e['tdb']=Time(e.utc.values,format='mjd',scale='utc').tdb.mjd
 e['sigma']=.05;e['tag']=e.trkSub
 s=pd.read_csv('march.csv').rename(columns={'a':'ra','d':'dec','t':'utc'})
 p=pd.read_csv('pairing.csv')
 ss=station(s[(s.tag.isin(p.i)&(s.utc<57452))|(s.tag.isin(p.j)&(s.utc>57453))].copy(),SPK.open('de440s.bsp'))
 pd.concat([e,ss],ignore_index=True)['tag utc tdb ra dec x y z mag sigma'.split()].to_csv('comparison.csv',index=False)
class Model:
 def __init__(self,g,e):
  self.t0=np.median(e.tdb);e0=e.iloc[np.argmin(abs(e.tdb.to_numpy()-self.t0))]
  self.A=basis(e.ra.mean(),e.dec.mean())
  self.o=e0[['x','y','z']].to_numpy(float)
  self.O=g[['x','y','z']].to_numpy()
  self.t=g.tdb.to_numpy()
  self.b=basis(g.ra.values,g.dec.values)[:,:2]
  self.sigma=g.sigma.values
 def residual(self,Z):
  Z=np.atleast_2d(Z)
  x=self.o+Z[:,2,None]*unit(self.A[2]+Z[:,:2]@self.A[:2]/sec);v=Z[:,3:]@self.A/scale
  t=self.t-self.t0;dt=t
  for _ in range(3):
   delta=two(x,v,dt)-self.O
   dt=t+(Z[:,2,None]-norm(delta))/c
  return np.einsum('nij,knj->kni',self.b,unit(delta))*sec
 def fit(self,z0,free=True):
  fixed=lambda z:np.r_[z,0.] if not free else z
  def fun(z):return (self.residual(fixed(z))[0]/self.sigma[:,None]).ravel()
  def jac(z):
   dh=np.array([.001,.001,.00005,.00001,.00001,.00001])[:len(z)]
   Z=np.vstack([z+np.diag(dh),z-np.diag(dh)])
   if not free:Z=np.column_stack([Z,np.zeros(len(Z))])
   rr=(self.residual(Z)/self.sigma[None,:,None]).reshape(len(Z),-1)
   return ((rr[:len(z)]-rr[len(z):])/(2*dh[:,None])).T
  sol=least_squares(fun,z0 if free else z0[:5],jac=jac,x_scale='jac',max_nfev=65,bounds=([-999,-999,20,-12,-12,-7][:6 if free else 5],[999,999,100,12,12,7][:6 if free else 5]))
  return fixed(sol.x),sol
def run():
 data=pd.read_csv('comparison.csv');eu=data[data.tag.str.startswith('ECOS')]
 p=pd.read_csv('pairing.csv');res=[]
 for key,e in eu.groupby('tag'):
  proj=Model(e,e);z,_=proj.fit(np.array([0.,0.,42.,4.,-1.,0.]),False)
  for pair in p.itertuples():
   s=data[((data.tag==pair.i)&(data.utc<57452))|((data.tag==pair.j)&(data.utc>57453))]
   g=pd.concat([e,s],ignore_index=True);m=Model(g,e)
   state,sol=m.fit(z)
   r=norm(m.residual(state)[0])
   er,sr=np.sqrt((r[:len(e)]**2).mean()),np.sqrt((r[len(e):]**2).mean())
   delta=np.max(abs(np.array([pair.m1,pair.m2])-e.mag.mean()))
   radius=norm(m.o+state[2]*unit(m.A[2]+state[:2]@m.A[:2]/sec))
   bound=norm(state[3:])/scale<np.sqrt(2*GM/radius)
   res.append([key,pair.i,pair.j,len(s),delta,*state[2:],bound,sol.status,sol.nfev,2*sol.cost,len(g)*2-6,er,sr])
  print(key,flush=True)
 q=pd.DataFrame(res,columns='euclid march4 march7 n max_dmag range ve vn vr bound status steps chi2 dof euclid_rms subaru_rms'.split())
 q['scaled']=np.sqrt(q.chi2/q.dof)
 q=q.sort_values('scaled');q.to_csv('alternatives.csv',index=False)
 print(q.head(9).round(4).to_string(index=False))
if __name__=='__main__':
 import sys
 if '--build' in sys.argv:prepare()
 run()
