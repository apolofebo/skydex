# fast version of the fading test: analytic light left over + grid in time and crossing time; 5-second Gaia light
import sys,glob,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
from ccdread import read
from multiprocessing import Pool
T0=np.arange(-70,70.1,2.);H=np.array([4,7,10,13,16,19,22,25,28,31,34,37,40,45,50,56,63,72,85,100,130,170,250,400.]);SG=np.array([1.,-1.])
G=np.array([(a,b*c) for a in T0 for b in H for c in SG])
def S(t):
    y=np.clip((G[:,:1]-t[None])/abs(G[:,1:]),-1,1)*np.sign(G[:,1:]);return .5+(y*np.sqrt(1-y*y)+np.arcsin(y))/np.pi
def one(a):
    s,d=a
    try:q=read(s,d)
    except Exception as e:return []
    bad=(q.fl&1152)!=0
    if bad.mean()<.9:q=q[~bad]
    if len(q)<60:return []
    out=q.r;mad=1.4826*np.median(abs(out-1));esc=min(3,max(1.,1.4826*np.median(abs((q.r-1)/q.re))));R=[]
    q=q.sort_values('t');nt=q.tr.nunique()
    for tr,x in q.groupby('tr',sort=False):
        n=len(x)
        if n<6:continue
        e=np.hypot(x.re.values*esc,np.where(x.ccd.values==0,.03,.012));r=x.r.values;tt=x.t.values;t=(tt-tt.mean())*86400
        w=1/e**2;lev=(w*r).sum()/w.sum();nd=(1-lev)*np.sqrt(w.sum())
        if (1-min(lev,np.median(r[-4:]),np.median(r[:4])))<.12 or max(nd,(1-np.average(r[-4:],weights=w[-4:]))*np.sqrt(w[-4:].sum()),(1-np.average(r[:4],weights=w[:4]))*np.sqrt(w[:4].sum()))<5:continue
        cc=(w*(r-lev)**2).sum();A=np.c_[np.ones(n),t]/e[:,None];c=np.linalg.lstsq(A,r/e,rcond=None)[0];cl=((r/e-A@c)**2).sum()
        P=S(t);u=1-P    # model = P + lo*(1-P)
        lo=np.clip((w*u*(r-P)).sum(1)/np.maximum((w*u*u).sum(1),1e-9),-.05,.98);ch=(w*(r-P-lo[:,None]*u)**2).sum(1);j=ch.argmin()
        l0=(w*(r-P)**2).sum(1);j0=l0.argmin()    # total eclipse, nothing left
        near=ch<ch[j]+4;hs=abs(G[near,1]);
        R.append((s,tr,x.mjd.mean(),n,lev,r[0],r[-1],r.min(),float(np.median(e)),cc,cl,ch[j],G[j,0],G[j,1],lo[j],hs.min(),hs.max(),lo[near].min(),lo[near].max(),l0[j0],G[j0,1],mad,nt,','.join(f'{v:.2f}' for v in r)))
    return R
COL='source_id tr mjd n lev first last rmin e cc cl cp t0 h lo h1 h2 lo1 lo2 cp0 h0 mad ntr seq'.split()
if __name__=='__main__':
    d=sys.argv[1]
    F=[int(x) for x in open(sys.argv[3]).read().split()] if len(sys.argv)>3 else [int(os.path.basename(x)[:-4]) for x in glob.glob(d+'/*.csv')]
    F=[s for s in F if os.path.exists(f'{d}/{s}.csv')]
    with Pool(4) as P:R=[y for x in P.imap_unordered(one,[(s,d) for s in F],chunksize=4) for y in x]
    o=pd.DataFrame(R,columns=COL);o.to_parquet(sys.argv[2]);print(len(F),len(o),o.source_id.nunique())
