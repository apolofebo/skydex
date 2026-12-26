"""Gaia DR4 epoch photometry and ZTF light curves of TIC 165413845, folded on the eclipse clock."""
import re,requests,duckdb,numpy as np,pandas as pd,io
from getall import quad
S='735368430517445120';B='https://gaia-dr4.eu-1.cdn77-storage.com/';z=quad(S)
for n in range(12,0,-1):
    k=re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get(B,params={'prefix':f'Gaia/gdr4/Photometry/EpochPhotometry/data/region={z[:n]}/','list-type':'2'},timeout=60).text)
    if k:break
c=duckdb.connect();c.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120');d=c.execute(f"SELECT g_obs_time,g_flux,g_flux_error,g_mag,bp_flux,bp_flux_error,rp_flux,rp_flux_error,transit_proc_flags FROM read_parquet({['https://cdn.gea.esac.esa.int/'+x for x in k]}) WHERE source_id={S} ORDER BY g_obs_time").fetchdf();d.to_csv('gaia_epoch.csv',index=False)
P,T0=16.65418,2459618.13235
d['ph']=((d.g_obs_time+2455197.5-T0)/P+.5)%1-.5;d['rel']=d.g_flux/d.g_flux.median();print(len(d),d.rel.std());print(d[(d.rel<.98)|(abs(d.ph)<.02)][['g_obs_time','rel','ph']].to_string())
t=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params={'POS':'CIRCLE 159.706323 29.706003 0.0006','FORMAT':'csv'},timeout=300).text;z=pd.read_csv(io.StringIO(t));z.to_csv('ztf_raw.csv',index=False)
z=z[z.catflags==0];z['ph']=((z.hjd-T0)/P+.5)%1-.5
for f,g in z.groupby('filtercode'):
    m=g.groupby('oid').mag.transform('median');r=g.mag-m;print(f,len(g),g.mag.median(),r.std());h=(r>.05);print(g[h].assign(r=r)[['hjd','r','ph']].to_string()[:1800])
