"""Recalculate the spectral indices, control results and sensitivity tests offline."""
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d
from filters import ROOT,filters,sample,sums,grid_for,CASES,VISITS

def read(label):
    return pd.read_csv(ROOT/(label+'.csv'))

MODEL_KEYS=['coma','30K','40K','70K','100K']
DATA_KEYS=['M0',*VISITS,'M26','Chiron']
SPECTRA={name:g for name,g in read('spectra').groupby('target')}
TEMPLATES={name:g for name,g in read('templates').groupby('target')}
GRID=grid_for(SPECTRA['M0'].w.to_numpy())

def spectra(key='compact',smooth=1.,offset=0.,adjust=False,keep=VISITS):
    solar=SPECTRA['Sun']
    star=solar[key].to_numpy()
    correct=star/gaussian_filter1d(star,20)
    out={}
    for name,g in SPECTRA.items():
        y=g[key].to_numpy()
        if adjust and name not in ['M0','Eris','Sun']:
            y=y/np.interp(g.w,solar.w,correct)
        out[name]=sample(g.w.to_numpy(),y,GRID,smooth,offset)
    out['M26']=np.mean([out[name] for name in keep],axis=0)
    return out

def table(values):
    groups=np.stack(list(values.values()))
    t=pd.DataFrame(groups,index=values.keys(),columns=[f'b{i}' for i in range(8)])
    t[['R','Q','P']]=sums(groups)
    t['RQ']=t.R/t.Q
    t['PR']=t.P/t.R
    t['PQ']=t.P/t.Q
    return t

def measure(case='reference',model_offset=0.,**kwargs):
    response=filters(GRID,CASES[case])
    curves=spectra(**kwargs)
    for name,g in TEMPLATES.items():
        curves[name]=np.interp(GRID+.001*model_offset,g.w,g.value)
    t=table({k:response@v for k,v in curves.items()})
    t['short_margin']=t.R-t.loc[MODEL_KEYS[1:],'RQ'].max()*t.Q
    t['long_margin']=t.P-t.loc['coma','PR']*t.R
    return t

def sensitivities():
    tests={'reference':{}}
    for key in ['difference','raw','r150','r220','r300','r400']:
        tests[key]=dict(key=key)
    for case in list(CASES)[1:]:
        tests[case]=dict(case=case)
    for used in [VISITS[:2],VISITS[2:],*[[x for x in VISITS if x!=v] for v in VISITS]]:
        tests['+'.join(used)]=dict(keep=used)
    for offset in [-1.,-.7,-.4,.4,.7,1.]:
        for field in ['model_offset','offset']:
            tests[field+str(offset)]={field:offset}
    for smooth in [.8,.9,1.2,1.4]:
        tests['smooth'+str(smooth)]=dict(smooth=smooth)
    tests['star']=dict(adjust=True)
    rows=[]
    for label,kw in tests.items():
        t=measure(**kw)
        rows.append([label,t.loc['M26','RQ'],t.loc[MODEL_KEYS[1:],'RQ'].max(),
                     t.loc['M26','PR'],t.loc['coma','PR'],t.loc['Chiron','PR'],free_fit(t,'M26')])
    return pd.DataFrame(rows,columns=['test','R/Q','max_atm','P/R','coma','Chiron','free_fit'])

def blanks(t):
    d=read('offsets')
    result=[]
    cols=[f'b{i}' for i in range(8)]
    for name in DATA_KEYS:
        if name=='M26':
            a=d[d.target.isin(VISITS)].groupby(['dx','dy'])
            y=a[cols].mean().loc[a.size()==4].to_numpy()
        else:
            y=d[d.target==name][cols].to_numpy()
        r,q,p=sums(y).T
        s=r-t.loc[MODEL_KEYS[1:],'RQ'].max()*q
        l=p-t.loc['coma','PR']*r
        result.append([name,len(y),np.std(q),np.std(s),max(s),np.std(l),max(l),
                       sum(s>=t.loc[name,'short_margin']),sum(l>=t.loc[name,'long_margin'])])
    return pd.DataFrame(result,columns=['name','n','Qsd','short_sd','short_max','long_sd','long_max','ns','nl'])

