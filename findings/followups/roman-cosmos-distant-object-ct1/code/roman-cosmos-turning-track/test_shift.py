from forecast import *
from scipy.optimize import least_squares
from orbit import xyz,states
use=np.array([150.21031,2.378197])
rows=[]
for key,obs in [('nominal',d),('time+1.5s',d.assign(mjd=d.mjd+1.5/86400)),('centroid',d.assign(ra_psf=d.ra,dec_psf=d.dec)),('f062',d[d.band=='f062']),('f158',d[d.band=='f158'])]:
 tt,ot=states(obs)
 def res(u):
  z=z_of_u(u)
  return ((predict(z,A,O[0],tt,ot,T[0])-xyz(obs.ra_psf.values,obs.dec_psf.values))@A[:2].T*sec).ravel()
 for vr in [-4,0,4]:
  z=fit(obs,vr)[0]
  u=u_of_z(z)
  def aug(du):
   w=np.r_[du,vr]
   return np.r_[res(w)/sigma,predict(z_of_u(w),A,O[0],ta,oa,T[0])[0]@aa[:2].T*sec/alert_sigma]
  h=np.array([.01,.01,.0001,.0001,.0001])
  def jac(w):
   return np.stack([(aug(w+q)-aug(w-q))/(2*step) for q,step in zip(np.diag(h),h)],axis=1)
  an=least_squares(aug,u[:5],jac=jac,x_scale='jac')
  final=z_of_u(np.r_[an.x,vr])
  xx,vv=make(final,A,O[0])
  dist=np.linalg.norm(xx+vv*(T[4]-T[0])-O[4])
  dr=aug(an.x)[-2:]*alert_sigma
  dd=aug(u[:5])[-2:]*alert_sigma
  b=jac(u[:5])[-2:]*alert_sigma@np.linalg.pinv(jac(u[:5])[:-2])
  val,vec=np.linalg.eigh(b@b.T)
  miss=abs(dd@vec[:,0])
  rows.append([key,vr,z[2],dist,*dd,miss,np.sqrt(val[0]),np.linalg.norm(dr),(an.fun**2).sum()-sum((res(u)/sigma)**2)])
df=pd.DataFrame(rows,columns='fit vr range_nov range_dec_if model_e model_n cross formal remaining delta_chi2'.split())
print(df.round(5).to_string(index=False))
df.to_csv('robust.csv',index=False,float_format='%.9f')
