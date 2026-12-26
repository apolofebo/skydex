"""Gaia DR4 epoch photometry of the white dwarf, its neighbour and all other stars of similar brightness within 1.8 arcmin (controls)."""
import requests,re,duckdb,pandas as pd,numpy as np,json
from getall import quad
B='https://gaia-dr4.eu-1.cdn77-storage.com/';g=pd.read_csv('gaia.csv');c=g[(g.g>18.9)&(g.g<20.)];ids=[str(s) for s in c.source_id];W='4199728320364746240'
def keys(p):return re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get(B,params={'prefix':p,'list-type':'2'},timeout=60).text)
F=set()
for z in {quad(s) for s in ids}:
    for n in range(12,0,-1):
        k=keys(f'Gaia/gdr4/Photometry/EpochPhotometry/data/region={z[:n]}/')
        if k:F|=set(k);break
print(len(ids),'sources',len(F),'files',flush=True);d=duckdb.connect();d.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120')
x=d.execute(f"SELECT CAST(source_id AS VARCHAR) sid,g_obs_time t,g_flux f,g_flux_error e,g_mag m,g_n_obs n,bp_flux,rp_flux FROM read_parquet({['https://cdn.gea.esac.esa.int/'+k for k in sorted(F)]}) WHERE source_id IN ({','.join(ids)}) ORDER BY sid,t").fetchdf();x.to_csv('gaia_epoch.csv',index=False);print(x.groupby('sid').agg(n=('f','count'),m=('m','median'),sd=('m','std')).to_string())
