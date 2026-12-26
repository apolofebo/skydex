"""Extract small response maps about the fixed predictions on the March 2014 images."""
from frames import *
def maps(row,cache):
 im,w,fw=fetch(row,cache)
 pt=np.array([row.ra,row.dec])
 p=w.all_world2pix([pt],0)[0]
 scale=np.array([3600*np.cos(np.radians(row.dec)),3600.])
 mat=w.all_world2pix(pt+np.diag(1/scale),0)-p
 v,tpl,ct,sc=prof(im,w,SimpleNamespace(nm=row.key,mjd=row.mjd),p,fw)
 p+=v[:2]
 rng=np.random.default_rng(9342)
 angle=rng.uniform(0,2*np.pi,2047)
 rad=np.sqrt(rng.uniform(4**2,20**2,len(angle)))
 samples=np.vstack(([0.,0.],np.c_[rad*np.cos(angle),rad*np.sin(angle)]))
 g=np.arange(20,-21,-1)*.125
 u,y=np.meshgrid(g,g)
 pts=np.vstack([samples,np.c_[u.ravel(),y.ravel()]])
 val,_=scores(im,p+pts@mat,tpl,~np.isfinite(im))
 base=val[1:2048]
 return (val-np.nanmedian(base))/mad(base)
def extract(cache):
 x=pd.read_csv('images.csv',float_precision='round_trip')
 x=x[x.date.str.startswith('2014-03')].sort_values('mjd')
 signals={}
 for r in x.itertuples(index=False):
  v=maps(r,cache)
  print(r.key,v[0],np.nanmin(v[:2048]),flush=True)
  signals[r.key]=v
 d=pd.DataFrame(signals)
 d.iloc[:2048].to_csv('controls_2014.csv',index=False,float_format='%.6g')
 d.iloc[2048:].to_csv('maps_2014.csv',index=False,float_format='%.6g')
if __name__=='__main__':extract(Path(sys.argv[1]))
