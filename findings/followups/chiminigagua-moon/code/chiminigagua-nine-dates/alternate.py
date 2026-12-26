"""How sensitive are the two-source offsets to the assumed response and loss?"""
from fit import ROOT,FOCI,PSF,RectBivariateSpline,joint,pair,K,matrix
from rebuild import LOC,BANDS,local,eplane,fetch,PSF as URL
from inject import joined
import pandas as pd
import argparse
import numpy as np
from pathlib import Path

def stress(path=None):
    records=[]
    grids=[]
    for band in BANDS:
        expected=pd.read_csv(ROOT/'library.csv').set_index('band').loc[band,'sha256']
        raw=fetch(URL.format(band),expected) if path is None else (path/('b'+band+'.fits')).read_bytes()
        grids.append(eplane(raw,band))
    group=joined()
    data=np.loadtxt(ROOT/'detector.csv',delimiter=',').reshape(-1,17,17)[:,K]
    for tag,weight,scale in [('blue',.25,3.),('red',.65,3.),('tight',.45,2.),('loose',.45,4.5)]:
        print(tag,flush=True)
        for tpl,(x,y) in LOC.items():
            if tpl in BANDS:
                continue
            a,b=[local(g,x,y) for g in grids]
            s=(1-weight)*a+weight*b
            u=np.arange(-40,41)/4
            for i,f in enumerate(FOCI):
                PSF[tpl,f]=RectBivariateSpline(u,u,s[i,10:-10,10:-10])
        for r in group[group.keep].itertuples():
            q=data[r.Index]
            singles={f:joint(r,q,f,scale=scale) for f in FOCI}
            cost,f,m=pair(r,q,singles,np.r_[r.start_E,r.start_N],scale=scale)
            en=matrix(r)@m.x[4:6]
            records.append([tag,r.id,r.visit,r.filt,*en,m.x[-1],f])
    return pd.DataFrame(records,columns='test id visit filt E N ratio focus'.split())

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--local-psfs',type=Path)
    args=parser.parse_args()
    t=stress(args.local_psfs)
    t.to_csv(ROOT/'alternatives.csv',index=False,float_format='%.9g')
