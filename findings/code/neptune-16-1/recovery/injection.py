"""Exploratory centroid sensitivity test in the actual local r-band backgrounds."""
from frames import *
def run(cache):
 table=[]
 data=pd.read_csv('images.csv',float_precision='round_trip')
 for r in data.itertuples(index=False):
  if r.date not in ['2024-10-03','2024-10-30','2024-11-08']:continue
  im,w,fw=fetch(r,Path(cache))
  pt=np.array([r.ra,r.dec])
  p=w.all_world2pix([pt],0)[0]
  v,tpl,ct,sc=prof(im,w,SimpleNamespace(nm=r.key,mjd=r.mjd),p,fw)
  scale=np.array([3600*np.cos(np.radians(r.dec)),3600.])
  mat=w.all_world2pix(pt+np.diag(1/scale),0)-p
  inv=np.linalg.inv(mat)
  p+=v[:2]
  rng=np.random.default_rng(42110)
  angle=rng.uniform(0,2*np.pi,128)
  rad=np.sqrt(rng.uniform(7**2,21**2,len(angle)))
  loc=p+(np.c_[np.cos(angle),np.sin(angle)]*rad[:,None])@mat
  responses,_=scores(im,np.vstack([p,loc]),tpl,~np.isfinite(im))
  flux=responses[0]-np.median(responses[1:])
  for j,c in enumerate(loc):
   x,y=np.rint(c).astype(int)
   f=c-np.array([x,y])
   data0=im[y-12:y+13,x-12:x+13].astype(float)
   for added in (0,1):
    local=data0.copy()
    if added:local[2:-2,2:-2]+=flux*render(tpl,*f)
    xx,yy,dist,width,pk,sn,err=cent(local,*(12+f),fw)
    dx,dy=([xx,yy]-(12+f))@inv
    table.append([r.key,j,added,*c,dx,dy,sn,width])
  print(r.key,flux,flush=True)
 pd.DataFrame(table,columns='key trial added x y east north sn width'.split()).to_csv('injections.csv',index=False,float_format='%.7g')
if __name__=='__main__':run(sys.argv[1])
