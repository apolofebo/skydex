"""Small ZTF image cutouts around the star (IRSA), all bands."""
import numpy as np,pandas as pd,requests,os,sys,time
from concurrent.futures import ThreadPoolExecutor
if not os.path.exists('imgs.csv'):open('imgs.csv','wb').write(requests.get('https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS=289.941261,-11.040645&ct=csv',timeout=300).content)
d=pd.read_csv('imgs.csv');d=d[(d.imgtypecode=='o')&(d.infobits<2**25)&(d.seeing<3.2)].sort_values('seeing');d['night']=np.floor(d.obsjd);d['rk']=d.groupby(['filtercode','night']).cumcount();d=d.sort_values(['rk','seeing']);os.makedirs('cut',exist_ok=True);S=requests.Session()
def url(r):
    f=str(int(r.filefracday)).zfill(14);return f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(r.field):06d}_{r.filtercode}_c{int(r.ccdid):02d}_o_q{int(r.qid)}_sciimg.fits?center=289.941261,-11.040645&size=75arcsec&gzip=false'
def get(r):
    p=f'cut/{int(r.pid)}.fits'
    if os.path.exists(p):return 1
    for _ in range(4):
        try:
            x=S.get(url(r),timeout=60)
            if x.ok and x.content[:6]=='SIMPLE'.encode():open(p,'wb').write(x.content);return 1
        except Exception:pass
        time.sleep(4)
    return 0
if __name__=='__main__':
    print(d.groupby(['filtercode','field','rcid']).agg(n=('pid','size'),s=('seeing','median')))
    L=[r for _,r in d.iterrows()];print(url(L[0]),get(L[0]))
    with ThreadPoolExecutor(4) as p:print(sum(p.map(get,L)),len(L))
