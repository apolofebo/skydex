"""Recompute the alert residual and summarize CT1 planning tables offline."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from forecast import d,fit,at_alert,jacobian,sigma,matrices
import numpy as np
import pandas as pd

def check():
    t=pd.read_csv('rubin_test.csv')
    assert len(t)==78
    for v in [-4.,0.,4.]:
        z,_=fit(d,v)
        off,g=at_alert(z)
        pinv,_,_=jacobian(z)
        for stress,m in enumerate(matrices()):
            b=g[:,:5]@pinv@m
            val,vec=np.linalg.eigh(b@b.T)
            sd=np.sqrt(val[0])
            cross=abs(vec[:,0]@off)
            r=t[(t.vr==v)&(t.stress==stress)].iloc[0]
            np.testing.assert_allclose([cross,sd,np.linalg.norm(off),cross/np.hypot(sd,.12)],
                [r.across,r.sd_across,r.total,r.z120],atol=.0001)
    q=t[t.stress==0]
    print('Cross-axis residual range',q.across.min(),q.across.max())
    print('Alert uncertainty for formal 3 sigma',q.alert_sigma3.min(),q.alert_sigma3.max())
    h=pd.read_csv('robust.csv')
    print(h[h.vr==0].round(5).to_string(index=False))
    assert h[h.vr==0].cross.between(.185,.189).all()
    a=pd.read_csv('nights.csv')
    assert (a.min_span>=90).all() and (a.low_alt>=40).all()
    print('Jan 7 and highest velocity leverage night in each month')
    ids=[a[a.utc.str.startswith('2027-01-07')].index[0]]
    ids+=a.groupby(a.utc.str.slice(0,7)).sig_vr.idxmin().tolist()
    print(a.loc[ids].T.to_string())
    assert 199<a.loc[ids[0]].site_long<201
    assert 10<a.loc[ids[0]].site_if_long<12
    print(pd.read_csv('pairs_window.csv').nsmallest(1,'sig_vr'))
    print('CT1 alert check passed')
if __name__=='__main__':
    check()
