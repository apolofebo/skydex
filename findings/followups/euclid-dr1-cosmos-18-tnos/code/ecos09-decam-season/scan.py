from measure import *
def data():
 z=[]
 files=pd.read_csv('files.csv') if Path('files.csv').exists() else None
 chosen=set(files.loc[files.status=='measured','key']) if files is not None else None
 for f in sorted(Path('pix').glob('*.json')):
  if chosen is not None and f.stem not in chosen:continue
  a=json.load(open(f));v=np.load(f.with_suffix('.npz'))['q']
  z.append((a,v))
 d=pd.DataFrame([x for x,y in z]);q=np.stack([y for x,y in z])
 d['bad']=(abs(q)>5).mean(axis=(1,2))
 d['zp']=d.gaiazero+d.band.map({'g':.68,'r':-.07,'i':-.47})
 d['w']=d.weight*10**((d.zp-d.gaiazero)/2.5)
 return d,q
def project(d,q,pc0,pc1,east,north):
 u=d.pc0a.values[:,None]*pc0+d.pc1a.values[:,None]*pc1
 v=d.pc0d.values[:,None]*pc0+d.pc1d.values[:,None]*pc1
 p=N+(u[:,:,None]+east)/step;r=N+(v[:,:,None]+north)/step
 return np.stack([map_coordinates(im,(y,x),order=1,mode='constant',cval=np.nan) for im,x,y in zip(q,p,r)])
def sumz(q,w,bad=4,clip=2):
 z=q.copy()
 z[np.abs(z)>bad]=np.nan
 a=(w**2)@np.isfinite(z.reshape(len(w),-1))
 b=w@np.nan_to_num(z.reshape(len(w),-1)).clip(-clip,clip)
 return (b/np.sqrt(a)).reshape(z.shape[1:])
