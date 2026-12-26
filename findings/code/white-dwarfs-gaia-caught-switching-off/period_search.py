# period of an eclipsing white dwarf from one or more Gaia 5-second fades (clock anchor) + TESS 200 s light + all other Gaia visits
import sys,os,json,time,numpy as np,pandas as pd,numba as nb,warnings;warnings.filterwarnings('ignore')
from ccdread import read
BW=50.   # s, bin of the per-sector folds
@nb.njit(fastmath=True)
def fold(t,wy,w,f,nb_,A,B):
    A[:]=0;B[:]=0
    for i in range(len(t)):
        x=t[i]*f;x-=np.floor(x);j=int(x*nb_)
        if j>=nb_:j=nb_-1
        A[j]+=wy[i];B[j]+=w[i]
@nb.njit(parallel=True,fastmath=True)
def scan(ts,wy,w,off,tmid,T0s,HW,fc,nfine,tg,gs,gflag,pen):
    """ts: times (s) from sector mid; off: index limits; tmid: sector mids (s, absolute); T0s[k,h]: mid-eclipse for anchor/halfwidth; returns best score per coarse frequency"""
    nc=len(fc);out=np.zeros((nc,5));ns=len(tmid);nh=len(HW)
    for c in nb.prange(nc):
        f=fc[c];P=1/f;nbn=int(np.ceil(P/50.));CA=np.zeros((ns,2*nbn+1));CB=np.zeros((ns,2*nbn+1));A=np.zeros(nbn);B=np.zeros(nbn)
        for s in range(ns):
            a,b=off[s],off[s+1];fold(ts[a:b],wy[a:b],w[a:b],f,nbn,A,B)
            for j in range(2*nbn):
                CA[s,j+1]=CA[s,j]+A[j%nbn];CB[s,j+1]=CB[s,j]+B[j%nbn]
        r=fc[c+1]/f if c+1<nc else f/fc[c-1]
        best=-1e9
        for k in range(nfine):
            ff=f*(1+(r-1)*(k/nfine-.5));PP=1/ff
            for h in range(nh):
                T0=T0s[h];hw=max(HW[h],85.);sa=0.;sb=0.
                for s in range(ns):
                    n=np.floor((tmid[s]-T0)*ff);d=(T0+n*PP-tmid[s])   # -P..0
                    x0=(d-hw)*f;x1=(d+hw)*f;b0=int(np.floor(x0*nbn+.5));b1=int(np.floor(x1*nbn+.5))
                    while b0<0:b0+=nbn;b1+=nbn
                    if b1>2*nbn:b1=2*nbn
                    sa+=CA[s,b1]-CA[s,b0];sb+=CB[s,b1]-CB[s,b0]
                if sb<=0:continue
                z=-sa/np.sqrt(sb)
                if z<3.5:continue
                L=.5*z*z
                for g in range(len(tg)):       # the other Gaia visits
                    x=(tg[g]-T0)*ff;d=abs(x-np.floor(x+.5))*PP
                    if gflag[g]==1:            # normal light: must be outside the inner eclipse
                        if d<HW[h]-25:L-=pen
                    elif gflag[g]==2:          # clearly low: must be inside
                        if d>HW[h]+45:L-=pen
                if L>best:best=L;out[c,0]=L;out[c,1]=z;out[c,2]=ff;out[c,3]=h;out[c,4]=k
    return out
