from measure import *
def collect():
 l=[]
 for f in sorted(Path('pix').glob('*.json')):
  a=json.load(open(f));v=np.load(f.with_suffix('.npz'))['q'];a['bad']=(np.abs(v)>5).mean();a['w']=a['weight']*10**(.4*bands.loc[a['band'],'zpshift']);l.append(a)
 d=pd.DataFrame(l);d['season']=np.select([d.date<'2024-01',d.date<'2024-10',d.date<'2025-08',d.date<'2026-08'],['archive','winter','middle','late'],default='last')
 return d
def offsets():
 e=np.arange(-10,10.01,1.);a,b=np.meshgrid(e,e);i=(a*a+b*b>=9)&(a*a+b*b<105)
 return np.r_[0,a[i]],np.r_[0,b[i]]
def sample(d,q,origin=1):
 x,y=offsets()
 return np.stack([map_coordinates(i,[N+(y+origin*v)/step,N+(x+origin*u)/step],order=1,cval=np.nan)for i,u,v in zip(q,d.east,d.north)])
def scale(x):
 return (x-np.nanmedian(x[1:]))/mad(x[1:])
def score(y,w):
 y=y.copy();y[abs(y)>4]=np.nan
 q=w@np.clip(np.nan_to_num(y),-2,2)/np.sqrt((w*w)@np.isfinite(y))
 return scale(q)
