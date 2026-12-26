"""Offline reconstruction of the tests from per-pointing measurements."""
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
ALL=[2,3,1,13]
LABELS={2:'Feb 3',3:'Feb 4',1:'Feb 6',13:'Jun 10'}
IDEAL=(.15-.15**2/1.6)/(.40-.40**2/1.6)

def read(name):
    return pd.read_csv(ROOT/(name+'.csv'))

def stack(t,visits,key):
    # First within each visit, then give every date the same weight.
    q=t[t.visit.isin(visits)]
    return q.groupby(['visit',key]).mean(numeric_only=True).groupby(key).mean()

def measurements(p,visits):
    tab=stack(p,visits,'kind')
    result=tab[['r150','r400']].copy()
    result['fraction']=result.r150/result.r400
    return result

def control(p,s,visits):
    tab=measurements(p,visits)
    primary=tab.loc['primary']
    q=stack(s,visits,'offset')
    assert len(q)==162
    vals=[]
    for label,coef in [('ideal',IDEAL),('wind',tab.loc['wind','fraction']),
                       ('airy',tab.loc['airy','fraction']),('compact',tab.loc['continuum','fraction'])]:
        obs=primary.r150-coef*primary.r400
        kinds=['','faint_','matched_','wind_','compact_'] if label=='wind' else ['']
        for src in kinds:
            delta=q[src+'inner']-coef*q[src+'outer']
            vals.append([label,src or 'none',coef,obs,delta.mean(),delta.std(),
                delta.min(),delta.max(),(delta>=obs).sum()])
    return pd.DataFrame(vals,columns='model injection ratio observed mean scatter min max at_least'.split())

def stamp_check(p,maps):
    offsets=(np.arange(20)+.5)/20-.5
    for (visit,dither),img in maps.groupby(['visit','dither']):
        measured=p[(p.visit==visit)&(p.dither==dither)].set_index('kind')
        dx=img.x.values[:,None,None]+offsets[:,None]
        dy=img.y.values[:,None,None]+offsets[None,:]
        for key,r in [('r150',1.5),('r400',4.)]:
            frac=(np.hypot(dx,dy)<r).mean((1,2))
            for im,ref in [('signal','primary'),('compact','continuum'),('wind','wind')]:
                scale=1 if im=='signal' else measured.loc[ref,'r400']
                assert np.isclose(frac@img[im],measured.loc[ref,key]/scale,atol=.0001)

def differential(d,visits,mode):
    q=stack(d[d['mode']==mode],visits,'index')
    assert len(q)==191
    off=(q.index.to_numpy()-90)*.665
    control=(abs(off)>=6)&(q.index<181)
    assert control.sum()==162
    columns=[]
    for label in ['continuum_minus_wind','continuum_minus_unblurred','continuum_minus_airy','wind_minus_continuum','primary_after_wind_moon','moon_after_wind_primary']:
        x=q.loc[control,label]
        y=q.loc[90,label]
        other=q.loc[181:,label].drop(186).mean()
        columns.append([label,y,other,x.std(),x.min(),x.max(),sum(x>=y)])
    return pd.DataFrame(columns,columns='shape Q others scatter min max at_least'.split())

def run():
    p,s,m,d=map(read,('profiles','shifts','maps','differential'))
    t=read('input')
    assert len(t)==19 and len(t[t.sky.notna()])==15
    stamp_check(p,m)
    distance=read('distance')
    r=np.linalg.norm(distance[['x','y','z']],axis=1)
    print('Webb distances, au',np.round(r,4))
    print('Aperture radii, km',np.round(np.outer(r,[.15,.4])*149597870.7*np.deg2rad(1/3600)))
    print('Per-visit concentration')
    for visit in ALL:
        q=measurements(p,[visit])
        a=q.loc['primary']
        print(LABELS[visit],a.round(4).to_dict())
        assert a.fraction>IDEAL
    primary=p[p.kind=='primary']
    assert len(primary)==15
    print('Above ideal per exposure',sum(primary.r150>IDEAL*primary.r400))
    print('Mean-filter excess in two apertures and the ratio of means')
    tbl=measurements(p,ALL)
    print(tbl.drop(index=['line'+str(i) for i in range(10)]).round(4).to_string())
    print('Exclude one visit',[(v,measurements(p,[j for j in ALL if j!=v]).loc['primary','fraction'].round(4)) for v in ALL])
    print('Concentration in individual pointings',np.round((primary.r150/primary.r400).values,3))
    for visits in ([2,3],[1,13],ALL):
        print('Visits',visits,measurements(p,visits).loc['primary'].round(4).to_dict())
        result=control(p,s,visits)
        print(result.round(4).to_string(index=False))
        assert (result[result.injection.isin(['wind_','faint_','matched_'])].at_least==0).all()
        print('Direct dither differences on pipeline data')
        print(differential(d,visits,'raw').round(4).to_string(index=False))
    print('Dither differences with clipping')
    print(differential(d,ALL,'clipped').round(4).to_string(index=False))
    assert np.isclose(tbl.loc['primary','fraction'],.601,atol=.001)
    print('All checks passed')
if __name__=='__main__':
    run()
