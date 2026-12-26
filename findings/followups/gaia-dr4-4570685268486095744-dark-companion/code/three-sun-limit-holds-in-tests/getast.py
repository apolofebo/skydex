"""Gaia DR4 epoch astrometry in bulk: 240 single stars around the target (same scans, similar brightness) and 150 stars with known orbits."""
import pandas as pd,numpy as np,requests,os,io,zipfile,time,sys
from concurrent.futures import ThreadPoolExecutor
os.makedirs('ast',exist_ok=True);n=pd.read_csv('near_used.csv',dtype={'source_id':str});o=pd.read_csv('orb_used.csv',dtype={'source_id':str})   # near: 240 nearest DR4 stars, G 15.4-16.8, RUWE < 1.25; orb: 150 random DR4 astrometric orbits, period 1000-1500 d, G 14.5-16.8, significance > 40
I=['4570685268486095744']+list(n.source_id)+list(o.source_id)
def get(i):
    f=f'ast/{i}.csv'
    if os.path.exists(f):return 1
    for k in range(4):
        try:
            c=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(RETRIEVAL_TYPE='EPOCH_ASTROMETRY',ID=i,RELEASE='Gaia DR4',FORMAT='csv'),timeout=200).content
            if c.startswith(b'solution_id'):open(f,'wb').write(c);return 1
        except Exception:pass
        time.sleep(5)
    return 0
if __name__=='__main__':
    J=[I[0]];a,b=I[1:241],I[241:]
    for k in range(240):J+=a[k:k+1]+b[k:k+1]
    with ThreadPoolExecutor(6) as p:print(sum(p.map(get,J)),len(J))
