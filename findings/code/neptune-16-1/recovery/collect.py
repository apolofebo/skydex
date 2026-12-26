from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import requests,sys
from psf import *
import json,hashlib
base='https://astroarchive.noirlab.edu/api/'
d=pd.read_csv('pointings.csv')
cache=Path('cache')
def hdr(r):
 out=cache/(r.key+'.json')
 if out.exists():return json.loads(out.read_text())
 resp=requests.get(base+'header/'+r.md5sum+'/?format=json',timeout=115);resp.raise_for_status()
 data=resp.json();near=[]
 for i,h in enumerate(data[1:],1):
  try:
   p=fits.Header()
   for k,v in h.items():
    if k not in ('','COMMENT','HISTORY') and not isinstance(v,(list,dict)):
     try:p[k]=v
     except:pass
   x,y=WCS(p).all_world2pix([[r.pta,r.ptd]],0)[0]
   margin=min(x,y,h.get('ZNAXIS1',2046)-x,h.get('ZNAXIS2',4094)-y)
   if np.isfinite(margin):near.append((margin,i,x,y))
  except:pass
 margin,i,x,y=max(near)
 ans=dict(key=r.key,idx=i,margin=margin,x=x,y=y,ext=data[i]['EXTNAME'],url=base+'retrieve/'+r.md5sum+'/?hdus=0,'+str(i),ra=r.pta,dec=r.ptd,band=r.band,date=r.date,mjd=float(data[0]['MJD-OBS'])+r.exposure/172800)
 out.write_text(json.dumps(ans));return ans
def task(r):
 try:
  h=hdr(r)
  if h['margin']<45:print(r.key,'edge',round(h['margin']),flush=True);return
  f=cache/(r.key+'.fits')
  if not f.exists():
   with requests.get(h['url'],stream=True,timeout=135) as a:
    a.raise_for_status()
    if int(a.headers.get('Content-length','0'))>60e6:raise Exception('whole mosaic')
    b=a.content
   if b[:6]!=b'SIMPLE':raise ValueError(str(b[:55]))
   f.write_bytes(b)
  with fits.open(f) as z:
   h['sha256']=hashlib.sha256(z[1].data.astype('<f4').tobytes()).hexdigest()
  (cache/(r.key+'.json')).write_text(json.dumps(h))
  print(r.key,h['ext'],round(h['margin']),flush=True)
 except Exception as e:print(r.key,str(e)[:143],flush=True)
def ref(r):
 name=r.key[:10];f=Path('refs',name+'.tsv')
 if f.exists():return
 params={'-source':'I/355/gaiadr3','-c':f'{r.pta:.6f} {r.ptd:+.6f}','-c.rm':'7','-out':'Source,RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag,RUWE','Gmag':'14..20','-out.max':2600}
 for host in ['vizier.cfa.harvard.edu','vizier.cds.unistra.fr']:
  try:
   x=requests.get(f'https://{host}/viz-bin/asu-tsv',params=params,timeout=30)
   if x.ok and 'RA_ICRS' in x.text:f.write_bytes(x.content); print(name,len(x.content),flush=True);return
  except:pass
 print(name,'no ref',flush=True)
if __name__=='__main__':
 df=pd.concat([d[d.band==k] for k in 'rig'])
 if 'refs' in sys.argv:
  with ThreadPoolExecutor(2) as p:list(p.map(ref,df.drop_duplicates('date').itertuples()))
 else:
  with ThreadPoolExecutor(4) as p:list(p.map(task,df.itertuples()))
