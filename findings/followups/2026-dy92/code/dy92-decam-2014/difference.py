"""Remove the static field at the frozen coordinates by matching all PSFs in the same program."""
from frames import *
from scipy.signal import fftconvolve
def camera(row,cache,points):
 im,w,fw=fetch(row,cache)
 # Empirical PSF and local Gaia registration at each detector in native pixels.
 pt=np.array([row.ra,row.dec])
 p=w.all_world2pix([pt],0)[0]
 v,tpl,ct,sc=prof(im,w,SimpleNamespace(nm=row.key,mjd=row.mjd),p,fw)
 scale=np.array([3600*np.cos(np.radians(row.dec)),3600.])
 mat=w.all_world2pix(pt+np.diag(1/scale),0)-p
 mat=mat*np.array([[-.263],[.263]])
 # Orient the template north up and east left on the projected grid.
 u,y=np.meshgrid(np.arange(-10,11),np.arange(-10,11))
 loc=np.c_[u.ravel(),y.ravel()]@mat
 kernel=map_coordinates(tpl,loc.T[::-1]+10,order=3).reshape(u.shape)
 kernel/=kernel.sum()
 # Use actual WCS at each cell center, locally linear across each stamp.
 patches=[]
 u,y=np.meshgrid(np.arange(-145,146),np.arange(-145,146))
 for t in points:
  p=w.all_world2pix([t],0)[0]+v[:2]
  loc=p+np.c_[u.ravel(),y.ravel()]@mat
  x0,y0=np.rint(p).astype(int)-155
  tile=im[y0:y0+311,x0:x0+311].astype(float)
  a=map_coordinates(tile,(loc-[x0,y0]).T[::-1],order=3,cval=np.nan).reshape(u.shape)
  assert np.isfinite(a).all()
  patches.append(a-np.median(a))
 zp=fits.getheader(cache/(row.key+'.fits'),0)['MAGZERO']
 return np.array(patches)*10**(.4*(32.8-zp)),kernel

def run(cache,year,write=True):
 d=pd.read_csv('images.csv',float_precision='round_trip')
 d=d[d.date.str.startswith(year)&(d.band=='VR')].sort_values('mjd')
 pts=d[['ra','dec']].to_numpy()
 info=[camera(r,cache,pts) for r in d.itertuples(index=False)]
 matched=[]
 for i,(patch,tpl) in enumerate(info):
  z=patch.copy()
  for j,(_,other) in enumerate(info):
   if i!=j:z=np.array([fftconvolve(a,other,'same') for a in z])
  matched.append(z)
 matched=np.array(matched)
 dif=len(d)/(len(d)-1)*(matched-matched.mean(0))
 rng=np.random.default_rng(9342)
 angle=rng.uniform(0,2*np.pi,2047)
 rad=np.sqrt(rng.uniform(4**2,20**2,len(angle)))
 offsets=np.vstack(([0.,0.],np.c_[rad*np.cos(angle),rad*np.sin(angle)]))
 uv=145+offsets/np.array([.263,-.263])
 results=[];pix={}; scores={}
 for i,r in enumerate(d.itertuples(index=False)):
  for j,t in enumerate(d.itertuples(index=False)):
   z=dif[i,j]
   v=map_coordinates(z,uv.T[::-1],order=3)
   med=np.median(v[1:]); dev=mad(v[1:]); score=(v-med)/dev
   key=f'f{i+1}_p{j+1}'
   scores[key]=score
   a=info[i][0][j]
   for name,b in [('data',a/mad(a)),('matched',matched[i,j]/dev),('diff',(z-med)/dev)]:
    pix[name+'_'+key]=b[115:176,115:176].ravel()
   x,y,dist,width,pk,sn,sc=cent(z,145.,145.,7.9)
   results.append([key,r.key,t.key,score[0],sum(score[1:]>=score[0]),-(x-145)*.263,-(y-145)*.263,width])
 x=pd.DataFrame(results,columns='index frame position z ge east north width'.split())
 scr=pd.DataFrame(scores)
 if write:
  if year=='2017':pix={k:v for k,v in pix.items() if not k.startswith('matched_')}
  pd.DataFrame(pix).to_csv('stamps_'+year+'.csv',index=False,float_format='%.3f')
  x.to_csv('static_'+year+'.csv',index=False,float_format='%.9g')
  scr.to_csv('diags_'+year+'.csv',index=False,float_format='%.6g')
 print(x.round(3).to_string(index=False))
 for group in ([[1,3],[1,2,3]] if year=='2017' else [[1,2]]):
  y=scr[[f'f{i}_p{i}' for i in group]]
  print(group,'mean',y.mean(1).iloc[0],'rank',y.mean(1).rank(ascending=False).iloc[0], 'min',y.min(1).iloc[0],'rank',y.min(1).rank(ascending=False).iloc[0])
if __name__=='__main__':
 for year in ['2024','2017']:run(Path(sys.argv[1]),year)
