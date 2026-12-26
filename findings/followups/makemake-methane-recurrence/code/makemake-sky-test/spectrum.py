"""Fixed-wavelength tests of NRS1 difference spectra and measured sunlight."""
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
Q=3.31283
LINES=pd.read_csv(ROOT/'groups.csv').micron.to_numpy()
def filt(w,centres,width=.7):
    x=(w[None,:]-np.atleast_1d(centres)[:,None])*1000.
    support=abs(x)<2
    core=np.exp(-.5*(x/width)**2)*support
    side=(abs(x)>=2)&(abs(x)<4)
    valid=(support.sum(1)>=3)&((side&(x<0)).sum(1)>=1)&((side&(x>0)).sum(1)>=1)&(side.sum(1)>=3)
    with np.errstate(invalid='ignore',divide='ignore'):
        core=core/core.sum(1)[:,None]
        z=x-(x*side).sum(1)[:,None]/side.sum(1)[:,None]
        side=side*(1/side.sum(1)[:,None]+z*(z*core).sum(1)[:,None]/(z*z*side).sum(1)[:,None])
    result=core-side
    result[~valid]=np.nan
    return result
def evaluate(table):
    rows=[]
    grid=np.arange(-90,91)*.665
    for (cut,visit,dith,rank),t in table.groupby(['cut','visit','dith','rank'],sort=False):
        w=t.um.to_numpy()
        f=t.signal.to_numpy()/t.cont.iloc[0]
        values=filt(w,Q+grid/1000)@f
        others=np.delete(filt(w,LINES)@f,5)
        rec=dict(cut=cut,visit=visit,dith=dith,rank=rank,y=t.y.iloc[0],contrast=values[90],others=np.nanmean(others),n_other=np.isfinite(others).sum())
        for width in (.5,1.0):rec['q'+str(width)]=(filt(w,Q,width)@f)[0]
        rec['raw']=(filt(w,Q)@t.raw.to_numpy())[0]/t.cont.iloc[0]
        rec['off']=(filt(w,Q)@t.reference.to_numpy())[0]/t.cont.iloc[0]
        rows.append((rec,values))
    results=pd.DataFrame([x[0] for x in rows])
    m=np.stack([x[1] for x in rows])
    group=(results.cut==7)&(results['rank']==1)
    med=np.nanmedian(m[group],axis=0)
    cnt=np.isfinite(m[group]).sum(0)
    return results,pd.DataFrame(dict(offset_nm=grid,median=med,count=cnt))
