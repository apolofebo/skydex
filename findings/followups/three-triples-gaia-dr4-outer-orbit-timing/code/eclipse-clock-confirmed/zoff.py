"""Zero point of ASAS-SN and ZTF eclipses against the TESS template (same shape, Gaia's orbit included)."""
import numpy as np,pandas as pd,sys
from tess import *
from score import gaia,SG
import asn
from scipy.optimize import least_squares
D=pd.read_csv('tess_times.csv')
def ztf(tic):
    o=[]
    for f in 'gr':
        d=pd.read_csv(f'{tic}/ztf_{f}.csv');d=d[(d.catflags==0)&(d.magerr<.05)];d['z']=f+d.oid.astype(str);o.append(d)
    d=pd.concat(o);d=d[d.groupby('z').mag.transform('size')>25];return pd.DataFrame(dict(t=d.hjd-2457000,m=d.mag-d.groupby('z').mag.transform('median'),z=d.z))
for tic in [int(a) for a in sys.argv[1:]] or list(C.index):
    S=sorted(D[(D.tic==tic)&(D.rms<.05)].sector);d=D[(D.tic==tic)&(D.rms<.05)];sh={}
    for _ in range(4):
        q=template(tic,S,sh=sh)
        for k in S:x=shift(tic,k,q,g0=sh.get(k,0));sh[k]=x[0];sh['a',k]=x[2]
    y=np.array([sh[k]*1440 for k in S]);t=d.btjd.values;s=SG.get(tic,1);X=np.c_[np.ones(len(t)),t];lin=np.linalg.lstsq(X,y-s*gaia(tic,t),rcond=None)[0]
    pred=lambda t:lin[0]+lin[1]*t+s*gaia(tic,t)      # delay in min of the template clock
    H=16;P=PI[tic]
    src=[('ASAS-SN',asn.load(tic).assign(t=lambda d:d.bjd-2457000,z=lambda d:d.z2))]
    try:src.append(('ZTF',ztf(tic)))
    except FileNotFoundError:pass
    for nm,e in src:
        e=e[e.t<1e9];t2=e.t.values;m=e.m.values;z=pd.factorize(e.z)[0];p0=pred(t2);w=smear(P,H,0.);W=np.ones(len(t2))
        def mod(x,i=slice(None)):c,s_=design(t2-T0[tic]-(p0+x[0])/1440,P,H);v=-1.0857*((c*w)@q[:H]+(s_*w)@q[H:])*x[1];return v
        def res(x):r=m-mod(x);n=np.bincount(z,W)+1e-9;return (r-(np.bincount(z,W*r)/n)[z])*W
        b=None
        for a in(-12,-4,4,12):
            W[:]=1;o=least_squares(res,[a,1.],loss='soft_l1',f_scale=.02,x_scale=[2,.1])
            if b is None or o.cost<b.cost:b=o
        x=b.x
        for _ in range(4):r=res(x);s0=1.4826*np.median(abs(r[W>0]));W[:]=1;r=res(x);W[:]=abs(r)<4*s0;o=least_squares(res,x,x_scale=[2,.1]);x=o.x
        r=res(x);v=(r**2).sum()/W.sum();J=np.linalg.inv(o.jac.T@o.jac)*v;print(tic,nm,'n',int(W.sum()),'offset against TESS %.1f +- %.1f min, depth ratio %.2f, scatter %.3f'%(x[0],J[0,0]**.5,x[1],v**.5),flush=True)
