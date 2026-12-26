"""Eclipse depth against time in ASAS-SN (2014-2026), one scale of depth and one slope per band; control: the same with the eclipse phase moved."""
import numpy as np,pandas as pd
from light import model,P0,Pi
from mass import ltt,AA,wt
from scipy.optimize import least_squares
d=pd.read_csv('asn.csv',comment='#');d['t']=d.bjd-2457000
SH=np.array([.1718,.7747,.8832,.3756])
def curve(t,db=0.):
    s=SH.copy();s[2]+=db;return model(np.r_[s,.016],t-ltt(t,AA,wt),90/86400)
def prep(band):
    g=d[(d.band==band)&(d.mag_err<.02)].sort_values('t');t=g.t.values;f=10**(-.4*(g.mag.values-10.22));cam=g.camera.astype(str).to_numpy(dtype=object).astype(str);return t,f,cam
def fit(t,f,cam,shift=0.,n=6,w0=None):
    m=curve(t+shift*Pi)-1;ph=2*np.pi*(t-P0)/Pi;yr=(t-2800)/365.25;C=(cam[:,None]==np.unique(cam)[None])*1.;season=np.floor((t-80)/365.25);S=(season[:,None]==np.unique(season)[None])*1.
    B=np.array([a*b for a in C.T for b in S.T if (a*b).sum()>8]).T
    inn=(m<-.01)*1.;X=np.c_[m,m*yr,np.cos(ph),np.sin(ph),np.cos(2*ph),np.sin(2*ph),B];ok=B.sum(1)>0;X,y=X[ok],f[ok];w=np.ones(len(y))
    for _ in range(12):
        q=np.linalg.lstsq(X*w[:,None],y*w,rcond=None)[0];r=y-X@q;s=1.4826*np.median(abs(r-np.median(r)));w=(abs(r)<4.5*s)*1.
    # errors by resampling nights
    nt=np.floor(t[ok]);u=np.unique(nt);rng=np.random.default_rng(1);Q=[]
    idx={a:np.where((nt==a)&(w>0))[0] for a in u}
    for _ in range(300):
        i=np.concatenate([idx[a] for a in rng.choice(u,len(u))]);Q.append(np.linalg.lstsq(X[i],y[i],rcond=None)[0][:2])
    Q=np.array(Q);return q[0],Q[:,0].std(),q[1]/q[0],(Q[:,1]/Q[:,0]).std(),s,int((m[ok]<-.03).sum()),(w==0).sum(),t.min(),t.max()
if __name__=='__main__':
    for band in 'Vg':
        t,f,c=prep(band)
        a=fit(t,f,c);print(band,'depth/TESS %.3f +- %.3f, change per year %.4f +- %.4f, scatter %.4f, in eclipse %d, cut %d, days %.0f..%.0f'%a)
        for cam in np.unique(c):
            i=c==cam
            if i.sum()>300:print('    camera',cam,i.sum(),'change per year %.4f +- %.4f, in eclipse %d'%(lambda z:(z[2],z[3],z[5]))(fit(t[i],f[i],c[i])))
