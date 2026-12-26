"""Gaia DR4 visit velocities for a list of source ids, from the public parquet files."""
import re,requests,duckdb,pandas as pd
def quad(sid):
    hp=int(sid)>>35;b,rem=hp>>24,hp&((1<<24)-1);return {10:'A',11:'B'}.get(b,str(b))+''.join(str((rem>>(2*i))&3) for i in range(11,-1,-1))
keys={}
def files(sid):
    z=quad(sid)
    for n in range(8,0,-1):
        if z[:n] not in keys:keys[z[:n]]=re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get('https://gaia-dr4.eu-1.cdn77-storage.com/',params={'prefix':f'Gaia/gdr4/Spectroscopy/RvsEpochParametersSingle/data/region={z[:n]}/','list-type':'2'},timeout=60).text)
        if keys[z[:n]]:return keys[z[:n]]
    return []
def fetch(ids):
    F=sorted({k for s in ids for k in files(s)});print(len(F),'files');c=duckdb.connect();c.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120; SET http_retries=5')
    return c.execute(f"SELECT CAST(source_id AS VARCHAR) source_id,obs_time_rv t,radial_velocity v,radial_velocity_error e,CAST(rv_validity_flag AS VARCHAR) valid FROM read_parquet({['https://cdn.gea.esac.esa.int/'+k for k in F]}) WHERE source_id IN ({','.join(ids)}) ORDER BY source_id,obs_time_rv").fetchdf()
if __name__=='__main__':
    t=pd.read_csv('targets.csv',dtype=str);fetch(list(t.source_id)).to_csv('targets_rv.csv',index=False)
