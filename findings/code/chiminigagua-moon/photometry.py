"""Visit photometry. Keep even the exposures visibly hit by particles."""
import numpy as np,pandas as pd
from pathlib import Path
def get():
 d=pd.read_csv('used.csv');u=d[d.visit.str.startswith('ifoo')]
 f=np.load('cube.npy')[u.index]
 h=pd.read_csv('reserve.csv');g=np.load('reserve.npy')
 A=np.concatenate([f.reshape(5,4,77,77),g[:,None,:,:]],axis=1)
 rows=[]
 for i,k in enumerate(h.visit):
  q=u[u.visit==k]
  for j,r in enumerate(q.itertuples()):rows.append([r.id,k,r.mjd,j+1,r.px+38,r.py+38])
  r=h.iloc[i];rows.append([r.id,k,r.mjd,5,r.cx,r.cy])
 return A,rows
def native(row,R):
 h=np.load('images/'+row[0]+'.npz')
 a=h['im'].astype(float)/h['exptime']
 x,y=row[4:6]
 Y,X=np.mgrid[:77,:77]
 r=np.hypot(X-x,Y-y)
 ap=np.zeros_like(r)
 for i in (np.arange(8)+.5)/8-.5:
  for j in (np.arange(8)+.5)/8-.5:ap+=(np.hypot(X-x+i,Y-y+j)<=R)/64
 sky=np.median(a[(r>20)&(r<31)])
 return np.sum((a-sky)*ap)
def run():
 A,rows=get()
 Y,X=np.mgrid[-38:39,-38:39];R=np.hypot(X,Y)
 a=A.copy()
 a-=np.median(a[:,:,(R>20)&(R<31)],axis=-1)[:,:,None,None]
 out=[]
 for r in [5,6,7,8,9,10,11,12,14,18]:
  vals=np.sum(a[:,:,R<=r],axis=-1)
  for l,v in zip(rows,vals.ravel()):
   out.append([*l,r,v,native(l,r)])
 pd.DataFrame(out,columns='id visit mjd exposure x y radius aligned native'.split()).to_csv('light.csv',index=False,float_format='%.12g')
def ratios(data):
 vs=np.loadtxt('sun.csv',delimiter=',');rs=np.linalg.norm(vs,axis=1)[-5:]
 dist=np.linalg.norm(pd.read_csv('view48.csv')[['x','y','z']].values,axis=1)[-5:]
 scale=((rs*dist)/(rs[1]*dist[1]))**2
 out=[]
 for r,g in data.groupby('radius'):
  for col in ['aligned','native']:
   u=g[col].values.reshape(5,5)*scale[:,None]
   z=u/np.median(u[[0,2,3]],axis=0)
   out.append([r,col,*np.median(z,axis=1),*z[1],np.median(z[1,:4]),np.median(u[1])/np.median(u[[0,2,3]])])
 return pd.DataFrame(out,columns='radius method v1 v2 v3 v4 v5 f1 f2 f3 f4 f5 subarray simple'.split())
if __name__=='__main__':
 run();s=ratios(pd.read_csv('light.csv'))
 print(s[s.method=='native'].round(4).to_string(index=False))
 s.to_csv('apertures.csv',index=False,float_format='%.10g')
