"""Gaia DR4 double-line visit velocities (RvsEpochParametersDouble) for HD 56161."""
import re,requests,duckdb
from getall import quad
S='5605917350563237760';B='https://gaia-dr4.eu-1.cdn77-storage.com/'
def keys(p):return re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get(B,params={'prefix':p,'list-type':'2'},timeout=60).text)
z=quad(S)
for T in('RvsEpochParametersDouble','RvsTwoBodyOrbit'):
    pre=f'Gaia/gdr4/Spectroscopy/{T}/';t=requests.get(B,params={'prefix':pre,'list-type':'2','max-keys':'5'},timeout=60).text;print(re.findall('<Key>([^<]+)',t)[:5])
    K=[]
    for n in range(12,0,-1):
        K=keys(f'{pre}data/region={z[:n]}/')
        if K:break
    if not K:K=keys(pre)
    print(T,len(K),K[:2]);d=duckdb.connect();d.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120');x=d.execute(f"SELECT * FROM read_parquet({['https://cdn.gea.esac.esa.int/'+k for k in K]}) WHERE CAST(source_id AS VARCHAR)='{S}'").fetchdf();print(len(x),list(x.columns));x.to_csv(f'{T}.csv',index=False)
    if len(x):print(x.iloc[:,:].to_string()[:7000])
