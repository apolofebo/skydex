"""Remove a freely varying but time-independent sky from repeated observations."""
from inspect_flux import *
from scipy.fft import fft2,ifft2,fftshift,ifftshift
import hashlib,os
B=80
ix,iy=np.meshgrid(np.arange(-B,B+1),np.arange(-B,B+1))
spacing=.263
shape=ix.shape
a,b=offsets()
def fft(z):return fft2(ifftshift(z,axes=(-1,-2)))
def inv(t):return fftshift(ifft2(t).real,axes=(-1,-2))
def interp(z,u,v):return map_coordinates(z,[B+v/spacing,B+u/spacing],order=1)
def cut(h,mid,nm,mjd):
 im=h[1].data
 w=WCS(h[1].header)
 s=np.array([3600*np.cos(np.radians(mid[1])),3600])
 uv=w.all_world2pix([mid],0)[0];L=w.all_world2pix(mid+np.diag(1/s),0)-uv
 if min(*uv,*(np.array(im.shape[::-1])-uv))<=110:raise ValueError('edge')
 fw=h[1].header.get('FWHM',4.0)
 v,tpl,n,sc,zp=prof(im,w,SimpleNamespace(nm=nm,mjd=mjd),uv,fw)
 if sc>.18:raise ValueError('astrometry')
 center=uv+v[:2];m,j=np.rint(center).astype(int)
 cell=im[j-100:j+101,m-100:m+101].astype(float)
 noise=mad(cell)
 if not noise>0:raise ValueError('noise')
 # Eastern offsets increase with x, north with y.
 xy=np.c_[ix.ravel(),iy.ravel()]@L*spacing
 pixels=(xy+(center-np.rint(center))+100).T[::-1]
 d=map_coordinates(np.nan_to_num((cell-np.nanmedian(cell))/noise),pixels,order=3).reshape(shape)
 t=map_coordinates(tpl,(xy+10).T[::-1],order=3).reshape(shape);t/=t.sum()
 return dict(nref=int(n),sc=sc,dx=v[0],dy=v[1],sky_sigma=noise,zp=zp,seeing=fw*v[2]*.263),d,t
def prep():
 p=Path('patch');p.mkdir(exist_ok=True)
 g=pd.read_csv('tracks.csv');g=g[g.date.between('2024-01','2024-03')].copy()
 off=pd.read_csv('febcontrol.csv')
 for i,r in pd.concat([g,off],ignore_index=True).iterrows():
  jan=r.date.startswith('2024-01')
  root='cache' if r.date.startswith('2024') else 'off'
  f=Path(root,r.key+'.fits')
  if not f.exists():continue
  # All five January sky positions fall on the same detector.
  loc=g[g.date.str.startswith('2024-01' if jan else '2024-02')].groupby('date')
  if all((p/(d+'_'+r.key+'.npz')).exists() for d in loc.groups):continue
  with fits.open(f)as h:
   for date,q in loc:
    out=p/(date+'_'+r.key+'.npz')
    if out.exists():continue
    ref=q.iloc[0].key;center=np.array([q.alt_ra.mean(),q.alt_dec.mean()])
    try:
     met,d,t=cut(h,center,ref,r.mjd)
     z0=met['zp']+bands.loc[r.band,'zpshift']
     weight=10**(.4*(z0-bands.loc[r.band,'mag']))/met['sky_sigma']
     m=dict(integration=r.key,band=r.band,night=date,day=r.date,center_ra=center[0],center_dec=center[1],weight=weight,**met)
     np.savez(out,d=d.astype('f4'),t=t.astype('f4'),meta=json.dumps(m))
    except Exception as e:print(date,r.key,str(e)[:84],flush=True)
  print('done',r.key,flush=True)
def loadscene():
 data={}
 for f in sorted(Path('patch').glob('*.npz')):
  z=np.load(f);data[f.stem]=(json.loads(str(z['meta'])),z['d'],z['t'])
 return data
