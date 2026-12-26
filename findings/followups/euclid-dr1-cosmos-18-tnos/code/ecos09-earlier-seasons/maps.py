"""Real filtered images, on a common 12 arcsecond tangent-plane field."""
from inspect_flux import *
import scipy.ndimage as ndi
u,v=np.meshgrid(np.arange(-48,49)/8.,np.arange(-48,49)/8.)
def at(z,e,n):return map_coordinates(z,[N+(v+n)/step,N+(u+e)/step],order=1)
def surface(g):
 a=[];ref=[];w=g.w.to_numpy()
 x,y=offsets()
 for r in g.itertuples():
  q=np.load('pix/'+r.key+'.npz')['q']
  a.append(at(q,r.east,r.north))
  ref.append(map_coordinates(q,[N+(y+r.north)/step,N+(x+r.east)/step],order=1))
 def combine(x):
  z=np.asarray(x).reshape(len(g),-1)
  return w@np.clip(np.where(abs(z)<=4,z,0),-2,2)/np.sqrt((w*w)@(abs(z)<=4))
 control=combine(ref)[1:];img=combine(a).reshape(u.shape)
 return (img-np.median(control))/mad(control)
def map_table():
 d=pd.read_csv('frames.csv')
 m={}
 for label,sel in [('past',d.season=='archive'),('winter',d.season=='winter'),('combined',d.date<'2024-10')]:
  m[label]=surface(d[sel])
 f=np.load('paired_maps.npz');g=pd.read_csv('paired.csv')
 for name,mode in [('projected','residual'),('reference','sky'),('observed','raw')]:
  k=g[(g.path=='alt')&(g['mode']==mode)]
  z=sum(f[r.date+'_'+r.band+'_alt_'+mode]for r in k.itertuples())
  refs=k.filter(regex='^r[0-9]').sum().values[1:]
  m[name]=(map_coordinates(z,[80+v/.263,80+u/.263],order=1)-np.median(refs))/mad(refs)
 # Independent Subaru sky and the same night with that field treated as a nuisance.
 date='2024-01-07'
 x=pd.read_csv('tracks.csv');x=x[x.date==date]
 ra,dec=x.alt_ra.mean(),x.alt_dec.mean()
 with fits.open('static/hsc-dr3-'+date+'.fits')as z:
  w=WCS(z[0].header,naxis=2)
  xy=w.all_world2pix(np.c_[ra+u.ravel()/3600/np.cos(np.deg2rad(dec)),dec+v.ravel()/3600],0).T[::-1]
  for j,key in enumerate(['g','r','z']):
   q=map_coordinates(z[0].data[j],xy,order=1).reshape(u.shape)
   r=ndi.gaussian_filter(q,.17/.125)
   m['subaru_'+key]=(r-np.nanmedian(r))/mad(r)
 for k in m:
  assert np.isfinite(m[k]).all()
 z=pd.DataFrame({k:np.rint(np.clip(m[k],-32,32).ravel()*500).astype(int)for k in m})
 # The stretch saturates above 32 scatter units.
 z.to_csv('maps.csv',index=False)
 for name,r in m.items():
  val=np.unravel_index(np.nanargmax(r),r.shape)
  print(name,round(r[48,48],2),round(r[val],2),u[val],v[val])
if __name__=='__main__':map_table()
