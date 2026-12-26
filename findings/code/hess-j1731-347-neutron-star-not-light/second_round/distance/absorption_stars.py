import sys; sys.path.insert(0,'work/absorption_map/scripts')
import numpy as np, pandas as pd
from geom import *
DD='work/dustmap/data/'
def get(which,zp=-.05,snr=6):
    if which.startswith('fake'):
        z=np.load(N+f'data/fake_{which[4:]}.npz'); return {k:z[k] for k in z.files}
    if which=='xp':
        s=pd.read_pickle(DD+'x.pkl'); s=s[(s.err_ext<.1)&(s.chi2_opt<5)&~(s.g4_ruwe>1.4)]; A=2.7*s.ext.values; eA=np.hypot(2.7*s.err_ext.values,.08)
    elif which=='gsp':
        s=pd.read_pickle(DD+'gsp.pkl').rename(columns=dict(parallax='g4_parallax',parallax_error='g4_parallax_error')); A=s.av_gspphot.values; eA=np.hypot((s.av_gspphot_upper-s.av_gspphot_lower).values/2,.15)
    else:
        s=pd.read_pickle(N+'data/gd_wide.pkl'); s=s[((s.extinction_4-s.extinction_2)/2<.35)&(s.chi2<10)&~(s.g4_ruwe>1.4)]; A=s.extinction_3.values; eA=np.hypot((s.extinction_4-s.extinction_2).values/2,.08)
    p=s.g4_parallax.values-zp; ep=np.hypot(s.g4_parallax_error.values,.01); k=(p/ep>snr)&np.isfinite(A)&(A>0)
    x,y=tan(s.ra.values,s.dec.values); return dict(x=x[k],y=y[k],ra=s.ra.values[k],dec=s.dec.values[k],p=p[k],ep=ep[k],A=A[k],eA=eA[k],lab=label(s.ra.values[k],s.dec.values[k]))
if __name__=='__main__':
    for w in ('decaps','xp','gsp'):
        s=get(w); d=1/s['p']; r=np.hypot(s['x']-.7,s['y']); print(w,len(d),'rmax',r.max().round(1),'n(>2)',(d>2).sum())
        print(' reg: n, n1.6-2, n2-2.5, n>2.5:',{k:(int((s['lab']==k).sum()),int(((s['lab']==k)&(d>1.6)&(d<=2)).sum()),int(((s['lab']==k)&(d>2)&(d<=2.5)).sum()),int(((s['lab']==k)&(d>2.5)).sum())) for k in range(3,22)})
