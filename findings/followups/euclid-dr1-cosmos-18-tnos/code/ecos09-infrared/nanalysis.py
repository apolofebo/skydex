from nisp import *
from scipy.ndimage import map_coordinates
from scipy.signal import fftconvolve
from scipy.ndimage import gaussian_filter
epi=pd.concat([pd.read_csv('nisp-ephemeris.csv'),pd.read_csv('extra.csv')]).set_index('id')
step=.15;N=66
U,V=np.meshgrid(np.arange(-N,N+1)*step,np.arange(-N,N+1)*step)
R=np.hypot(U,V)
test=(R>=2)&(R<=7)
def mad(q):return np.nanmedian(abs(q-np.nanmedian(q)))*1.4826
def openf(f):
 a=json.load(open(f));b=io.BytesIO(f.with_suffix('.hdr').read_bytes())
 h=fits.Header.fromfile(b);k=fits.Header.fromfile(b)
 assert k['DATAUNIT']=='microJy' and k['ZPAB']==23.9
 w=WCS(k)
 pc=epi.loc[a['id']];dt=((a['t0']+a['t1'])/2-pc.vis)*86400
 pt=np.array([pc.ra+dt*pc.vra/3600,pc.dec+dt*pc.vdec/3600])
 arr=np.load(f.with_suffix('.npy')).astype(float)
 area=abs(np.linalg.det(w.pixel_scale_matrix))*3600**2
 p=w.all_world2pix([pt],0)[0]
 mat=w.all_world2pix(pt+np.diag([1/3598.8,1/3600]),0)-p
 base=p-[int(a['x'])-75,int(a['y'])-75]
 a.update(ra=pt[0],dec=pt[1],dt=dt)
 return a,pt,arr,mat,area,base
def project(z,pt):
 a,p,im,mat,area,base=z
 shift=(pt-p)*[3598.8,3600]
 if max(abs(shift))>18:return
 pix=base+(np.c_[U.ravel(),V.ravel()]+shift)@mat
 v=map_coordinates(im,pix.T[::-1],order=1,cval=np.nan).reshape(U.shape)
 v[v==0]=np.nan
 return v*step**2/area
def aperture(im,ap=.6):
 # fractional circular aperture with a local annular sky
 z=np.arange(-13,14)*step
 u,v=np.meshgrid(z,z)
 g=np.array([np.hypot(u+x,v+y) for x in np.arange(-.06,.061,.03) for y in np.arange(-.06,.061,.03)])
 a=(g<=ap).mean(axis=0);b=((g>1.2)&(g<1.8)).mean(axis=0)
 w=a-b*(a.sum()/b.sum())
 obj=fftconvolve(np.nan_to_num(im),w,mode='same')
 bad=fftconvolve(np.isnan(im).astype(int),abs(w),mode='same')>0.1
 return np.where(bad,np.nan,obj)
def reduction(folder='nir'):
 paths=sorted(Path(folder).glob('*.json'))
 rows=[];out=[];skies=[]
 for band in 'YJH':
  zs=[openf(k)for k in paths if k.stem.endswith(band)]
  for j,z in enumerate(zs):
   a,p=z[:2]
   sky=project(z,p)
   others=[project(b,p)for b in zs if b is not z and np.max(abs((b[1]-p)*3600))<15]
   if len(others)<2:continue
   ref=np.nanmedian(others,axis=0)
   st=sky-ref
   q,t,s=[aperture(im) for im in [sky,ref,st]]
   v=dict(noise=mad(s[test]),flux=s[N,N]-np.nanmedian(s[test]),absolute=q[N,N],ref=t[N,N],nref=len(others),frac=np.isfinite(s[test]).mean())
   rows.append({**a,**v})
   skies.append([sky,ref,st]);out.append([q,t,s])
 d=pd.DataFrame(rows)
 maps=np.array(out)
 print(d[['id','band','nref','noise','flux','absolute','ref','frac']].round(3).head(14).to_string(index=False),flush=True)
 m=maps[:,2];med=np.nanmedian(m[:,test],axis=1)[:,None,None];noise=d.noise.values[:,None,None]
 val=((m-med)/noise).clip(-4,4)
 for k in ['Y','J','H','all','odd','even']:
  i=np.arange(len(d))%2==(0 if k=='odd' else 1) if k in ('even','odd') else (d.band==k).values if k!='all' else np.ones(len(d),bool)
  w=(1/noise[i])
  S=np.nansum(val[i]*w,axis=0)/np.nansum(w*w*np.isfinite(val[i]),axis=0)
  peak=np.unravel_index(np.nanargmax(np.where(R<.9,S,-100)),R.shape)
  print(k,i.sum(),'sum',np.round([S[N,N],mad(S[test]),(S[N,N]-np.nanmedian(S[test]))/mad(S[test]),S[peak],U[peak],V[peak],np.nanmax(S[test])],3),np.sum(S[test]>=S[N,N]))
 d.to_csv('nirm.csv',index=False)
 np.savez('nirm.npz',maps=maps,sky=np.array(skies))
if __name__=='__main__':reduction()
