"""The same fixed spectral line filter as in the detector check."""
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
