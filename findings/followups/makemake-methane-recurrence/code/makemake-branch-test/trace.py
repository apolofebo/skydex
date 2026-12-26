"""Extract numerical samples from Protopapa et al. 2025, Figure 5, CC BY 4.0.
DOI 10.3847/2041-8213/adfe63. See README for attribution and limits."""
import hashlib
import sys
from pathlib import Path
import numpy as np
import pymupdf
import requests
from filters import save

URL='https://iopscience.iop.org/article/10.3847/2041-8213/adfe63/pdf'
HASH='109a025cadd42dff8b5cb2f88480ac40de0c3b2b3d7de4d8f74368ab57f572d9'

def digitize(raw):
    doc=pymupdf.open(stream=raw,filetype='pdf')
    d=doc[6].get_drawings()
    # Tick positions in PDF points. Figure 5(b,c) share their x-axis.
    x30,x35=d[1314]['rect'].x0,d[1319]['rect'].x0
    yb,yc=d[998]['rect'].y0,d[1403]['rect'].y0
    scale=(d[950]['rect'].y0-d[966]['rect'].y0)/2.
    np.testing.assert_allclose([x30,x35,yb,yc,scale],
        [398.5764,463.6827,169.815,335.0332,47.682],atol=.002)
    rows=[]
    for key,idx in zip(['published','coma','30K','40K','70K','100K'],[929,930,1434,1409,1404,1313]):
        items=d[idx]['items']
        assert all(elem[0]=='l' for elem in items)
        vertices=np.array([items[0][1],*[elem[-1] for elem in items]])
        x=3.30+(vertices[:,0]-x30)*.05/(x35-x30)
        y=((yb if idx<1000 else yc)-vertices[:,1])/scale
        for i in np.argsort(x):
            if 3.254<x[i]<3.39:
                rows.append(dict(target=key,w=x[i],value=y[i]))
    save(rows,'templates')

if __name__=='__main__':
    if len(sys.argv)>1:
        raw=Path(sys.argv[1]).read_bytes()
    else:
        r=requests.get(URL,timeout=120)
        r.raise_for_status()
        raw=r.content
    if hashlib.sha256(raw).hexdigest()!=HASH:
        print('PDF hash changed. Check published version and vector geometry.')
    digitize(raw)
