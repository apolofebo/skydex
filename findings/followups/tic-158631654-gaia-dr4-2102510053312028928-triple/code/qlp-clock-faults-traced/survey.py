"""Pick random stars from the TESS-SPOC target list of each sector and fetch both light curves."""
import sys,os,requests,numpy as np
from concurrent.futures import ThreadPoolExecutor
from qget import fetch
def stars(s,n,seed=1):
    f=f'lists/s{s}.csv'
    if not os.path.exists(f):
        r=requests.get(f'https://archive.stsci.edu/hlsps/tess-spoc/target_lists/s{s:04d}.csv',timeout=300);open(f,'wb').write(r.content)
    L=[l.split(',') for l in open(f) if l[:1].isdigit()];r=np.random.default_rng(seed*1000+s);return [(int(L[i][0]),float(L[i][1]),float(L[i][2])) for i in r.choice(len(L),n,replace=False)]
def one(a):
    s,(tic,ra,de)=a
    if fetch(tic,s,'QLP') and fetch(tic,s,'SPOC'):return s,tic,ra,de
if __name__=='__main__':
    a,b,n=map(int,sys.argv[1:4])
    for s in range(a,b+1):
        try:S=stars(s,n)
        except Exception as e:print(s,'list failed',repr(e)[:80],flush=True);continue
        with ThreadPoolExecutor(4) as ex:R=[x for x in ex.map(one,[(s,q) for q in S]) if x]
        with open('stars.csv','a') as o:o.writelines('%d,%d,%.6f,%.6f\n'%x for x in R)
        print(s,len(R),flush=True)
