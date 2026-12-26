"""Refit without pixels carrying any WFPC2 quality flag."""
from measure import ROOT,IM,META,X,Y,primary,fit_moon,direction
from tests import read,stat,NAMES,reference
from scipy.ndimage import map_coordinates
import numpy as np
import pandas as pd
import warnings

def run():
    flags=read('flags')
    good=np.ones_like(IM,dtype=bool)
    for r in META.itertuples():
        q=flags[flags.id==r.id]
        good[r.Index,q.y+19,q.x+19]=False
    p=np.array([primary(IM[r.Index],r,good=good[r.Index]) for r in META.itertuples()])
    out=[]
    for method in ['target_only','all']:
        ratios=[]
        for r in META.iloc[:12].itertuples():
            i=r.Index
            if method=='target_only':
                donor=reference(r,p)
            else:
                template=[]
                for j in META.index[(META.visit!=r.visit)&(META.band==r.band)]:
                    xy=[Y+19+p[j,1]-p[i,1],X+19+p[j,0]-p[i,0]]
                    usable=map_coordinates(good[j].astype(float),xy,order=1)>.999999
                    img=map_coordinates(IM[j],xy,order=1)*p[i,2]/p[j,2]
                    template.append(np.where(usable,img,np.nan))
                with warnings.catch_warnings():
                    warnings.filterwarnings('ignore','All-NaN slice encountered')
                    donor=np.nanmedian(template,axis=0)
            use=good[i]&np.isfinite(donor)
            ratios.append(fit_moon(r,IM[i]-donor,p[i],direction(r),good=use)[0])
        out.append([method,*stat(ratios),*ratios])
    return pd.DataFrame(out,columns=['mask',*NAMES,*META.id.iloc[:12].tolist()])
if __name__=='__main__':
    q=run()
    print(q.iloc[:,:8].round(4).to_string(index=False))
    q.to_csv(ROOT/'masked.csv',index=False,float_format='%.9g')
