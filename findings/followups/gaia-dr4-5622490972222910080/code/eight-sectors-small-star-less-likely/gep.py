"""Gaia DR4 epoch photometry of the star and its neighbours (public parquet files)."""
import requests,re,duckdb,pandas as pd
from getall import quad
B='https://gaia-dr4.eu-1.cdn77-storage.com/'
g=pd.read_csv('near.csv',dtype={'source_id':str});ids=list(g[(g.g<19)].source_id)
def keys(p):return re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get(B,params={'prefix':p,'list-type':'2'},timeout=60).text)
F=set()
for z in {quad(s) for s in ids}:
    for n in range(12,0,-1):
        k=keys(f'Gaia/gdr4/Photometry/EpochPhotometry/data/region={z[:n]}/')
        if k:F|=set(k);break
print(len(ids),len(F),flush=True);d=duckdb.connect();d.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120')
x=d.execute(f"SELECT CAST(source_id AS VARCHAR) sid,* EXCLUDE(source_id) FROM read_parquet({['https://cdn.gea.esac.esa.int/'+k for k in sorted(F)]}) WHERE source_id IN ({','.join(ids)}) ORDER BY sid,g_obs_time").fetchdf();x.to_csv('gaia_epoch.csv',index=False);print(list(x.columns));print(x.groupby('sid').size())
