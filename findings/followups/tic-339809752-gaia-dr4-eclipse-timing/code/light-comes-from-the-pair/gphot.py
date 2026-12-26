"""Gaia DR4 epoch photometry of TIC 134813099."""
import requests,re,duckdb
from getall import quad
B='https://gaia-dr4.eu-1.cdn77-storage.com/';import sys;s=sys.argv[1]
def keys(p):return re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get(B,params={'prefix':p,'list-type':'2'},timeout=60).text)
z=quad(s)
for n in range(12,0,-1):
    k=keys(f'Gaia/gdr4/Photometry/EpochPhotometry/data/region={z[:n]}/')
    if k:break
d=duckdb.connect();d.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120')
x=d.execute(f"SELECT g_obs_time t,g_flux f,g_flux_error e,g_mag m,g_n_obs n,bp_flux,rp_flux FROM read_parquet({['https://cdn.gea.esac.esa.int/'+q for q in k]}) WHERE source_id={s} ORDER BY t").fetchdf();x.to_csv(sys.argv[2],index=False);print(len(x))
