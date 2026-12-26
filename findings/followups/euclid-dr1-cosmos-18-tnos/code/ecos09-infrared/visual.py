from nanalysis import *
def vismap():
 rows=[];allim=[];span=70
 X,Y=np.meshgrid(np.arange(-span,span+1)*.08,np.arange(-span,span+1)*.08)
 for f in sorted(Path('vis').glob('*.json')):
  a=json.load(open(f));h=fits.Header.fromfile(f.with_suffix('.hdr'))
  raw=np.load(f.with_suffix('.npy')).astype(float)
  ep=epi.loc[a['id']]
  p=np.array([ep.ra,ep.dec])
  w=WCS(h);pix=w.all_world2pix(p+np.c_[X.ravel(),Y.ravel()]/[3598.8,3600],0)
  ij=(pix-[int(a['x'])-a['width'],int(a['y'])-a['width']]).T[::-1]
  ar=map_coordinates(raw,ij,order=1,cval=np.nan).reshape(X.shape)
  cov=map_coordinates((raw!=0).astype(float),ij,order=1,cval=0).reshape(X.shape)
  rad=np.hypot(X,Y);use=(rad<.5)
  g=np.arange(-10,11)*.08;u,v=np.meshgrid(g,g)
  k=np.exp(-.5*((u/.105)**2+(v/.205)**2))
  score=fftconvolve(np.nan_to_num(ar),k/k.sum(),mode='same')
  off=(rad>=1)&(rad<=4.5)&(cov>.99)
  sigma=mad(score[off]);s=(score-np.nanmedian(score[off]))/sigma
  a.update(ra=p[0],dec=p[1],fraction=float((cov[use]>.99).mean()),local=float(s[span,span]),sig=float(sigma),published=a['id'] in set(pd.read_csv('nisp-ephemeris.csv').id))
  rows.append(a);allim.append(ar)
 d=pd.DataFrame(rows)
 d.to_csv('vis-measures.csv',index=False);np.save('visible.npy',np.array(allim))
 print(d[['id','published','fraction','local','sig']].round(3).to_string(index=False))
if __name__=='__main__':vismap()
