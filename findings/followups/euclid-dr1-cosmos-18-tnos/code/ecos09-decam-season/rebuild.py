"""Rebuild the pixel measurements from the public archives."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
import json,time,sys,requests,subprocess,hashlib,numpy as np,pandas as pd
from astropy.io import fits
from measure import work
def fetch():
 for k in ['cache','pix','static']:Path(k).mkdir(exist_ok=True)
 d=pd.read_csv('files.csv')
 frames=d[d.status=='measured']
 for r in frames.itertuples():
  f=Path('cache',r.key+'.fits')
  if not f.exists():
   z=requests.get(r.url,timeout=180);z.raise_for_status()
   assert z.content.startswith(b'SIMPLE');f.write_bytes(z.content);time.sleep(.75)
  with fits.open(f)as h:
   assert hashlib.sha256(h[1].data.astype('<f4').tobytes()).hexdigest()==r.sha256
  a={k:getattr(r,k)for k in 'key idx margin x y ext url ra dec band date mjd sha256'.split()}
  f.with_suffix('.json').write_text(json.dumps(a))
 work(pd.read_csv('trk.csv').set_index('key'))
 assert set(f.stem for f in Path('pix').glob('*.json'))==set(frames.key)
 seen=pd.read_csv('frames.csv')
 for row in seen.itertuples():
  t=json.load(open('pix/'+row.key+'.json'))
  assert abs(t['raw']-row.raw)<.01
 for r in pd.read_csv('static.csv').drop_duplicates('date').itertuples():
  f=Path('static',r.date+'.fits')
  if not f.exists():
   pars=dict(ra=r.center_ra,dec=r.center_dec,pixscale=.262,size=182,layer='ls-dr10',bands='griz')
   a=requests.get('https://www.legacysurvey.org/viewer/fits-cutout',params=pars,timeout=90);a.raise_for_status()
   f.write_bytes(a.content);time.sleep(.75)
  if hashlib.sha256(f.read_bytes()).hexdigest()!=r.sha256:print('Legacy crop changed',r.date)
 for k in ['tests','robust','grid','apertures','map','art','replay']:
  subprocess.run([sys.executable,'-B',k+'.py'],check=True)
if __name__=='__main__':fetch()
