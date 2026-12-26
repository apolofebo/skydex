"""Compare equal-colour insertions with real data. Keep one common angle across filters and dates."""
import numpy as np
import pandas as pd
from measure import ROOT,IM,META,VISITS,AST,X,Y,response,direction,fit_moon
from tests import read,stat,NAMES,reference

ROWS=list(META.iloc[:12].itertuples())
def sample(r,par,uv,mix=.5,blur=0.):
    a,b=par[:2]
    p=response(r.band,mix,blur)
    return np.maximum(0,p.ev(Y-b-uv[1],X-a-uv[0]))

def rotate(pos,deg):
    t=np.deg2rad(deg)
    return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])@pos

def controls():
    rng=np.random.default_rng(11169)
    par=read('centres').values
    result=read('photometry')
    cleaned=IM.copy()
    for r in ROWS:
        i=r.Index
        cleaned[i]-=result.moon.iloc[i]*sample(r,par[i],direction(r))
    rows=[]
    for test,flux,mix,blur in [('blank',0.,.5,0.),('neutral',.0048,.5,0.),
                               ('short_PSF',.0048,.25,0.),('long_PSF',.0048,.75,0.),
                               ('broader',.0048,.5,.2),('as_observed',.0048,.5,0.)]:
        for angle in range(60,301,5):
            cube=IM.copy() if test in ['as_observed','blank'] else cleaned.copy()
            pos=[rotate(direction(r),angle) for r in ROWS]
            if flux>0:
                for r,uv in zip(ROWS,pos):
                    i=r.Index
                    expected=flux*par[i,2]*sample(r,par[i],uv,mix,blur)
                    cube[i]+=rng.poisson(7*expected)/7
            data=[]
            for r,uv in zip(ROWS,pos):
                i=r.Index
                sub=reference(r,par,cube=cube)
                data.append(fit_moon(r,cube[i],par[i],uv,method='template',frame=sub)[0])
            stats=stat(data)
            if not flux:
                stats[3:6]=[np.nan]*3
            rows.append([test,angle,*stats,*data])
    return pd.DataFrame(rows,columns=['test','angle',*NAMES,*[r.id for r in ROWS]])
def summarize(z):
    measured=stat(read('photometry').ratio)
    for name,t in z.groupby('test'):
        d=t.excess_per1000.values
        print(name,len(t),'excess percentiles',np.percentile(d,[16,50,84]).round(3),
              'at least measured',int(sum(d>=measured[0])),'all six positive',int(sum(t.positive_pairs==6)))
        if name!='blank':
            print('colour percentiles',np.percentile(t.color,[16,50,84]).round(3),
                 'as blue',int(sum(t.color<=measured[3])))
if __name__=='__main__':
    d=controls()
    d.to_csv(ROOT/'controls.csv',index=False,float_format='%.8g')
    summarize(d)
