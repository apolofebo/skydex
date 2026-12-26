from start import *
from run import elements,sim
def evaluate(x,t0,func):
 h=np.array([3e-8]*3+[3e-10]*3)
 return np.stack([(func(t0,x+step)-func(t0,x-step))/(2*delta) for step,delta in zip(np.diag(h),h)],axis=-1)
def nominal():
 t0,x=starts['u24112b'];d=data.query('tracklet=="u24112b"')
 err=d[['sigma_east_as','sigma_north_as']].values
 fun=obs(d)
 y=fun(t0,x)
 D=evaluate(x,t0,fun)
 vals=[]
 for label,N in [('core',10),('extended',12)]:
  p=x.copy()
  for i in range(3 if N>10 else 1):
   J=(D[:N]/err[:N,:,None]).reshape(-1,6)
   dx=np.linalg.lstsq(J,-(fun(t0,p)[:N]/err[:N]).flatten(),rcond=None)[0]
   if N>10:p+=dx
  L=np.linalg.cholesky(np.linalg.inv(J.T@J))
  print(label,dx, 'radial rms',np.sqrt(np.mean(norm(fun(t0,p)[:N])**2)),flush=True)
  vals.append([label,t0,p,L])
 vals.append(['U1',starts['S2023U1'][0],starts['S2023U1'][1],np.linalg.cholesky(np.array(z['covariance_state']))])
 results=[]
 for label,t0,p,L in vals:
  def go(t0,x):return propagate(t0,x,np.array([t]))[0]
  q0=go(t0,p)
  e=evaluate(p,t0,go)@L
  print(label,convert(q0[None,:])[:,:4],np.linalg.norm((convert(q0+e.T)[:,3]-convert(q0-e.T)[:,3])*.5),flush=True)
  for j,row in enumerate(np.vstack([q0,e.T])):results.append([label,j,*row])
 pd.DataFrame(results,columns='fit row x y z vx vy vz'.split()).to_csv('basis.csv',index=False,float_format='%.16g')
if __name__=='__main__':nominal()
