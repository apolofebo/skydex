from show import *
from fetch import base,ThreadPoolExecutor,requests
def download(job):
 f,url,_=job
 if Path(f).exists():return
 data=requests.get(url,timeout=50)
 data.raise_for_status()
 Path(f).write_bytes(data.content)
from pathlib import Path
import yaml,re
d=[]
Path('wcs').mkdir(exist_ok=True)
for v,n in [(2,5),(3,28)]:
 a=pd.read_parquet('visit%d.parquet'%v)
 z=read(str(v))
 m=a.iloc[list(map(int,z[z.n==n].ids.iloc[0].split(',')))].sort_values('mjd')
 d.append(m)
f1=pd.read_parquet('visit1.parquet')
samples=f1[f1.field.isin([1,2])].drop_duplicates('epoch')
if Path('more.csv').exists():samples=pd.concat([samples,pd.read_csv('more.csv')])
m=pd.concat(d).reset_index(drop=True)
print(m[['file','label','mjd','ra_psf','dec_psf','ab']].round(6).to_string(index=False))
m.to_csv('two.csv',index=False)
def get(k):
 name=k.replace('_cat.parquet','_wcs.asdf');f='wcs/'+name
 download((f,base+'roman/public/1049/L2/'+name,{}))
 if not Path(f).exists():return
 b=Path(f).read_bytes()
 z=yaml.safe_load(re.search(br'ephemeris: (\{[^}]+\})',b)[1])
 return [k]+[z[k] for k in ['time','spatial_x','spatial_y','spatial_z','velocity_x','velocity_y','velocity_z']]
with ThreadPoolExecutor(5) as p:
 states=list(p.map(get,list(m.file)+list(samples.file)))
pd.DataFrame([k for k in states if k is not None],columns='file t0 sx sy sz ux uy uz'.split()).to_csv('states.csv',index=False)
