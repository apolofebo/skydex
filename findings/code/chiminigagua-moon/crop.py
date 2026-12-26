from astropy.io import fits
from astropy.wcs import WCS
import numpy as np,pandas as pd,requests,hashlib,concurrent.futures as cf
from pathlib import Path
import warnings
warnings.filterwarnings("ignore")
def crop(base):
 out=Path('images')/(base+'.npz')
 if out.is_file():return
 p=Path('work')/(base+'.fits')
 url=f'https://s3.amazonaws.com/stpubdata/hst/public/{base[:4]}/{base}/{base}_flc.fits'
 try:
  if p.exists():dat=p.read_bytes()
  else:
   r=requests.get(url,timeout=65);r.raise_for_status();dat=r.content
  import io
  with fits.open(io.BytesIO(dat)) as h:
   H=h[0].header;arr=h[1].data;w=WCS(h[1].header,h)
   z=w.all_world2pix([[H['RA_TARG'],H['DEC_TARG']]],0)[0]
   x,y=np.rint(z).astype(int)
   sd=38
   origin,a,b=w.all_pix2world([[x,y],[x+1,y],[x,y+1]],0)
   cd=(np.array([a,b])-origin).T*3600;cd[0]*=np.cos(np.deg2rad(origin[1]))
   im=arr[y-sd:y+sd+1,x-sd:x+sd+1]
   assert im.shape==(sd*2+1,sd*2+1)
   np.savez(out,im=im.copy(),cd=cd,x=x,y=y,mjd=(H['EXPSTART']+H['EXPEND'])/2,exptime=H['EXPTIME'],band=H['FILTER'],sha256=hashlib.sha256(dat).hexdigest(),program=H['PROPOSID'],visit=base[:6],root=base)
   print(base,x,y,H['FILTER'],flush=True)
 except Exception as ex:print(base,str(ex)[:75],flush=True)
if __name__=='__main__':
 Path('images').mkdir(exist_ok=True)
 d=pd.read_csv('full.csv').query('target_name=="2013FY27" and instrument_name=="WFC3/UVIS"')
 with cf.ThreadPoolExecutor(3) as pool:list(pool.map(crop,sorted(d.observation_id,key=lambda s:s[:4]!='ifoo')))
