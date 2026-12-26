"""Fresh public-pixel replay. Start from a working copy of this directory."""
import os,requests,json,hashlib,subprocess,sys,time
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from output import *
def get(url,**args):
 for i in range(3):
  try:
   z=requests.get(url,timeout=175,**args);z.raise_for_status();return z.content
  except requests.RequestException:
   if i==2:raise
   time.sleep(5)
def obtain():
 for k in ['cache','off','pix','static','patch','panpix']:Path(k).mkdir(exist_ok=True)
 manifest=pd.read_csv('manifest.csv')
 use=manifest[manifest.status.isin(['tested','reference'])]
 for r in use.itertuples(index=False):
  root='off' if r.status=='reference'else'cache'
  f=Path(root,r.key+'.fits')
  if not f.exists():f.write_bytes(get(r.url))
  with fits.open(f)as z:assert hashlib.sha256(z[1].data.astype('<f4').tobytes()).hexdigest()==r.sha256
  meta={k:getattr(r,k)for k in 'key idx margin x y ext url ra dec band date mjd sha256'.split()}
  mf=f.with_suffix('.json')
  if not mf.exists():mf.write_text(json.dumps(meta))
 for r in pd.read_csv('templates.csv').itertuples(index=False):
  p=r._asdict();date=p.pop('date');digest=p.pop('sha256')
  f=Path('static',r.layer+'-'+date+'.fits')
  if not f.exists():f.write_bytes(get('https://www.legacysurvey.org/viewer/fits-cutout',params=p))
  if hashlib.sha256(f.read_bytes()).hexdigest()!=digest:print('Viewer file changed',r.layer,date)
def checksky():
 import paired
 t=pd.read_csv('tracks.csv').set_index('key')
 files=pd.read_csv('frames.csv')
 keep=set(files.key)
 for f in sorted(Path('cache').glob('*.fits')):
  if f.stem not in keep:continue
  p=Path('pix',f.stem)
  if not p.with_suffix('.json').exists():
   s,q,u,tpl,mat=measure(f,t.loc[f.stem])
   np.savez(p,q=q.astype(np.float32),u=u.astype(np.float32),tpl=tpl,mat=mat)
   p.with_suffix('.json').write_text(json.dumps(s))
 assert {f.stem for f in Path('pix').glob('*.json')}==keep
 paired.prep()
 assert len(list(Path('patch').glob('*.npz')))==len(pd.read_csv('patches.csv'))
def ps():
 from panscan import cut
 from panflux import allflux
 expected=pd.read_csv('pansurvey.csv')
 for r in expected.itertuples(index=False):
  if pd.isna(r.data_sha):continue
  f=Path('panpix',r.file+'.npz')
  if not f.exists():
   sec,_,lo,start,stop,sha=cut(r)
   np.savez_compressed(f,p=sec,lo=lo,start=start,stop=stop,sha=sha)
  assert str(np.load(f)['sha'])==r.data_sha
 allflux()
def rebuild():
 import paired,maps,art
 extract()
 paired.compute(paired.loadscene())
 import aperture
 aperture.extract()
 ps()
 # Verify against the published statistics before drawing the figures.
 allchecks(True)
 maps.map_table()
 subprocess.run([sys.executable,'-B','replay.py'],check=True)
 subprocess.run([sys.executable,'-B','art.py'],check=True)
if __name__=='__main__':
 obtain();checksky();rebuild()
