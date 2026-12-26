"""Do Gaia's single velocities swing with the inner pair (eclipse period) or only with the outer orbit?"""
import numpy as np,pandas as pd
from tess import C,PI,T0
from score import shp,kep,SG
R=pd.read_csv('rv.csv');rng=np.random.default_rng(3)
for tic in C.index:
    d=R[(R.tic==tic)&(R.valid==True)&R.v.notna()];g=C.loc[tic];P=g.outer_period_d;t=d.t.values+2455197.5-2457000;v=d.v.values;e=np.hypot(d.e.values,3)
    E=kep(2*np.pi*(t-g.t_periastron_btjd)/P,g.eccentricity);nu=2*np.arctan2((1+g.eccentricity)**.5*np.sin(E/2),(1-g.eccentricity)**.5*np.cos(E/2));w=np.radians(g.arg_periastron_deg);out=np.cos(nu+w)+g.eccentricity*np.cos(w)
    def fit(X,vv=None):
        y=v if vv is None else vv;W=np.ones(len(y))/e
        for _ in range(25):
            q=np.linalg.lstsq(X*W[:,None],y*W,rcond=None)[0];r=y-X@q;s=max(1.4826*np.median(abs(r)),3);W=1/np.hypot(s,e)/np.maximum(1,abs(r)/(1.5*s))**.5
        return q,r,1.4826*np.median(abs(r-np.median(r)))
    O=np.ones(len(t));ph=2*np.pi*(t-T0[tic])/PI[tic]
    a=fit(np.c_[O,out]);b=fit(np.c_[O,out,np.sin(ph),np.cos(ph)]);K=np.hypot(*b[0][2:])
    # control: 2000 random inner periods near the true one
    Z=[]
    for p in PI[tic]*(1+rng.uniform(-.1,.1,500)):
        f=2*np.pi*(t-T0[tic])/p;Z.append(fit(np.c_[O,out,np.sin(f),np.cos(f)])[2])
    print(tic,'n',len(t),'scatter: raw %.1f, outer orbit only %.1f (K %.1f), + inner period %.1f'%(1.4826*np.median(abs(v-np.median(v))),a[2],a[0][1],b[2]),'inner K %.1f (sin %.1f cos %.1f), outer K then %.1f'%(K,b[0][2],b[0][3],b[0][1]),'| random periods as good %.3f'%(np.array(Z)<=b[2]).mean(),'| timing sign',SG.get(tic,1),'Gaia err',np.median(d.e))
