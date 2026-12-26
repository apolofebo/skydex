"""Recover the original survey pixels in a working copy."""
from nisp import *
import vis,nisp,subprocess
from types import SimpleNamespace
def euclid():
 for name,manifest,reader in [('nir','nirm.csv',nisp.one),('vis','vis-measures.csv',vis.one)]:
  Path(name).mkdir(exist_ok=True)
  def task(r):
   band=getattr(r,'band','')
   item=SimpleNamespace(id=r.id,band=band,ra=r.raVIS,dec=r.decVIS,utc=r.vis,uri=r.url.split('.edu/')[1])
   reader(item)
   data=json.load(open(Path(name,str(r.id)+band+'.json')))
   assert data['headerhash']==r.headerhash and data['sha256']==r.sha256
  with ThreadPoolExecutor(2) as ex:list(ex.map(task,pd.read_csv(manifest).itertuples()))
 for file in ['nanalysis.py','publish_data.py','visual.py','drop.py','art.py','replay.py']:
  subprocess.run([sys.executable,'-B',file],check=True)
def decam():
 from measure import measure
 root=Path('cache');root.mkdir(exist_ok=True)
 d=pd.read_csv('w84-files.csv')
 cols='key margin x y idx ext url ra dec band date mjd sha256'.split()
 for r in d.itertuples():
  f=root/(r.key+'.fits')
  if not f.exists():
   x=requests.get(r.url,timeout=180);x.raise_for_status()
   assert x.content.startswith(b'SIMPLE')
   f.write_bytes(x.content)
  with fits.open(f) as h:
   assert hashlib.sha256(h[1].data.astype('<f4').tobytes()).hexdigest()==r.sha256
  if r.status!='ok':continue
  f.with_suffix('.json').write_text(json.dumps({k:getattr(r,k) for k in cols}))
  a,q,u=measure(f,r)
  assert abs(a['raw']-r.raw)<.01
  print(r.key,a['raw'])
if __name__=='__main__':
 if 'ground' in sys.argv:decam()
 else:euclid()
