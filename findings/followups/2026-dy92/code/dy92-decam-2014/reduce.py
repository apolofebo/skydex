"""Full DECam image rebuild. Usage from the code directory: python reduce.py cache"""
from frames import *
from difference import run
from stack import extract
from pathlib import Path
import subprocess
cache=Path(sys.argv[1])
cache.mkdir(exist_ok=True,parents=True)
d=pd.read_csv('images.csv',float_precision='round_trip')
out=[]
for r in d.itertuples(index=False):
 row,score,sky=measure(r,cache)
 out.append(row)
 print(r.key,round(row['z'],3),flush=True)
d.merge(pd.DataFrame(out),on='key').to_csv('measured.csv',index=False)
for year in ('2017','2024'):run(cache,year)
extract(cache)
