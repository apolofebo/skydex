"""ZTF light curves of 60 neighbours (Gaia G 14.8 to 17.3, within 5 arcmin) from IRSA."""
import pandas as pd,numpy as np,requests,io,os
from concurrent.futures import ThreadPoolExecutor
from astropy.table import Table
G=Table.read('cache/gaia_t.csv').to_pandas();c=np.cos(np.radians(.5363));G['sep']=np.hypot((G.ra-105.938322)*c,G.dec+.536307)*3600;q=G[(G.g>14.8)&(G.g<17.3)&(G.sep>5)&(G.sep<300)].sort_values('sep')
iso=[all((np.hypot((G.ra-a)*c,G.dec-b)*3600>6)|(np.hypot((G.ra-a)*c,G.dec-b)*3600<.3)|(G.g>m+2.5)) for a,b,m in zip(q.ra,q.dec,q.g)];q=q[iso].head(60);print(len(q));os.makedirs('nb',exist_ok=True)
def one(r):
    p=f'nb/{r.source_id}.csv'
    if os.path.exists(p):return
    for _ in range(3):
        try:
            t=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params={'POS':f'CIRCLE {r.ra} {r.dec} 0.0003','FORMAT':'CSV'},timeout=120).text
            if t.startswith('oid'):open(p,'w').write(t);return
        except Exception:pass
if __name__=='__main__':
    with ThreadPoolExecutor(4) as p:list(p.map(one,q.itertuples()))
    print(len(os.listdir('nb')))
