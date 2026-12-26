"""Use an independent HSC DR3 static template, and Legacy DR10 as a second check."""
from inspect_flux import *
import hashlib
def ambient(d,tag='hsc-dr3'):
 rows=[];arr=[];coords=pd.read_csv('tracks.csv').set_index('key')
 a,b=offsets()
 for date,g in d.groupby('date'):
  f=Path('static',tag+'-'+date+'.fits')
  if not f.exists():continue
  digest=hashlib.sha256(f.read_bytes()).hexdigest()
  with fits.open(f)as h:
   w=WCS(h[0].header,naxis=2);allim=h[0].data.astype(float);bs=h[0].header['BANDS']
  for r in g.itertuples():
   t=coords.loc[r.key]
   if r.band=='N540':idx=[0,1]
   elif r.band=='N708' or tag=='hsc-dr3' and r.band=='i':idx=[1,2]
   elif r.band not in 'griz':continue
   else:idx=[bs.index(r.band)]
   for path,ra,dec in [('alt',t.alt_ra,t.alt_dec),('nom',t.pta,t.ptd)]:
    c=w.all_world2pix(np.c_[ra+a/3600/np.cos(np.radians(dec)),dec+b/3600],0)
    vals=[]
    for j in idx:
     m=allim[j]
     centers=map_coordinates(m,c.T[::-1],order=1)
     if (centers==0).mean()>.15 or np.isfinite(centers).mean()<.98:continue
     sigma=max(.85,np.sqrt(max(0,2*r.seeing**2-.74**2)))/2.355/.262
     kernel=np.exp(-.5*R**2/sigma**2);kernel-=kernel.mean()
     z=fftconvolve(m,kernel,mode='same')
     p=map_coordinates(z,c.T[::-1],order=1,cval=np.nan)
     vals.append(scale(p))
    if not vals:continue
    x=scale(np.mean(vals,axis=0))
    if not np.isfinite(x).all():continue
    rows.append(dict(key=r.key,night=date,path=path,survey=tag,channel=''.join(bs[i]for i in idx),z=x[0],sha256=digest));arr.append(x)
 return pd.DataFrame(rows),np.array(arr)
