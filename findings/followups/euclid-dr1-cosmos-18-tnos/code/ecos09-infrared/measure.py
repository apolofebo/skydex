"""Independent W84 image analysis. Predicted positions are held fixed."""
from psf import *
from scipy.signal import fftconvolve
from types import SimpleNamespace
import json,time
N=107;step=.25
U,V=np.meshgrid(np.arange(-N,N+1)*step,np.arange(-N,N+1)*step)
keep=(U*U+V*V>16)&(U*U+V*V<24**2)
def measure(f,r):
 m=json.load(open(f.with_suffix('.json')))
 if m['margin']<113:raise ValueError('edge')
 with fits.open(f) as h:
  im=h[1].data
  w=WCS(h[1].header)
  fw=h[1].header.get('FWHM',4.0)
  if not .7<fw<12:raise ValueError('fwhm')
  zp=h[0].header.get('MAGZERO',0)
  if not 22<zp<32:raise ValueError('no zeropoint')
  pt=np.array([r.pta,r.ptd]);scale=np.array([3600*np.cos(np.deg2rad(pt[1])),3600.])
  p=w.all_world2pix([pt],0)[0]
  mat=w.all_world2pix(pt+np.diag(1/scale),0)-p
  v,tpl,nref,sc=prof(im,w,SimpleNamespace(nm=f.stem,mjd=r.mjd),p,fw)
  p+=v[:2]; half=112
  x0,y0=np.rint(p).astype(int)-half
  img=im[y0:y0+2*half+1,x0:x0+2*half+1].astype(float)
  sig=mad(img)
  if not sig>0:raise ValueError('bad image')
  img=(img-np.nanmedian(img))/sig
  img=np.nan_to_num(img)
  filt=tpl-tpl.mean()
  score=fftconvolve(img,filt[::-1,::-1],mode='same')*sig/(filt**2).sum()
  xy=(p-[x0,y0]+np.c_[U.ravel(),V.ravel()]@mat).T[::-1]
  def proj(x):return map_coordinates(x,xy,order=3,cval=0).reshape(U.shape)
  sky=proj(img);a=proj(score);sd=mad(a[keep]);a=(a-np.median(a[keep]))/sd
  mag={'g':26.25,'r':25.55,'i':25.30}[r.band]
  wt=10**((zp-mag)*.4)/sd
  if not .015<wt<4:raise ValueError(('weight',wt))
  if sc>.18:raise ValueError('bad stars')
  stats=dict(**m,proposal=r.proposal,exposure=r.exposure,ref=int(nref),scatter=sc,dx=v[0],dy=v[1],seeing=fw*v[2]*.263,magzero=zp,rms=sd,weight=wt,raw=a[N,N],**{k:getattr(r,k)for k in ['pc0a','pc0d','pc1a','pc1d']})
  return stats,a,sky
def work(d):
 for f in sorted(Path('cache').glob('*.fits')):
  b=Path('pix',f.stem)
  if b.with_suffix('.json').exists() or b.with_suffix('.fail').exists() or f.stat().st_size<1e6:continue
  try:
   r=d.loc[f.stem]
   a,q,u=measure(f,r)
   np.savez(b,q=q.astype(np.float32),u=u.astype(np.float32))
   b.with_suffix('.json').write_text(json.dumps(a))
   print(f.stem,r.band,round(a['seeing'],2),round(a['weight'],2),round(a['raw'],2),flush=True)
  except Exception as e:
   print(f.stem,'fail',str(e)[:120],flush=True)
   b.with_suffix('.fail').write_text(str(e))