def subtract(data,date,band,tag='alt',exclude=None):
 g=pd.read_csv('tracks.csv').set_index('key')
 choose=[v for v in data.values()if v[0]['night']==date and v[0]['band']==band and v[0]['day']!=exclude]
 meta=pd.DataFrame([v[0]for v in choose]);mask=(meta.day==date).values
 if mask.sum()==0 or (~mask).sum()==0:return None
 D=np.stack([v[1]for v in choose]).astype(float)
 P=np.stack([v[2]for v in choose]).astype(float)
 # Mean sky already subtracted. Taper edges for FFT and omit the DC mode.
 D*=np.clip((B-np.maximum(abs(ix),abs(iy)))/14,0,1)
 F=fft(D);F[:,0,0]=0
 K=fft(P)*meta.weight.to_numpy()[:,None,None]
 KK=np.sum(abs(K)**2,axis=0)
 # H contains only the moving signal on the chosen night.
 H=np.zeros_like(K)
 for j in np.where(mask)[0]:
  r=g.loc[meta.integration[j]]
  pt=(r.alt_ra,r.alt_dec) if tag=='alt' else (r.pta,r.ptd)
  ux,uy=(np.array(pt)-[meta.center_ra[j],meta.center_dec[j]])*[3600*np.cos(np.deg2rad(meta.center_dec[j])),3600]
  k=np.fft.fftfreq(2*B+1)
  H[j]=K[j]*np.exp(-2j*np.pi*(k*ux+k[:,None]*uy)/spacing)
 H[:,0,0]=0
 # Orthogonal projection to eliminate one unknown complex sky amplitude at each frequency.
 Hperp=H-K*np.sum(H*K.conj(),axis=0)[None,:,:]/np.maximum(KK,1e-12)[None,:,:]
 z=inv(np.sum(Hperp.conj()*F,axis=0))
 gain=(abs(Hperp)**2).sum()/ix.size
 # A constant sky plus a unit moving source. Only the latter should survive.
 injected=H+K*(.83+.7j)
 unit=np.sum(Hperp.conj()*injected,axis=0).mean().real/gain
 assert abs(unit-1)<1e-7
 assert np.max(abs(np.sum(Hperp.conj()*K,axis=0)))<1e-7
 raw=inv(np.sum(H.conj()*F,axis=0))
 gain_raw=(abs(H)**2).sum()/ix.size
 S=np.sum(K[~mask].conj()*F[~mask],axis=0)
 W=np.sum(abs(K[~mask])**2,axis=0)
 sky=inv(np.sum(H[mask].conj()*K[mask],axis=0)*S/np.maximum(W,1e-12))
 return z,gain,raw,gain_raw,sky,len(meta),mask.sum()
def compute(data,dump=True):
 rows=[];maps={}
 if dump:pd.DataFrame([v[0]for v in data.values()]).to_csv('patches.csv',index=False)
 for date in sorted({v[0]['night']for v in data.values()}):
  for band in 'gri':
   for tag in ['alt','nom']:
    working=subtract(data,date,band,tag)
    if working is None:continue
    z,g,raw,h,sky,n,nsel=working
    for name,X,G in [('residual',z,g),('raw',raw,h),('sky',sky,h)]:
     vec=interp(X,a,b)
     rows.append(dict(date=date,band=band,path=tag,mode=name,on=nsel,off=n-nsel,gain=G,**{'r%d'%j:y for j,y in enumerate(vec)}))
     maps[date+'_'+band+'_'+tag+'_'+name]=X
 d=pd.DataFrame(rows)
 if len(d) and dump:
  d.round(7).to_csv('paired.csv',index=False)
  np.savez('paired_maps.npz',**maps)
 return d
def report(d):
 for mode in ['residual','raw','sky']:
  for tag in ['alt','nom']:
   q=d[(d['mode']==mode)&(d.path==tag)]
   for name,g in [('all',q),*list(q.groupby('date'))]:
    if (mode!='residual' or tag=='nom') and name!='all':continue
    v=g.filter(regex='^r[0-9]').to_numpy().sum(axis=0)
    gain=g.gain.sum();z=scale(v)
    print(mode,tag,name,g.on.sum(),g.off.sum(),np.round([z[0],(z[1:]>=z[0]).sum(),v[0]/gain,mad(v[1:])/gain,np.sqrt(gain)],3),flush=True)
if __name__=='__main__':
 while True:
  prep()
  if 'loop' not in sys.argv or Path('stop').exists():break
  time.sleep(5)
 y=compute(loadscene())
 report(y)
