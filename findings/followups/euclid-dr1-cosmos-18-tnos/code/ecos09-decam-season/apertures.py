"""Circular-aperture check with the same target and translated controls."""
from tests import *
def main():
 d=pd.read_csv('frames.csv')
 d=d[(d.bad<=.08)&d['sample'].isin(['search','late'])]
 u,v=np.mgrid[-11:12,-11:12]*step
 r=np.hypot(u,v);source=r<=.75;ann=(r>=1.50)&(r<=2.50)
 filt=source-source.sum()*ann/ann.sum()
 a,b=offsets();p=project
 rows=[]
 for i in d.itertuples():
  sky=np.load(Path('pix',i.key+'.npz'))['u']
  h=fftconvolve(sky,filt,mode='same');x=i.pc0a*.4-i.pc1a*1.8;y=i.pc0d*.4-i.pc1d*1.8
  val=map_coordinates(h,[N+(b+y)/step,N+(a+x)/step],order=1,cval=np.nan)
  rows.append(stat(val))
 mat=pd.DataFrame(np.round(rows,4));mat.insert(0,'key',d.key.values);mat.to_csv('apertures.csv',index=False)
 for k in ['search','late','season']:
  g=(d['sample']==k).values if k!='season' else np.ones(len(d),bool)
  s=stat(sumz(np.asarray(rows)[g],d.w.values[g]))
  print(k,s[0],sum(s[1:]>=s[0]))
if __name__=='__main__':main()