def continuum_test(t):
    # Inject each published shape into a smooth approximation of the measured
    # background. Set one amplitude per model using Q, with no branch rescaling.
    full=SPECTRA['M0'].w.to_numpy()
    signal=[]
    for name in VISITS:
        g=SPECTRA[name]
        signal.append(sample(g.w.to_numpy(),g.compact.to_numpy(),full))
    h=filters(GRID)
    rows=[]
    for width in (2.5,4.,5.,8.,10.,15.):
        smooth=gaussian_filter1d(np.mean(signal,axis=0),width/1.79)
        baseline=np.interp(GRID,full,smooth)
        q=t.loc['M26','Q']-(h@baseline)[4]
        measurements={}
        for name in MODEL_KEYS:
            g=TEMPLATES[name]
            model=np.interp(GRID,g.w,g.value)
            combined=baseline+model*q/t.loc[name,'Q']
            measurements[name]=h@combined
        d=table(measurements)
        np.testing.assert_allclose(d.Q,t.loc['M26','Q'])
        rows.append([width,d.loc[MODEL_KEYS[1:],'RQ'].max(),d.loc['coma','PR']])
    return pd.DataFrame(rows,columns=['sigma_nm','max_atm_R/Q','coma_P/R'])

def omit_groups(t):
    rows=[]
    for i in range(4):
        for j in range(5,8):
            r=t.R-t[f'b{i}']
            p=t.P-t[f'b{j}']
            rq=r/t.Q
            pr=p/r
            rows.append([i,j,rq.M26,rq[MODEL_KEYS[1:]].max(),pr.M26,pr.coma,pr.Chiron])
    d=pd.DataFrame(rows,columns=['omitR','omitP','R/Q','max_atm','P/R','coma','Chiron'])
    assert ((d['R/Q']>d.max_atm)&(d['P/R']>d.coma)).all()
    return d

def displaced_wavelengths(t):
    # Retain spacing and evaluation grid, displace the measured spectrum.
    shifts=list(range(-43,-3))+list(range(4,43))
    h=filters(GRID)
    rows=[]
    for i in shifts:
        curves=spectra(offset=i*1.79)
        a=h@curves['M26']
        r,q,p=sums(a)
        rows.append([r-t.loc[MODEL_KEYS[1:],'RQ'].max()*q,p-t.loc['coma','PR']*r])
    arr=np.asarray(rows)
    margins=t.loc['M26',['short_margin','long_margin']].to_numpy()
    print('Displaced wavelengths',len(arr),'equal or higher short, long, both',
          *(arr>=margins).sum(axis=0),np.all(arr>=margins,axis=1).sum())

def detectors():
    t=read('rates')
    rows={}
    cols=[f'b{i}' for i in range(8)]
    for label,g in t.groupby('row'):
        rows[label]=g.groupby('visit')[cols].mean().mean().values
    return table(rows)

def all_mixtures(t,name):
    """Q-normalized nonnegative combinations constrained by the two branch sums."""
    from scipy.optimize import linprog
    u=t.loc[MODEL_KEYS]
    b=np.r_[t.loc[name,['RQ','PQ']].to_numpy(),1.]
    a=np.vstack([u.RQ,u.PQ,np.ones(len(u))])
    c=np.eye(len(u))[0]
    lo=linprog(c,A_eq=a,b_eq=b,method='highs')
    if lo.status==2:
        return [np.nan]*3
    hi=linprog(-c,A_eq=a,b_eq=b,method='highs')
    assert lo.success and hi.success
    # Minimize the largest absolute discrepancy for an individual group.
    cols=[f'b{i}' for i in range(8)]
    x=(u[cols].values/u.Q.values[:,None]).T
    y=t.loc[name,cols].values/t.loc[name,'Q']
    upper=np.column_stack([np.vstack([x,-x]),-np.ones(16)])
    fit=linprog(np.r_[np.zeros(len(u)),1],A_ub=upper,b_ub=np.r_[y,-y],
                A_eq=np.column_stack([a,np.zeros(3)]),b_eq=b,method='highs')
    assert fit.success
    np.testing.assert_allclose(np.max(abs(y-x@fit.x[:-1])),fit.fun)
    return [lo.fun,-hi.fun,fit.fun]

def free_fit(t,name):
    """Smallest maximum error if neither branch ratios nor amplitude are fixed."""
    from scipy.optimize import linprog
    u=t.loc[MODEL_KEYS]
    cols=[f'b{i}' for i in range(8)]
    x=(u[cols].values/u.Q.values[:,None]).T
    y=t.loc[name,cols].values/t.loc[name,'Q']
    upper=np.column_stack([np.vstack([x,-x]),-np.ones(16)])
    fit=linprog(np.r_[np.zeros(len(u)),1],A_ub=upper,b_ub=np.r_[y,-y],method='highs')
    assert fit.success
    np.testing.assert_allclose(np.max(abs(y-x@fit.x[:-1])),fit.fun)
    return fit.fun

