"""ZTF g, r, i light curves and Gaia DR4 epoch photometry. Usage: get.py name source_id ra dec"""
import requests,io,re,sys,duckdb,pandas as pd
from getall import quad
nm,S,RA,DE=sys.argv[1:5];o=[]
B='https://gaia-dr4.eu-1.cdn77-storage.com/';z=quad(S)
for n in range(12,0,-1):
    k=re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get(B,params={'prefix':f'Gaia/gdr4/Photometry/EpochPhotometry/data/region={z[:n]}/','list-type':'2'},timeout=60).text)
    if k:break
c=duckdb.connect();c.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120');d=c.execute(f"SELECT g_obs_time,g_flux,g_flux_error,g_mag,bp_flux,bp_flux_error,rp_flux,rp_flux_error FROM read_parquet({['https://cdn.gea.esac.esa.int/'+x for x in k]}) WHERE source_id={S} ORDER BY g_obs_time").fetchdf();d.to_csv(nm+'_gaia.csv',index=False);print('gaia',len(d),flush=True)
for f in 'gri':
    t=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params=dict(POS=f'CIRCLE {RA} {DE} 0.0004',BANDNAME=f,FORMAT='CSV',BAD_CATFLAGS_MASK=32768),timeout=600).text;d=pd.read_csv(io.StringIO(t));print(f,len(d),d.groupby('oid').agg(n=('mag','count'),m=('mag','median')) if len(d) else t[:200],flush=True);o.append(d)
pd.concat(o)[['oid','hjd','mag','magerr','filtercode','field','catflags']].to_csv(nm+'_ztf.csv',index=False)
