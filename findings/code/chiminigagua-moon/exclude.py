from nodip import *
from scipy.signal import find_peaks
from scipy.spatial import cKDTree
def scan(nshuffle=0,top=75):
 rng=np.random.default_rng(976)
 N=nshuffle+1
 offset=obs@np.r_[.81,-.586]*d/79
 val=np.zeros((N,11))
 for j in range(N):val[j,clear]=offset[clear] if not j else rng.permutation(offset[clear])
 err=np.where(np.isin(np.arange(11),clear),sigma,48.).astype(float);err[[5,7]]=1e9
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
 for c,p,co,si in scan(0,220):
  for s in [1,-1]:
   init=[p,np.clip(np.hypot(co,si)*57,3500,23000),-.625 if s==1 else np.pi-.625,0,np.arctan2(-si,co)+(np.pi if s==-1 else 0)]
   y=fit(init)
   sols.append(y)
 sol=np.array(sorted(sols,key=lambda z:z[0]))
 x=pd.DataFrame(sol,columns='score period_day a_km angle_rad cos_i phase_rad'.split())
 x['mass_1e20kg']=mass(x.a_km,x.period_day)
 x.to_csv('excluded.csv',index=False,float_format='%.12g')
 print(x.head(10).round(4).to_string(index=False),flush=True)
 return sol

if __name__=='__main__':
 sol=solve()
 for z in sol[:9]:
  q=orbit(z[1:]);print(z[0].round(1),z[1].round(4),np.linalg.norm(q[7])*d[7]*AU/MAS)