def tess(s):
    d=pd.read_parquet(f'tcb/{s}.parquet');L=[]
    for x,q in d.groupby('sec'):
        W=max(5,int(2/24/q.dt.iloc[0])|1);q=q.copy();r=pd.Series(q.f.values).rolling(W,center=True,min_periods=W//3).median().values;q['f']=q.f.values-r;q['e']=np.maximum(q.e,1.4826*np.median(abs(q.f)));L.append(q[(abs(q.f)<9*q.e)])
    return pd.concat(L)
def gaia(s,d='ccd'):
    q=read(s,d);bad=(q.fl&1152)!=0
    if bad.mean()<.9:q=q[~bad]
    q=q[q.ccd>0];w=1/(q.re**2+.02**2);g=q.assign(w=w,wr=w*q.r).groupby('tr').agg(t=('mjd','mean'),w=('w','sum'),wr=('wr','sum'),n=('r','size'));g['r']=g.wr/g.w;g['e']=np.sqrt(1/g.w);g=g[g.n>=4]
    sc=max(1.4826*np.median(abs(g.r-1)),.02);g['s']=np.hypot(g.e,sc);return g.reset_index()
def go(s,anchor=None,pmin=.6,pmax=30,d='ccd',HW=(70,100,130,160,200,250,320,420,600),verbose=True,ing=None):
    t0=time.time();o=pd.read_parquet(ing or 'ing1.parquet');o=o[o.source_id==s].copy();o['gain']=o.cc-o.cp;o=o[(o.gain>25)&(o.lo<.75)].sort_values('gain',ascending=False)
    q=read(s,d);r=o.iloc[0] if anchor is None else o[o.tr==anchor].iloc[0];x=q[q.tr==r.tr];th=x.mjd.mean()*86400+r.t0;sg=np.sign(r.h)
    HW=np.array(HW,float);T0s=th+sg*HW
    T=tess(s);S=np.sort(T.sec.unique());ts=[];wy=[];w=[];off=[0];tm=[]
    for k in S:
        u=T[T.sec==k];m=np.round((u.t.min()+u.t.max())/2)*86400.;ts.append(u.t.values*86400-m);ww=1/u.e.values**2;yy=u.f.values-np.average(u.f,weights=ww);wy.append(ww*yy);w.append(ww);off.append(off[-1]+len(u));tm.append(m)
    ts=np.concatenate(ts);wy=np.concatenate(wy);w=np.concatenate(w)
    g=gaia(s,d);fl=np.where(g.r>.85,1,0);fl=np.where((1-g.r>.3)&((1-g.r)/g.s>6),2,fl);fl[g.tr==r.tr]=0
    span=max(max(tm)-th,86400*400);dlnf=60./span;co=70./(14*86400.);nf=int(np.ceil(co/dlnf));lf=np.arange(np.log(1/(pmax*3600)),np.log(1/(pmin*3600)),co);fc=np.exp(lf)
    O=scan(ts,wy,w,np.array(off),np.array(tm),T0s,HW,fc,nf,g.t.values*86400.,g.r.values,fl,6.)
    i=np.argsort(-O[:,0]);res=[];used=[]
    for j in i:
        f=O[j,2]
        if f<=0 or any(abs(f/u-1)<4*co for u in used):continue
        used.append(f);P=1/f;h=HW[int(O[j,3])];T0=th+sg*h;x=(g.t.values*86400-T0)/P;dd=abs(x-np.round(x))*P
        res.append(dict(P=P/3600,L=O[j,0],z=O[j,1],hw=h,T0=T0/86400,nin=int(((fl==2)&(dd<=h+45)).sum()),nlow=int((fl==2).sum()),bad=int(((fl==1)&(dd<h-25)).sum()),nfull=int((fl==1).sum()),expin=round(2*h/P*(fl>0).sum(),1)))
        if len(res)>=6:break
    if verbose:
        print(f'## {s} anchor {r.mjd:.3f} sign {sg:.0f} h {abs(r.h):.0f} lo {r.lo:.2f} ({r.lo1:.2f}..{r.lo2:.2f}) sectors {list(S)} span {span/86400:.0f} d  {time.time()-t0:.0f} s  median L {np.median(O[:,0]):.1f}')
        for a in res:print('   P %.6f h L %.1f z %.1f hw %d low in %d/%d bad %d/%d expected in %.1f T0 %.5f'%(a['P'],a['L'],a['z'],a['hw'],a['nin'],a['nlow'],a['bad'],a['nfull'],a['expin'],a['T0']),flush=True)
    return res
if __name__=='__main__':
    for s in sys.argv[1:]:
        try:go(int(s))
        except Exception as e:print(s,repr(e))
