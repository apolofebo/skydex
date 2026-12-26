"""Compare conditional prediction ellipses at the same dates, including correlated nightly errors."""
from robustness import *
from orbit import eng,sec,z
dates=pd.read_csv('observer2027.csv')
planets=np.vstack([z['planet'],np.loadtxt('planets2027.csv',delimiter=',')])
hi=z['lo']+(len(planets)-1)//2
def project(s):
 out=np.zeros((len(dates),3))
 eng(np.ascontiguousarray(s),z['step'],z['lo'],hi,planets,z['gm'],len(dates),np.ascontiguousarray(dates.time),np.ascontiguousarray(dates[['observer_x','observer_y','observer_z']]),out)
 return out
def ellipse(initial,mask,shared):
 s,_=correlated(initial,mask,shared)
 t=np.floor(q.mjd.values[mask])
 L=np.linalg.cholesky(np.diag(q.sigma.values[mask]**2)+shared**2*(t[:,None]==t))
 eps=np.diag([1.e-6]*3+[2.e-10]*3)
 J=np.stack([np.linalg.solve(L,(res(s+h)-res(s-h))[mask]).ravel()/2 for h in eps],axis=1)
 y=project(s)
 a=np.arctan2(y[:,1],y[:,0])
 east=np.c_[-np.sin(a),np.cos(a),0*a]
 north=np.cross(y,east)
 basis=np.stack([east,north],axis=1)
 D=np.stack([(project(s+h)-project(s-h))*sec/2 for h in eps],axis=-1)
 B=basis@D@np.linalg.pinv(J)
 F=B@np.swapaxes(B,1,2)
 sig,U=np.linalg.eigh(F)
 # East of north, modulo a half turn.
 pa=np.degrees(np.arctan2(U[:,0,1],U[:,1,1]))%180
 return np.c_[np.degrees(a)%360,np.degrees(np.arcsin(y[:,2])),np.sqrt(sig[:,1]),np.sqrt(sig[:,0]),pa],y
def predict(write=False):
 rows=[]
 for r in pd.read_csv('initial.csv').itertuples():
  S=np.array([r.x,r.y,r.z,r.vx,r.vy,r.vz])
  f=(q.name==r.fmg_name).values
  primary=f&(q.source=='HSC').values
  for h in [0.,.1,.2]:
   a,X=ellipse(S,primary,h)
   b,Y=ellipse(S,f,h)
   for j in np.flatnonzero(dates.name==r.fmg_name):
    rows.append([r.fmg_name,dates.day[j],h,*a[j],*b[j],np.linalg.norm(X[j]-Y[j])*sec,a[j,2]/b[j,2]])
 d=pd.DataFrame(rows,columns='name day shared ra0 dec0 major0 minor0 pa0 ra1 dec1 major1 minor1 pa1 shift ratio'.split())
 if write:d.to_csv('predictions.csv',index=False,float_format='%.12g')
 print(d[d.shared==.1][['name','day','ra1','dec1','major0','major1','shift','ratio']].round(4).to_string(index=False))
 return d
if __name__=='__main__':predict(True)
