"""Orbit solutions, sensitivity checks and constraints from independent filters."""
import numpy as np
import pandas as pd
from dynamics import ROOT,Orbit,geometry,VIEWS,DIST,MAS,AU
from inject import joined

def table(name):
    return pd.read_csv(ROOT/(name+'.csv'))

def vectors(s):
    return s[['period_day','axis_km','angle','cos_i','phase']].to_numpy()

def variants(v,base):
    full=v[v.n20>=16].copy()
    tests={'reference':full,'include_low_recovery':v,
           'broad_only':full[full.broad],
           'original_six':full[full.broad & (full.visit!='ifoo05')],
           'equal_errors':full.assign(sigma=6.0),
           'larger_floor':full.assign(sigma=np.hypot(full.peraxis,6.)),
           'local_errors':full.assign(sigma=np.hypot(full.local68/1.51,3.))}
    for name in full.visit:
        tests['omit_'+name]=full[full.visit!=name]
    fits=joined()
    for label,part in [('F606W',fits[fits.filt=='F606W']),('F814W',fits[fits.filt=='F814W'])]:
        q=full.copy()
        for r in part.itertuples():
            use=q.visit==r.visit
            q.loc[use,['mjd','E','N']]=[r.mjd,r.E,r.N]
            q.loc[use,'sigma']*=np.sqrt(2)
        tests[label]=q
    for label,group in table('alternatives').groupby('test'):
        q=full.copy()
        for r in q.itertuples():
            sub=group[(group.visit==r.visit)&((group.filt=='F350LP')==r.broad)]
            q.loc[q.visit==r.visit,['E','N']]=sub[['E','N']].median().to_numpy()
        tests[label]=q
    results=[]
    for name,part in tests.items():
        result=Orbit(part).solve(vectors(base.iloc[:8]))
        result['test']=name
        result['n']=len(part)
        results.append(result)
    return pd.concat(results,ignore_index=True)

def validation(v,base):
    # Starting from each full-data alias, drop the July pair and the January date.
    fit=v[v.n20>=16].copy()
    train=fit[fit.broad & (fit.visit!='ifoo05')]
    test=fit[~fit.index.isin(train.index)]
    results=[]
    for j,w0 in enumerate(vectors(base.iloc[:8])):
        model=Orbit(train)
        f=model.fit(w0)
        pred=Orbit(test).predict(f.x)
        for r,y in zip(test.itertuples(),pred):
            off=np.linalg.norm([r.E-y[0],r.N-y[1]])
            results.append([j,f.x[0],2*f.cost,r.visit,r.E,r.N,*y,off,off/r.sigma])
    return pd.DataFrame(results,columns='branch period score visit measured_E measured_N predicted_E predicted_N offset_mas scaled'.split())

def run():
    v=table('visits')
    m=Orbit(v[v.n20>=16])
    base=m.solve(m.scan(100))
    ecc=m.solve(vectors(base.iloc[:24]),ecc=True)
    checks=variants(v,base)
    residuals=validation(v,base)
    for n,d in [('circular',base),('eccentric',ecc),('variants',checks),('heldout',residuals)]:
        d.to_csv(ROOT/(n+'.csv'),index=False,float_format='%.13g')
    print(base.head(5).round(4).to_string(index=False))
    print(ecc.head(5).round(4).to_string(index=False))
    print(checks.groupby('test').head(1)[['test','score','period_day','axis_km','mass_1e20kg','Dec10_km']].round(4).to_string(index=False))
    print(residuals.head(15).round(3).to_string(index=False))

if __name__=='__main__':
    run()
