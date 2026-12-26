"""Optional image remeasurement after running replay.py --refit."""
import os, sys, json, hashlib, io, warnings
from pathlib import Path
import requests, pandas as pd, numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter,map_coordinates
os.chdir(Path(__file__).resolve().parent)
from orbit import *
warnings.simplefilter('ignore')
def load(target,record):
    if not target.exists():
        response=requests.get(record.url,timeout=180)
        response.raise_for_status()
        data=response.content
        if not data.startswith(b'SIMPLE'):raise ValueError(record.url)
        target.write_bytes(data)
    if hashlib.sha256(target.read_bytes()).hexdigest()!=record.sha256:
        raise ValueError('Changed archive product '+target.name)
def cent(img,x,y,fw):
 n=10;m=int(np.round(x));o=int(np.round(y))
 if min(m,o,img.shape[0]-o,img.shape[1]-m)<=n:return [np.nan]*7
 p=img[o-n:o+n+1,m-n:m+n+1].astype(float)
 X,Y=np.meshgrid(np.arange(m-n,m+n+1)-x,np.arange(o-n,o+n+1)-y)
 p-=np.nanmedian(p);err=1.4826*np.nanmedian(abs(p))
 if not np.isfinite(p).all() or err==0:return [np.nan]*7
 width=fw/2.355
 init=[0.,0.,1.,np.max(p[np.hypot(X,Y)<3]),0.]
 def calc(z):
  dx,dy,rel,amp,level=z
  return (amp*np.exp(-.5*((X-dx)**2+(Y-dy)**2)/(width*rel)**2)+level-p).ravel()/err
 fit=least_squares(calc,init,bounds=([-4,-4,.55,-np.inf,-np.inf],[4,4,1.75,np.inf,np.inf]))
 dx,dy,rel,amp,bg=fit.x
 return [x+dx,y+dy,np.hypot(dx,dy),rel,amp/err,amp*np.sqrt(np.pi)*width*rel/err,np.std(fit.fun)]
def refs(fname):
 t=[x for x in fname.read_text().splitlines() if not x.startswith('#') and x.strip()]
 return pd.read_csv(io.StringIO('\n'.join(t[:1]+t[3:])),sep='\t',dtype=str).apply(pd.to_numeric,errors='coerce')
def calib(w,im,r):
 ga=refs(Path('refs')/(r.nm[:10]+'.tsv'))
 g=ga[(ga.RUWE<1.4)&(ga.Gmag>=16)&np.isfinite(ga.pmRA)]
 dt=(r.mjd-57388.5)/365.25
 ra=g.RA_ICRS+g.pmRA*dt/3600000/np.cos(np.radians(g.DE_ICRS))
 dec=g.DE_ICRS+g.pmDE*dt/3600000
 pp=w.all_world2pix(np.c_[ra,dec],0)
 st=[]
 for ((x,y),iid) in sorted(zip(pp,g.index),key=lambda z:np.hypot(z[0][0]-r.x,z[0][1]-r.y)):
  if np.hypot(x-r.x,y-r.y)>1120 or not (12<x<im.shape[1]-12 and 12<y<im.shape[0]-12):continue
  if len(st)>=70:break
  xx,yy,d,rel,pk,sn,sc=cent(im,x,y,r.fw)
  if d<4 and sn>15 and .6<rel<1.45 and pk<400 and sc<6:
   st.append([x,y,xx-x,yy-y])
 st=np.array(st)
 if len(st)<4:return np.zeros(2),0,np.nan
 vals=st[:,2:]
 keep=norm(vals-np.median(vals,0))<1.
 for _ in range(2):
  center=np.median(vals[keep],axis=0);d=norm(vals-center);keep=d<max(.15,3.*np.median(d[keep]))
 y=vals[keep]
 return np.median(y,axis=0),len(y),np.sqrt(np.mean((y-np.median(y,axis=0))**2))*.263
def sigma_measure(im,w,r,offset,sky):
 x,y=w.all_world2pix(sky[None,:],0)[0]+offset
 if min(x,y,2046-x,4094-y)<12:return []
 rng=np.random.default_rng(790)
 # identical sky translations kept across nights
 a=rng.uniform(0,np.pi*2,1023);radius=np.sqrt(rng.uniform(5**2,18**2,1023))
 shifts=np.c_[np.cos(a)*radius/np.cos(np.radians(sky[1])),np.sin(a)*radius]/3600
 uv=w.all_world2pix(sky+np.vstack(([0.,0.],shifts)),0)+offset
 x0=max(int(x)-114,0);y0=max(int(y)-114,0)
 sub=im[y0:int(y)+114,x0:int(x)+114].astype(float)
 sub[~np.isfinite(sub)]=np.nanmedian(sub)
 sig=np.clip(r.fw/2.355,1.3,3.3)
 sm=gaussian_filter(sub,sig)-gaussian_filter(sub,6*sig)
 z=(sm-np.median(sm))/(1.4826*np.median(abs(sm-np.median(sm))))
 return map_coordinates(z,[uv[:,1]-y0,uv[:,0]-x0],order=1,mode='constant',cval=np.nan)

def main():
    link=Path('positions.csv').exists()
    d=pd.read_csv('pixels.csv' if link else '2025LK15-measure.csv')
    pred=np.array(json.loads(Path('prediction.json').read_text()))
    tab=pd.read_csv('decam.csv').set_index('nm')
    out=[]
    zscores=[]
    for _,r in d.iterrows():
        p=Path('detectors')/r.file
        p.parent.mkdir(exist_ok=True)
        load(p,tab.loc[p.stem])
        with fits.open(p) as h:
            header=h[0].header
            mid=Time(header['DATE-OBS']).mjd+header['EXPTIME']/172800
            assert abs(mid-r.mjd)<1.e-7
            w=WCS(h[1].header)
            image=h[1].data
            t,obspos=setup(pd.DataFrame([dict(mjd=mid,site='W84')]))
            sky=np.array(angles(direction(pred,t,obspos)))[:,0]
            r.x,r.y=w.all_world2pix(sky[None],0)[0]
            sh,n,err=calib(w,image,r)
            xx,yy,dist,ratio,pk,sn,scatter=cent(image,r.x+sh[0],r.y+sh[1],r.fw)
            ra,dec=w.all_pix2world([[xx-sh[0],yy-sh[1]]],0)[0]
            zscores.append(sigma_measure(image,w,r,sh,sky))
            out.append([r.nm,n,err,ra,dec,dist,ratio,sn])
    q=pd.DataFrame(out,columns='image nref scatter ra dec pixels ratio proxy'.split())
    q.to_csv('rechecked.csv',index=False)
    print(q.to_string(index=False))
    print('Largest difference in degrees from archived centroids',np.abs(q[['ra','dec']].values-d[['ra','dec']].values).max())
    if link:
        for r in pd.read_csv('cfmanifest.csv').itertuples():
            if r.bytes:load(Path('additional')/('2015FF490_'+r.image[:-3]),r)
        import cftest,cfpeaks
        cftest.collect()
        cfpeaks.run()
    else:
        z=pd.DataFrame(zscores)
        day=d.mjd.astype(int)
        v=z[day<59580].groupby(day).median().clip(-6,6).mean()
        print('Response at predicted location and largest shifted control',v.iloc[0],v.iloc[1:].max())
if __name__=='__main__':main()
