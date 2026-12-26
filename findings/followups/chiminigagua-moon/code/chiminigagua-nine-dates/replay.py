"""Offline numerical checks. Reconstruct the measurement, held-out test and predictions."""
import numpy as np
import pandas as pd
from dynamics import Orbit,ROOT
from evaluate import table,vectors,validation
from fit import fit_all
from inject import joined
from quality import visits
from control import run as control
from perturb import run as simulations
from clock import timing
from alignment import run as align
from planning import forecast,stress

def check():
    frames=table('frames')
    assert len(frames)==54 and frames.id.is_unique
    assert (frames.filt.value_counts().loc[['F350LP','F606W','F814W']]==[50,2,2]).all()
    a=fit_all()
    b=table('fits')
    assert a.id.equals(b.id)
    np.testing.assert_allclose(a[['E','N','ratio']],b[['E','N','ratio']],atol=.05)
    print('Recovered all 54 two-source fits.')
    v=visits(joined(),table('injections'))
    np.testing.assert_allclose(v[['E','N','sigma']],table('visits')[['E','N','sigma']],atol=.001)
    print(v[['visit','broad','n','E','N','n20','sigma']].round(2).to_string(index=False))
    sample=v[v.n20>=16]
    assert len(sample)==9 and sample.n.sum()==38
    m=Orbit(sample)
    base=m.solve(m.scan(100))
    cols=['period_day','axis_km','score','Dec10_km','mass_1e20kg']
    np.testing.assert_allclose(base.head(4)[cols],table('circular').head(4)[cols],rtol=.0002)
    print('Four leading circular fits')
    print(base.head(4)[cols].round(4).to_string(index=False))
    residuals=validation(v,base)
    print('Predictions without the three extra dates')
    print(residuals[residuals.branch.isin([0,3])][['branch','visit','period','offset_mas']].round(3).to_string(index=False))
    test=control()
    matches=0
    for name,g in test.groupby('id'):
        matches+=int(g[g.deg==0].improvement.iloc[0]>g[g.deg.between(40,320)].improvement.max())
    print('Stronger two-source improvement than all far-angle controls',matches,'of',test.id.nunique())
    assert matches==11
    result,params=simulations()
    print('Empirical perturbations within each of the four families')
    print(result.round(5).to_string(index=False))
    time=timing(params)
    print(time.round(3).to_string(index=False))
    np.testing.assert_allclose(time[['best_hours','during_window']],table('clock')[['best_hours','during_window']],atol=.001)
    print(align().head(2).round(2).to_string(index=False))
    windows=forecast()
    np.testing.assert_allclose(windows[['E','N']],table('windows')[['E','N']],atol=.01)
    print(windows[windows.utc.str.startswith('2027-02')].round(2).to_string(index=False))
    check_forecast=stress()
    columns=['min_sep_mas','max_sep_mas']
    np.testing.assert_allclose(check_forecast[columns],table('forecast_checks')[columns],atol=.01)
    print('Offline checks passed.')

if __name__=='__main__':
    check()
