"""Independent deep-sky check using public Legacy Survey DR10 stacks."""
from tests import *
def control(d):
 files=pd.read_csv('exact.csv').set_index('key')
 rows=[]
 for date,g in d.groupby('date'):
  path=Path('static',date+'.fits')
  if not path.exists():continue
  with fits.open(path)as z:
   w=WCS(z[0].header,naxis=2);im=z[0].data.astype(float)
   checksum=hashlib.sha256(path.read_bytes()).hexdigest()
   center=z[0].header['CRVAL1'],z[0].header['CRVAL2']
  yy,xx=np.indices(im.shape[1:])
  for r in g.itertuples():
   pt=files.loc[r.key,['alternate_ra','alternate_dec']].values
   px,py=w.all_world2pix([pt],0)[0]
   a=im['griz'.index(r.band)]
   h=max(1.15,r.seeing)/2.355/.262
   v=np.arange(-12,13)
   l=np.exp(-.5*(v[None,:]**2+v[:,None]**2)/h**2);l/=l.sum();l-=l.mean()
   f=fftconvolve(a,l[::-1,::-1],mode='same')/(l*l).sum()
   ok=(np.hypot(xx-px,yy-py)>4/.262)&(np.hypot(xx-px,yy-py)<16/.262)
   med=np.nanmedian(f[ok]);sigma=mad(f[ok])
   val=map_coordinates(f,np.array([[py],[px]]),order=1)[0]-med
   rows.append(dict(key=r.key,date=date,center_ra=center[0],center_dec=center[1],ra=pt[0],dec=pt[1],band=r.band,flux=val,error=sigma,static_z=val/sigma,sha256=checksum))
 return pd.DataFrame(rows)
