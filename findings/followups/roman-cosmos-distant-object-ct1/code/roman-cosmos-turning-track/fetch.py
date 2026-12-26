from pathlib import Path
from index import base
import requests,hashlib,csv
from concurrent.futures import ThreadPoolExecutor
s=Path('data');s.mkdir(exist_ok=True)
rows=[r for r in csv.DictReader(open('all.csv')) if r['key'].endswith('cat.parquet')]
def load(r):
 k=r['key'];f=s/Path(k).name
 if f.exists(): return f
 try:
  y=requests.get(base+k,timeout=20);y.raise_for_status()
  assert y.content[:4]==b'PAR1' and len(y.content)==int(r['bytes'])
  f.write_bytes(y.content)
  print(f.name,flush=True);return f
 except Exception as e: print('FAIL',f.name,str(e)[:43],flush=True)
def run(todo,n=5):
 with ThreadPoolExecutor(n) as ex: list(ex.map(load,todo))
if __name__=='__main__':
 import sys
 if 'early' in sys.argv:
  todo=[r for r in rows if 'wfi01_' in r['key'] and '_0001_' in r['key']]
 elif len(sys.argv)>1:todo=[r for r in rows if any(j in r['key'] for j in sys.argv[1:])]
 else:todo=rows
 run(todo)
