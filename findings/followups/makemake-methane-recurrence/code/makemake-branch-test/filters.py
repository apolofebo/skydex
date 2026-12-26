"""Measure identical local contrasts on the G395M grid."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d

ROOT=Path(__file__).resolve().parent
CENTRES=pd.read_csv(ROOT/'groups.csv').micron.to_numpy()[1:9]
VISITS=['M1','M2','M3','M4']
DEFAULT=(2.8,3.3,6.,1.25)
CASES={'reference':DEFAULT,'narrow':(2.,2.5,5.,1.),
       'middle':(2.4,2.9,5.5,1.2),'wide':(3.,3.5,6.5,2.),
       'flat':(3.5,4.,6.5,4.)}

def filters(w,params=DEFAULT,centres=CENTRES):
    """Gaussian mean minus a line fitted to the two local sidebands, in nm."""
    width,low,high,sigma=params
    x=(w[None,:]-centres[:,None])*1000
    signal=np.exp(-.5*(x/sigma)**2)*(abs(x)<width)
    signal/=signal.sum(axis=1)[:,None]
    side=(abs(x)>=low)&(abs(x)<=high)
    assert ((x*side).min(axis=1)<0).all() and ((x*side).max(axis=1)>0).all()
    z=x-(x*side).sum(axis=1)[:,None]/side.sum(axis=1)[:,None]
    fit=side*(1/side.sum(axis=1)[:,None]+z*(z*signal).sum(axis=1)[:,None]/(z*z*side).sum(axis=1)[:,None])
    response=signal-fit
    assert np.max(abs(response@np.stack([w,np.ones_like(w)]).T))<1e-10
    return response

def sample(w,y,grid,smooth=1.,offset=0.):
    if np.median(np.diff(w))<.001:
        y=gaussian_filter1d(y,smooth/.665)
    return np.interp(grid+.001*offset,w,y)

def grid_for(w):
    return w[(w>3.257)&(w<3.379)]

def sums(scores):
    return np.array([scores[..., :4].sum(axis=-1),scores[...,4],scores[...,5:].sum(axis=-1)]).T

def save(rows,name):
    pd.DataFrame(rows).to_csv(ROOT/(name+'.csv'),index=False,float_format='%.10g')
