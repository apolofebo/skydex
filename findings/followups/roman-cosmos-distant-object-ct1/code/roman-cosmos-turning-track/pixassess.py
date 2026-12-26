import pandas as pd,numpy as np
from pathlib import Path
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.optimize import least_squares
def extract(data,write=False):
 t=pd.read_csv('two.csv').merge(pd.read_csv('affine.csv'),on='file')
 a=[];b=[];q=[]
 for i,v in t.iterrows():
  if write:
   name=Path(data)/(v.file[:31]+'.npz')
   if not name.exists():continue
   z=np.load(name)
   im=z['stamp'][20:101,20:101]
   b.append(im);q.append(dict(row=i,sha=str(z['sha'])))
  else:
   if i not in data:continue
   im=data[i]
  dx=v.x_psf-round(v.x_psf);dy=v.y_psf-round(v.y_psf)
  x=40+dx;y=40+dy
  p=np.arange(-36,37,3)
  u,w=np.meshgrid(p,p);ok=np.hypot(u,w)>5
  weight=gaussian_filter(im.astype(float),.77)
  ctrl=map_coordinates(weight,[w[ok]+y,u[ok]+x],order=1)
  core=map_coordinates(weight,[[y],[x]],order=1)[0]
  med=np.nanmedian(ctrl);mad=1.4826*np.nanmedian(abs(ctrl-med))
  score=(core-med)/mad
  yy,xx=np.mgrid[-3:4,-3:4]
  def residual(z):
   peak,xc,yc,width,sky=z
   return (peak*np.exp(-((xx-xc)**2+(yy-yc)**2)/(2*width**2))+sky-im[37:44,37:44]).ravel()
  p=least_squares(residual,[2*(core-med),0,0,.77,med],bounds=([0,-1.2,-1.2,.35,-np.inf],[np.inf,1.2,1.2,1.5,np.inf])).x
  east,north=np.array([[v.A,v.B],[v.C,v.D]])@[p[1]-dx,p[2]-dy]
  a.append([i,v.file,score,(ctrl>=core).sum(),len(ctrl),p[1],p[2],p[3],east,north])
 if write:
  np.savez_compressed('stamps.npz',image=np.array(b),index=[s['row'] for s in q])
  pd.DataFrame(q).to_csv('pixel_sha.csv',index=False)
 return pd.DataFrame(a,columns='row file score exceed trials xc yc width east north'.split())
def check():
 from readpixels import load
 a=extract(load())
 print(a.drop(columns='file').round(4).to_string(index=False))
 np.testing.assert_allclose(a[['score','east','north']],pd.read_csv('pix.csv')[['score','east','north']],atol=1e-5)
 return a
if __name__=='__main__':
 import sys
 if '--build' in sys.argv:extract('pixels',True).to_csv('pix.csv',index=False)
 check()
