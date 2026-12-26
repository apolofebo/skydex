"""Recheck both positions with a fixed circular aperture and a local sky ring."""
from pathlib import Path
from diagnostics import *
def extract():
 from inspect_flux import offsets,N,step
 from scipy.signal import fftconvolve
 from scipy.ndimage import map_coordinates
 d=pd.read_csv('frames.csv')
 d=d[d.date<'2024-10']
 u,v=np.mgrid[-11:12,-11:12]*step
 r=np.hypot(u,v);source=r<=.75;ann=(r>=1.50)&(r<=2.50)
 filt=source-source.sum()*ann/ann.sum()
 a,b=offsets()
 rows=[]
 for row in d.itertuples():
  sky=np.load(Path('pix',row.key+'.npz'))['u']
  h=fftconvolve(sky,filt,mode='same')
  for tag,flag in [('alt',1),('nom',0)]:
   val=map_coordinates(h,[N+(b+flag*row.north)/step,N+(a+flag*row.east)/step],order=1,cval=np.nan)
   assert np.isfinite(val).all()
   rows.append(dict(key=row.key,path=tag,**{'r'+str(i):int(round(z*1000))for i,z in enumerate(scale(val))}))
 pd.DataFrame(rows).to_csv('aperture.csv',index=False)
def grade():
 d,alt,nom,_=load_d();early=d.date<'2024-10'
 table=pd.read_csv('aperture.csv')
 s=d[early];out=[]
 splits=[('all',s.index>=0),('winter',s.season=='winter'),('archive',s.season=='archive'),('through 2021',s.date<'2022'),('through 2018',s.date<'2019')]
 splits+=[('without '+k,~s.date.str.startswith(k)) for k in sorted(s.date.str[:4].unique())]
 for path,v in [('alt',alt),('nom',nom)]:
  m=table[table.path==path]
  assert (m.key.values==s.key.values).all()
  z=m.filter(regex='^r[0-9]').to_numpy()/1000
  for style,X in [('aperture',z),('star profile',v[early])]:
   for group,j in splits:
    t=s[j];w=t.w.to_numpy()
    a,b=contributions(X[j],w)
    scores=scale(a.sum(axis=0)/np.sqrt(b.sum(axis=0)))
    out.append(dict(path=path,style=style,period=group,images=len(t),unmasked=(b[:,0]>0).sum(),score=scores[0],exceed=(scores[1:]>=scores[0]).sum()))
 return pd.DataFrame(out)
if __name__=='__main__':
 extract()
 g=grade();g.to_csv('years.csv',index=False);print(g.round(3).to_string(index=False))
