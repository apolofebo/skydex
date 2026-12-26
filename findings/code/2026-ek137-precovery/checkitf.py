"""Nearby ITF observations in the same sky and time window. Pass a local copy of https://minorplanetcenter.net/iau/ITF/itf.txt.gz."""
from datetime import datetime
from pathlib import Path
import os,sys,hashlib,gzip
import numpy as np,pandas as pd
p=Path(sys.argv[1]).resolve()
os.chdir(Path(__file__).resolve().parent)
a=pd.read_csv('complete.csv').query('used')
keys={(pd.Timestamp(d)+pd.Timedelta(days=k)).strftime('%Y %m %d').encode():i for i,d in enumerate(a.date) for k in [-1,0,1]}
print('SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
best=np.ones(len(a))*np.inf;lines=['']*len(a);counts=np.zeros(len(a),int)
m=a.mjd.values;u=a.ra.values;v=a.dec.values
with gzip.open(p,'rb') as fd:
 for i,l in enumerate(fd):
  key=l[15:25]
  if key not in keys:continue
  try:
   ra=15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600)
   dec=(int(l[45:47])+int(l[48:50])/60+float(l[51:56])/3600)*(-1 if l[44:45]==b'-' else 1)
   y,mo,d=l[15:32].split()
   t=(datetime(int(y),int(mo),int(float(d)))-datetime(1858,11,17)).days+float(d)%1
   for j in np.where(abs(t-m)<.02)[0]:
    counts[j]+=1
    h=np.sin(np.deg2rad(dec-v[j])/2)**2+np.cos(np.deg2rad(v[j]))*np.cos(np.deg2rad(dec))*np.sin(np.deg2rad(ra-u[j])/2)**2
    s=np.rad2deg(2*np.arcsin(np.sqrt(np.clip(h,0,1))))*3600
    if s<best[j]:best[j]=s;lines[j]=l.decode().strip()
  except Exception:continue
print(i+1,'total rows')
print(pd.DataFrame(dict(file=a.file,count=counts,closest_arcsec=best,line=lines)).to_string(index=False))