def mixture_perturbations(t):
    # Add measured offset profiles as a perturbation, preserving correlations
    # among wavelength groups. These are overlapping and lack target noise.
    d=read('offsets')
    a=d[d.target.isin(VISITS)].groupby(['dx','dy'])
    cols=[f'b{i}' for i in range(8)]
    y=a[cols].mean().loc[a.size()==4].to_numpy()
    tests=[]
    for vec in y:
        mix=table({name:t.loc[name,cols].to_numpy()+(vec if name=='M26' else 0)
                   for name in ['M26',*MODEL_KEYS]})
        tests.append([*all_mixtures(mix,'M26'),free_fit(mix,'M26')])
    print('Offset scatter per group in units of M26 Q',(np.std(y,axis=0)/t.loc['M26','Q']).round(4))
    print('Perturbed mixtures, feasible',np.isfinite(np.array(tests)[:,0]).sum(),'of',len(y))
    print('Ranges (min coma, max coma, constrained and free residuals)')
    print(np.nanpercentile(tests,[0,50,100],axis=0).round(4))

def mixture_tests(t):
    tests={name:all_mixtures(t,name) for name in DATA_KEYS}
    for key in ['r150','r220','r300','r400','difference']:
        tests[key]=all_mixtures(measure(key=key),'M26')
    result=pd.DataFrame.from_dict(tests,orient='index',
        columns=['min_coma','max_coma','minimax_residual'])
    for name in tests:
        result.loc[name,'free_fit']=free_fit(t,name) if name in DATA_KEYS else free_fit(measure(key=name),'M26')
    return result

def mixture(t):
    # A post hoc demonstration of non-uniqueness, not an atmosphere retrieval.
    # Normalize all three shapes to Q=1 before mixing them.
    pool=t.loc[['coma','40K','70K']]
    a=np.vstack([pool.RQ,pool.PQ,np.ones(3)])
    b=np.r_[t.loc['M26',['RQ','PQ']].to_numpy(),1.]
    weights=np.linalg.solve(a,b)
    np.testing.assert_allclose(a@weights,b)
    band_cols=[f'b{i}' for i in range(8)]
    fit=weights@(pool[band_cols].to_numpy()/pool.Q.to_numpy()[:,None])
    residual=t.loc['M26',band_cols].to_numpy()/t.loc['M26','Q']-fit
    return weights,residual

def main():
    obs=read('observations')
    assert len(obs)==27 and obs.file.is_unique
    assert (obs.frame=='BARYCENT').all()
    assert sum(obs.target.isin(VISITS))==15
    t=measure()
    names=DATA_KEYS+['published',*MODEL_KEYS]
    print(t.loc[names,['R','Q','P','RQ','PR','PQ','short_margin','long_margin']].round(4).to_string())
    assert (t.loc[VISITS+['M0'],['short_margin','long_margin']]>0).all().all()
    np.testing.assert_allclose(t.loc['M26',['RQ','PR']].values,[1.219,.757],atol=.002)
    assert t.loc['Chiron','PR']<t.loc['coma','PR']
    weights,residual=mixture(t)
    print('Illustrative aggregate mixture (coma, 40 K, 70 K)',weights.round(4))
    print('Unfitted channel residuals, Q units',residual.round(4))
    assert (weights>0).all()
    print('All nonnegative combinations, NaN if exact branch match impossible')
    print(mixture_tests(t).round(4).to_string())
    mixture_perturbations(t)
    print('Sensitivity')
    values=sensitivities()
    assert ((values['R/Q']>values.max_atm)&(values['P/R']>values.coma)).all()
    print(values.round(3).to_string(index=False))
    print('Displaced spatial profiles')
    print(blanks(t).round(3).to_string(index=False))
    print('Adding the model spectra to a smooth source continuum')
    print(continuum_test(t).round(3).to_string(index=False))
    print('Dropping one short group and one long group')
    print(omit_groups(t).round(3).to_string(index=False))
    displaced_wavelengths(t)
    print('Instrument rows')
    print(detectors()[['R','Q','P','RQ','PR']].round(3).to_string())
    print('Widest aperture, pooled and individual P/Q')
    print(measure(key='r400').loc[DATA_KEYS,['P','Q','PQ']].round(3))
    print('Other controls in compact extraction')
    print(t.loc[['Eris','Sun'],['R','Q','P']])
    print('No ratios are interpreted for the ice and stellar controls.')
    print('All checks passed')
if __name__=='__main__':
    main()
