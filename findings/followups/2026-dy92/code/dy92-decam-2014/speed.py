"""Test displaced tracks and perturbed angular rates at an alternative prediction."""
from frames import *
def maps(row,cache,delta):
 im,w,fw=fetch(row,cache)
 pt=np.array([row.ra,row.dec])
 p=w.all_world2pix([pt],0)[0]
 scale=np.array([3600*np.cos(np.radians(row.dec)),3600.])
 mat=w.all_world2pix(pt+np.diag(1/scale),0)-p
 v,tpl,ct,sc=prof(im,w,SimpleNamespace(nm=row.key,mjd=row.mjd),p,fw)
 p+=v[:2]
 rng=np.random.default_rng(240324)
 angle=rng.uniform(0,2*np.pi,2047)
 rad=np.sqrt(rng.uniform(4**2,20**2,len(angle)))
 samples=np.vstack(([0.,0.],np.c_[rad*np.cos(angle),rad*np.sin(angle)]))
 # Alternative prediction uses 2017, 2024 and 2026 only. Perturb the velocity about the field midpoint.
 alpha=rng.uniform(0,2*np.pi,2047)
 rate=np.sqrt(rng.uniform(.07**2,.35**2,2047))
 drift=(row.mjd-56719.2)*24*np.c_[rate*np.cos(alpha),rate*np.sin(alpha)]
 tests=np.vstack([samples,drift])+delta
 val,_=scores(im,p+tests@mat,tpl,~np.isfinite(im))
 base=val[1:2048]
 return (val-np.nanmedian(base))/mad(base)
def extract(cache):
 x=pd.read_csv('images.csv',float_precision='round_trip')
 x=x[x.date.str.startswith('2014-03')].sort_values('mjd')
 pred=pd.read_csv('extend/residuals.csv')
 pred=pred[pred.model=='2017 2024 2026'].set_index('tag')
 signals={}
 for r in x.itertuples(index=False):
  delta=pred.loc['test'+r.key[4:],['east','north']].to_numpy(float)
  v=maps(r,cache,delta)
  print(r.key,v[0],np.nanmin(v[:2048]),flush=True)
  signals[r.key]=v
 d=pd.DataFrame(signals)
 d.iloc[:2048].to_csv('offsets.csv',index=False,float_format='%.6g')
 d.iloc[[0,*range(2048,len(d))]].to_csv('rates.csv',index=False,float_format='%.6g')
if __name__=='__main__':extract(Path(sys.argv[1]))
