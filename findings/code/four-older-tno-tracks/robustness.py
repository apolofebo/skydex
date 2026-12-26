"""Test nightly systematic offsets, the S3 count discrepancy, and reliance on a previously listed tag."""
from results import *
def correlated(S,take,floor):
 day=np.floor(q.mjd.values[take])
 L=np.linalg.cholesky(np.diag(q.sigma.values[take]**2)+floor**2*(day[:,None]==day[None,:]))
 T=np.linalg.inv(L)
 def fn(s):return (T@res(s)[take]).ravel()
 s=S.copy()
 eps=np.array([1e-6]*3+[2e-10]*3)
 for j in range(20):
  J=np.stack([(fn(s+h)-fn(s-h))/2 for h in np.diag(eps)],axis=1)
  change=np.linalg.lstsq(J,-fn(s),rcond=1e-12)[0]*eps
  s+=change
  if np.linalg.norm(change[:3])<1e-8:break
 def a(z):return elements(z)['a']
 grad=np.array([(a(s+h)-a(s-h))/2 for h in np.diag(eps)])
 return s,np.linalg.norm(grad@np.linalg.pinv(J))
def stress(write=False):
 rows=[]
 for t in pd.read_csv('initial.csv').itertuples():
  name=t.fmg_name
  S=np.array([t.x,t.y,t.z,t.vx,t.vy,t.vz])
  f=(q.name==name).values;primary=f&(q.source=='HSC').values;itf=f&~primary
  checks=[('none',None,g) for g in [0.,.05,.1,.2]]
  if name=='FMG1540':checks.extend((q.label[i],i,.1) for i in np.flatnonzero(primary))
  if name=='FMG1503':checks.append(('55C1087',-1,.1))
  for label,i,floor in checks:
   use=f.copy()
   if i is not None:
    if i<0:use &= q.label.values!=label
    else:use[i]=False
   u,su=correlated(S,primary&use,floor)
   w,sw=correlated(S,use,floor)
   rows.append([name,label,floor,use.sum(),elements(u)['a'],elements(w)['a'],su,sw,su/sw,rms(res(w)[use]),rms(res(w)[f&~use]) if i is not None else np.nan])
 x=pd.DataFrame(rows,columns='name omit shared_sigma count a0 a1 sigma_a0 sigma_a1 gain joint excluded'.split())
 if write:x.to_csv('stress.csv',index=False,float_format='%.10g')
 print(x[x.shared_sigma.eq(.1)].round(4).to_string(index=False))
 return x
if __name__=='__main__':stress(True)
