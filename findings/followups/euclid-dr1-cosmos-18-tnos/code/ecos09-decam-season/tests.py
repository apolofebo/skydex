"""Exploratory two-mode scan with translated and night-randomized controls."""
from scan import *
from scipy.stats import binomtest
import hashlib
dates=[('search','2025-11-01','2026-03-22'),('late','2026-03-28','2026-07-01'),('early','2025-01-20','2025-03-31')]
candidate=np.array([.4,-1.8])
def mesh(p=2):
 x,y=np.mgrid[-p:p+.01:.20,-p:p+.01:.20];k=x*x+y*y<=p*p
 return x[k],y[k]
def offsets():
 e=np.arange(-10,10.01,1.);a,b=np.meshgrid(e,e);i=(a*a+b*b>=9)&(a*a+b*b<105)
 return np.r_[0,a[i]],np.r_[0,b[i]]
def stat(r):
 m=np.nanmedian(r[...,1:],axis=-1,keepdims=True)
 g=np.nanmedian(np.abs(r[...,1:]-m),axis=-1,keepdims=True)*1.4826
 return (r-m)/g
def nightdraws(a,b,n=10000,seed=908701):
 # dimensions night,track,control
 m=a.sum(axis=0)/np.sqrt(b.sum(axis=0))
 off=np.nanmedian(m[:,1:],axis=1)
 scale=np.nanmedian(abs(m[:,1:]-off[:,None]),axis=1)*1.4826
 ix=np.arange(len(a))[None,:];rng=np.random.default_rng(seed)
 v=a.transpose(0,2,1).astype('f4');h=b.transpose(0,2,1).astype('f4')
 best=[]
 for g in np.array_split(np.arange(n),n//100):
  rr=rng.integers(1,a.shape[2],size=(len(g),len(a)))
  top=v[ix,rr].sum(axis=1);low=h[ix,rr].sum(axis=1)
  best.extend(np.nanmax((top/np.sqrt(low)-off)/scale,axis=1))
 return np.array(best)
def search(d,q,full=False,p=2):
 x,y=mesh(p);a,b=offsets()
 days,idx=np.unique(d.date.values,return_inverse=True)
 aa=np.zeros((len(days),len(x),len(a)));bb=np.zeros_like(aa)
 for g in np.array_split(np.arange(len(a)),8):
  r=project(d,q,x,y,a[g],b[g])
  r[np.abs(r)>4]=np.nan
  for j in range(len(days)):
   m=idx==j;w=d.w.values[m]
   i=np.einsum('i,ijk->jk',w,np.nan_to_num(r[m]).clip(-2,2))
   c=np.einsum('i,ijk->jk',w*w,np.isfinite(r[m]))
   aa[j][:,g]=i;bb[j][:,g]=c
 r=aa.sum(axis=0)/np.sqrt(bb.sum(axis=0));z=stat(r)
 peak=np.nanmax(z,axis=0);k=np.nanargmax(z[:,0]);j0=np.argmin(x*x+y*y)
 print('Search',len(d),len(days),'nights',len(x),'tracks','peak',x[k],y[k],peak[0],'nom',z[j0,0],'exceed',sum(peak[1:]>=peak[0]),'second',max(peak[1:]),'positive',sum(aa[:,k,0]>0),flush=True)
 if full:
  draws=nightdraws(aa,bb)
  print('night shifts',len(draws),'exceed',sum(draws>=peak[0]),'quantiles',np.quantile(draws,[.5,.9,.99,.999]),flush=True)
  pd.DataFrame(dict(maximum=draws)).round(6).to_csv('nightmax.csv',index=False)
  pd.DataFrame(dict(day=days,weighted=aa[:,k,0],squared=bb[:,k,0])).to_csv('nights.csv',index=False)
  # Offset scans are stored in response units, before empirical standardization
  g=pd.DataFrame(np.rint(r*10000).astype(int))
  g.insert(0,'pc2',np.round(y,2));g.insert(0,'pc1',np.round(x,2))
  for h,j in enumerate(np.array_split(np.arange(len(g)),2)):
   g.iloc[j].to_csv('response'+str(h)+'.csv',index=False)
  pd.DataFrame(dict(east=a,north=b,max_score=peak)).to_csv('controls.csv',index=False)
  pd.DataFrame(dict(pc1=x,pc2=y,z=z[:,0],raw=r[:,0])).to_csv('scores.csv',index=False)
 return z
def fixed(d,q,label):
 a,b=offsets();x=np.array([.4,0]);y=np.array([-1.8,0])
 r=project(d,q,x,y,a,b);s=sumz(r,d.w.to_numpy());z=stat(s)
 p=r[:,0,0];u=d.w.to_numpy()*np.clip(np.where(abs(p)<=4,p,0),-2,2)
 v=d.groupby('date').size();w=pd.Series(u).groupby(d.date.to_numpy()).sum()
 print(label,len(d),len(w),'exp',round(np.linalg.norm(d.w),2),'S',np.round(z[:,0],3),'exceed',sum(z[0,1:]>=z[0,0]),'nights+',sum(w>0),'med sep',round(np.median(np.hypot(d.pc0a*.4-d.pc1a*1.8,d.pc0d*.4-d.pc1d*1.8)),2),flush=True)
 return r
def run():
 d,q=data();u=(d.bad<=.08)
 m=d[u&d.date.between(*dates[0][1:])]
 search(m,q[m.index],True)
 for k in ['band','proposal']:
  for key,g in m.groupby(k):fixed(g,q[g.index],key)
 for i,g in enumerate(np.array_split(np.unique(m.date),3)):
  w=m[m.date.isin(g)];fixed(w,q[w.index],i)
if __name__=='__main__':run()
