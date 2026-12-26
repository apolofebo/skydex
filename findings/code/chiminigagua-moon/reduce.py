import numpy as np,pandas as pd
from pathlib import Path
from scipy.ndimage import shift,maximum_filter,gaussian_filter,median_filter
from scipy.optimize import least_squares
def norm(x):return np.linalg.norm(x,axis=-1)
def gauss(im,x0,y0,s=2.9):
 y,x=np.indices(im.shape)
 k=(np.hypot(x-x0,y-y0)<s);x=x[k]-x0;y=y[k]-y0;w=im[k];m=w.max()
 def fn(u):
  a,b,r,z,sky=u
  return (z*np.exp(-((x-a)**2+(y-b)**2)/(2*r*r))+sky-w)
 g=least_squares(fn,[0,0,.84,max(m,0),np.median(w)],bounds=([-1.6,-1.6,.54,0,-np.inf],[1.6,1.6,1.6,np.inf,np.inf]),loss='soft_l1',f_scale=max(m*.04,4))
 a,b,r,z,sky=g.x
 return x0+a,y0+b,r,z,np.sqrt(np.mean(g.fun**2))
def load():
 A=[];cube=[]
 for p in sorted(Path('images').glob('*.npz')):
  h=np.load(p);w=h['im'].astype(float);w-=np.median(w)
  if h['band'].item()!='F350LP' or (p.stem.startswith('ifoo') and h['x']>500):continue
  U=gaussian_filter(median_filter(w,3),.7)
  cen=38;wd=24
  val=U[cen-wd:cen+wd+1,cen-wd:cen+wd+1]
  z,y,x=0,0,0
  for a,b in np.argwhere((maximum_filter(val,5)==val)&(val>h['exptime']*.45)):
   g=gauss(w,b+cen-wd,a+cen-wd)
   xx,yy,r,m,er=g
   sc=m/max(er,22)/(1+(r-.85)**2*4)
   if sc>z:z,y,x=sc,yy,xx
  if z==0:print('Missing',p.stem);continue
  s=shift(w,[cen-y,cen-x],order=3)
  cube.append(s)
  A.append([p.stem,p.stem[:6],h['mjd'].item(),int(h['exptime']),x-cen,y-cen,z,*h['cd'].flatten(),s[cen,cen],h['sha256'].item()])
 tab=pd.DataFrame(A,columns='id visit mjd seconds px py score xx xy yx yy peak sha'.split())
 return tab,np.array(cube)
def det(a):
 r=gaussian_filter(a,.69)-gaussian_filter(a,1.9)
 y,x=np.mgrid[-38:39,-38:39]
 p=np.argwhere((np.hypot(x,y)>4.0)&(np.hypot(x,y)<24)&(r==maximum_filter(r,5)))
 return sorted([(round(r[i,j],2),int(j-38),int(i-38)) for i,j in p],reverse=True)[:5]
