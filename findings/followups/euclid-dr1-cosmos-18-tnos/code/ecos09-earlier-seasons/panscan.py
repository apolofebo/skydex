"""Public PS1 detector cutouts from tile-compressed MAST warp products."""
from psf import *
from astropy.time import Time
import requests,hashlib,json
from concurrent.futures import ThreadPoolExecutor
base='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:PS1/product/'
def segment(name,start,stop):
 cache=Path('panparts');cache.mkdir(exist_ok=True)
 path=cache/(name+'.'+str(start))
 if path.exists():return path.read_bytes()
 local=Path('ps1',name)
 if local.exists():
  with local.open('rb')as z:z.seek(start);b=z.read(stop-start)
 else:
  with requests.get(base+name,headers={'Range':f'bytes={start}-{stop-1}'},stream=True,timeout=80)as u:
   u.raise_for_status()
   if u.status_code!=206:raise ValueError('Range not supported')
   b=u.content
 if len(b)!=stop-start:raise ValueError('wrong length')
 path.write_bytes(b)
 return b
def head(name):
 b=segment(name,0,104000)
 with fits.open(io.BytesIO(b),disable_image_compression=True) as h:
  i=h[1].fileinfo();hdr=h[1].header
  col=np.frombuffer(b[i['datLoc']:i['datLoc']+hdr['NAXIS2']*8],dtype='>i4').reshape(-1,2)
  off=i['datLoc']+hdr['NAXIS2']*8
  assert hdr['NAXIS1']==8 and hdr['ZTILE2']==1
 with fits.open(io.BytesIO(b))as h:w=WCS(h[1].header)
 return hdr,w,b,i,off,col
def geometry(name):
 try:
  h,_,b,i,_,_=head(name)
  return dict(file=name,mjd=h['MJD-OBS']+h['EXPTIME']/172800,band=h['FPA.FILTER'][0],exp=h['EXPTIME'],seeing=float(h['CHIP.SEEING']),zp=float(h['FPA.ZP']),header_sha=hashlib.sha256(b).hexdigest())
 except Exception as e:print(name,'no header',str(e)[:75],flush=True)
def cut(r):
 h,w,b,info,offset,c=head(r.file)
 x,y=w.all_world2pix([[r.ra1,r.dec1],[r.ra0,r.dec0]],0).T
 margin=min(x.min(),y.min(),h['ZNAXIS1']-x.max(),h['ZNAXIS2']-y.max())
 if margin<80:raise ValueError('edge')
 low,high=max(0,int(y.min())-290),min(len(c),int(y.max())+290)
 start=int(offset+c[low,1]);stop=int(offset+c[high-1].sum())
 part=segment(r.file,start,stop)
 # Empty gaps are never decoded. Astropy reads rows low:high only.
 data=bytearray(info['datLoc']+info['datSpan'])
 data[:len(b)]=b;data[start:stop]=part
 with fits.open(io.BytesIO(data))as z:
  section=z[1].section[low:high,:].astype('f4')
 return section,w,low,start,stop,hashlib.sha256(part).hexdigest()
def get(r):
 f=Path('panpix',r.file+'.npz')
 if f.exists():return
 try:
  sec,w,lo,start,stop,sha=cut(r)
  np.savez_compressed(f,p=sec,lo=lo,start=start,stop=stop,sha=sha)
  print('ok',r.file,len(sec),round(np.isfinite(sec).mean(),3),flush=True)
 except Exception as e:print('missing',r.file,str(e)[:102],flush=True)
