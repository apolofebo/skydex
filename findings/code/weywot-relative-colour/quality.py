"""Check calibrated WFPC2 data quality flags in the fitted regions."""
import io,hashlib,argparse
import numpy as np
import pandas as pd
from measure import ROOT,META,VISITS,X,Y,direction
from tests import read
from source import HST
def flags(local):
    from astropy.io import fits
    rows=[]
    checksums=[]
    for r in META.itertuples():
        if local is None:
            import requests
            req=requests.get(HST.format(r.id).replace('c0m.fits','c1m.fits'),timeout=120)
            req.raise_for_status()
            data=req.content
        else:
            data=(local/(r.id+'_c1m.fits')).read_bytes()
        with fits.open(io.BytesIO(data)) as h:
            assert h[1].header['DETECTOR']==1
            z=h[1].data[r.y-19:r.y+20,r.x-19:r.x+20]
            for y,x in np.argwhere(z!=0):
                rows.append([r.id,int(x-19),int(y-19),int(z[y,x])])
        checksums.append([r.id,hashlib.sha256(data).hexdigest()])
    return checksums,pd.DataFrame(rows,columns=['id','x','y','flag'])
def count(q):
    p=read('centres').values
    result=[]
    for r in META.itertuples():
        z=q[q.id==r.id]
        x=z.x.to_numpy();y=z.y.to_numpy()
        n=np.sum(np.hypot(x,y)<=4.8)
        if r.visit in VISITS:
            a,b=direction(r)+p[r.Index,:2]
            m=np.sum(np.hypot(x-a,y-b)<3.4)
        else:
            m=np.nan
        result.append([r.id,len(z),n,m])
    return pd.DataFrame(result,columns=['id','crop','primary','moon'])
if __name__=='__main__':
    from pathlib import Path
    ap=argparse.ArgumentParser()
    ap.add_argument('--cache',type=Path)
    checksums,q=flags(ap.parse_args().cache)
    if (ROOT/'quality.csv').exists():
        assert list(read('quality').sha256)==[h for key,h in checksums]
    q.to_csv(ROOT/'flags.csv',index=False)
    summary=count(q)
    result=pd.DataFrame(checksums,columns=['id','sha256']).merge(summary)
    print(summary.to_string(index=False))
    result.to_csv(ROOT/'quality.csv',index=False)
