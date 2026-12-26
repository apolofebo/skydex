from binary import *
from scipy.signal import find_peaks
from scipy.spatial import cKDTree
def scan(nshuffle=0,top=75):
 rng=np.random.default_rng(976)
 N=nshuffle+1
 offset=obs@np.r_[.81,-.586]*d/79
 val=np.zeros((N,11))
 for j in range(N):val[j,clear]=offset[clear] if not j else rng.permutation(offset[clear])
 err=np.where(np.isin(np.arange(11),clear),sigma,48.).astype(float);err[5]=1e9
 y=val/err
 f=np.arange(1/40,1/1.8,.000003)
 table=[];low=np.full(N,1e8)
 for fr in np.array_split(f,100):
  u=2*np.pi*fr[:,None]*(t-epoch)
  G=np.stack([np.cos(u),np.sin(u)],axis=2)/err[None,:,None]
  A=np.linalg.pinv(G)
  coeff=A@y[0]
  if nshuffle:
   # Solve normal equations for all shuffles with precomputed pseudoinverses.
   a=A[:,0]@y.T;b=A[:,1]@y.T
   U=G[:,:,0]@y.T;V=G[:,:,1]@y.T
   z=(y*y).sum(1)[None,:]-a*U-b*V
   low=np.minimum(low,z.min(0))
  err2=np.sum(((G@coeff[:,:,None])[:,:,0]-y[0])**2,axis=1)
  table.append(np.c_[err2,1/fr,coeff])
 F=np.vstack(table)
 L=F[find_peaks(-F[:,0])[0]]
 if nshuffle:
  pd.DataFrame({'trial':np.arange(N),'min_score':low}).to_csv('shuffle.csv',index=False)
  print('scrambled as good',sum(low[1:]<=low[0]),'of',nshuffle,'real',low[0],flush=True)
 return L[L[:,0].argsort()[:top]]
def solve():
 sols=[]
 for c,p,co,si in scan(255,140):
  for s in [1,-1]:
   init=[p,np.clip(np.hypot(co,si)*57,3500,23000),-.625 if s==1 else np.pi-.625,0,np.arctan2(-si,co)+(np.pi if s==-1 else 0)]
   y=fit(init)
   sols.append(y)
 sol=np.array(sorted(sols,key=lambda z:z[0]))
 x=pd.DataFrame(sol,columns='score period_day a_km angle_rad cos_i phase_rad'.split())
 x['mass_1e20kg']=mass(x.a_km,x.period_day)
 x.to_csv('circular.csv',index=False,float_format='%.12g')
 print(x.head(10).round(4).to_string(index=False),flush=True)
 return sol
def tests(sol):
 trial=[];refl=pd.read_csv('rotate.csv')[['east','north']].values
 for i,q0 in enumerate(sol[:24]):
  ini=q0[1:]
  for tag,idx,use,cen,err in [('reflected',clear,True,refl,sigma),('equal',clear,True,obs,np.full(11,7.)),('no_limits',clear,False,obs,sigma),('eccentric',clear,True,obs,sigma),('sixth_2018',np.r_[clear,5],True,obs,sigma)]+[(a.visit[j],clear[clear!=j],True,obs,sigma) for j in clear]:
   x0=np.r_[ini,0.,0.] if tag=='eccentric' else ini
   z=fit(x0,idx,use,cen,err)
   test=np.setdiff1d(clear,idx)
   dr=np.linalg.norm(orbit(z[1:])[test]-obs[test]) if len(test)>0 else np.nan
   trial.append([i,tag,z[0],z[1],z[2],mass(z[2],z[1]),np.linalg.norm(z[6:]),dr])
 tr=pd.DataFrame(trial,columns='solution test score period_day a_km mass_1e20kg eccentricity omitted_mas'.split())
 tr.to_csv('variants.csv',index=False,float_format='%.10g')
 print(tr[tr.solution==0].round(4).to_string(index=False))
 print(tr.loc[tr.groupby('test').score.idxmin()].round(4).to_string(index=False))
if __name__=='__main__':tests(solve())
