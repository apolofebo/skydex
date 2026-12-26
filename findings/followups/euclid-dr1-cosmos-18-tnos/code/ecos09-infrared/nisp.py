import os,io,sys,json,hashlib,requests,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
import numpy as np,pandas as pd
import warnings
warnings.simplefilter('ignore')
def get(url,start,end):
 for u in range(3):
  try:
   with requests.get(url,headers={'Range':f'bytes={start}-{end-1}'},timeout=45,stream=True)as r:
    assert r.status_code==206 and len(r.content)==end-start,(r.status_code,r.headers.get('content-length'))
    return r.content
  except Exception as e:
   if u==2:raise
   time.sleep(1+u)
def one(row):
 f=Path('nir',str(row.id)+row.band)
 if f.with_suffix('.json').exists():return
 try:
  url='https://irsa.ipac.caltech.edu/'+row.uri
  a=get(url,0,11520);b=io.BytesIO(a);h=fits.Header.fromfile(b);k=fits.Header.fromfile(b);off=b.tell()
  t0,t1=Time([h['DATE_STA'],h['DATE_END']],format='isot',scale='utc').mjd
  assert h['OBS_ID']==row.id and k['EXTNAME']=='SCI' and k['BITPIX']==-32
  assert h['FILTER']==row.band
  w=WCS(k);x,y=w.all_world2pix([[row.ra,row.dec]],0)[0]
  y0=int(y)-75;n=k['NAXIS1'];start=off+y0*n*4;end=start+151*n*4
  assert x>80 and y>80 and x<n-80 and y<k['NAXIS2']-80
  v=get(url,start,end)
  a0=np.frombuffer(v,dtype='>f4').reshape(-1,n)
  np.save(f,a0[:,int(x)-75:int(x)+76].copy())
  f.with_suffix('.hdr').write_bytes(a[:off])
  m=dict(id=row.id,band=row.band,t0=t0,t1=t1,vis=row.utc,raVIS=row.ra,decVIS=row.dec,x=x,y=y,n=n,phot=h['PHOTFNU'],url=url,offset=start,stop=end,sha256=hashlib.sha256(v).hexdigest(),headerhash=hashlib.sha256(a[:off]).hexdigest())
  f.with_suffix('.json').write_text(json.dumps(m))
  print(f.stem,round(86400*((t0+t1)/2-row.utc),1),round(x),round(y),flush=True)
 except Exception as e:print(f.stem,'ERR',str(e)[:95],flush=True)
