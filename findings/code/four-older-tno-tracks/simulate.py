"""Nonlinear parametric refit check on FMG1540 at a fixed common nightly scatter."""
from forecast import *
import orbit

def mc(write=False,N=256):
 idx=dates.index[(dates.name=='FMG1540')&(dates.day=='2027-09-20')][0]
 row=pd.read_csv('initial.csv').query('fmg_name=="FMG1540"').iloc[0]
 S=row[['x','y','z','vx','vy','vz']].to_numpy(float)
 rng=np.random.default_rng(72635)
 f=(q.name=='FMG1540').values
 day,code=np.unique(np.floor(q.mjd.values),return_inverse=True)
 noise=rng.standard_normal((N,len(q),2))*q.sigma.values[None,:,None]+.1*rng.standard_normal((N,len(day),2))[:,code]
 out=[]
 for label,mask in [('HSC',f&(q.source=='HSC').values),('joint',f)]:
  nom,_=correlated(S,mask,.1)
  ref=project(nom)[idx]
  a=np.arctan2(ref[1],ref[0])
  E=np.array([-np.sin(a),np.cos(a),0.])
  basis=np.stack([E,np.cross(ref,E)])
  # Fits to perturbed observed coordinates, preserving the original residuals.
  old=orbit.c0.copy()
  try:
   for trial,draw in enumerate(noise):
    orbit.c0[:]=old+(draw[:,0,None]*orbit.e+draw[:,1,None]*orbit.n)/sec
    s,_=correlated(nom,mask,.1)
    v=(project(s)[idx]-ref)*sec
    out.append([label,trial,elements(s)['a'],*(basis@v),rms(res(s)[mask])])
  finally:orbit.c0[:]=old
 x=pd.DataFrame(out,columns='fit trial a east north rms'.split())
 if write:x.to_csv('resampling.csv',index=False,float_format='%.10g')
 for name,y in x.groupby('fit'):
  print(name,'a',y.a.std(),y.a.min(),y.a.max(),'major sim',np.sqrt(np.linalg.eigvalsh(y[['east','north']].cov())[-1]),'max fit RMS',y.rms.max())
 return x
if __name__=='__main__':mc(True)
