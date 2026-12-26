"""Checks on every candidate of the new Kepler search. The key test is the fade: signal in the readings after the two brightest."""
import numpy as np,pandas as pd,sys,os
from numba import njit,prange
SN,PRE=72,28;CAD=29.4244
DT=np.dtype([('h','<f8',12),('s','<f4',(6,SN))])
def load(f):
    n=os.path.getsize(f)//DT.itemsize;e=np.memmap(f,dtype=DT,mode='r',shape=(n,))
    return pd.DataFrame(np.array(e['h']),columns=['kic','quarter','cad','t','sign','snr','w','ed','sd','rv','crowd','med']),e
@njit
def dav(x):
    if x<-1:return 0.
    if x<=0:return 1+1.941*x-.175*x*x-2.246*x**3-1.125*x**4
    return .689*np.exp(-1.6*x)+.303*np.exp(-.2783*x)
W=np.array([2.,4,6,9,13,18,25,35,50,70,100,140]);NP=8;NG=40;G0=8
@njit(parallel=True)
def grid():
    T=np.zeros((len(W),NP,NG));
    for a in prange(len(W)):
        for p in range(NP):
            for i in range(NG):
                for k in range(120):T[a,p,i]+=dav(((i+(k+.5)/120)-(G0+(p+.5)/NP))*CAD/W[a])/120
    return T
T=grid()
@njit
def lin(y,g,m,lo,hi):
    # y = a g + b + c t, returns a, chi2, var(a), b, c
    n=0.;st=0.;stt=0.;sg=0.;sgt=0.;sgg=0.;sy=0.;syt=0.;syg=0.;yy=0.
    for i in range(lo,hi):
        if m[i]:
            t=(i-PRE)/10.;u=g[i];w=y[i];n+=1;st+=t;stt+=t*t;sg+=u;sgt+=u*t;sgg+=u*u;sy+=w;syt+=w*t;syg+=u*w;yy+=w*w
    D=n*stt-st*st
    if D<=0:return 0.,1e30,1.,0.,0.
    # line removed from g and y
    b0=(stt*sg-st*sgt)/D;b1=(n*sgt-st*sg)/D;a0=(stt*sy-st*syt)/D;a1=(n*syt-st*sy)/D
    G=sgg-b0*sg-b1*sgt;Y=yy-a0*sy-a1*syt;X=syg-b0*sy-b1*syt
    if G<=1e-9*(sgg+1e-30) or G<=0:return 0.,Y,1e30,a0,a1
    a=X/G
    return a,Y-X*X/G,1./G,a0-a*b0,a1-a*b1
@njit(parallel=True)
def fit(S,sd,sg):
    n=S.shape[0];O=np.full((n,20),np.nan)
    for e in prange(n):
        y=S[e].astype(np.float64)*sg[e];m=np.isfinite(y)
        # noise from the readings around the event
        far=y[:0].copy() if False else y[(np.arange(SN)<PRE-6)|(np.arange(SN)>PRE+24)];far=far[np.isfinite(far)]
        if len(far)<20:continue
        md=np.median(far);s=1.4826*np.median(np.abs(far-md))
        s=max(s,.7*sd[e]);y=np.where(m,y/s,0.)
        lo,hi=PRE-14,PRE+30
        if m[lo:hi].sum()<30:continue
        best=1e30;g=np.zeros(SN);bg=np.zeros(SN);pr=np.zeros(4);ba=(0.,0.,0.,0.)
        for a in range(len(W)):
            for p in range(NP):
                for d in range(-2,3):
                    g[:]=0.
                    for i in range(NG):
                        j=PRE+d-G0+i
                        if 0<=j<SN:g[j]=T[a,p,i]
                    x,c,v,b,c1=lin(y,g,m,lo,hi)
                    if x>0 and c<best:best=c;bg[:]=g;pr[:]=np.array([W[a],PRE+d+(p+.5)/NP,x,x/np.sqrt(v)]);ba=(b,c1,v,0.)
        if best>1e29:continue
        r=np.zeros(SN)
        for i in range(SN):r[i]=y[i]-ba[0]-ba[1]*(i-PRE)/10.
        # two brightest neighbouring readings
        bp=-1;bs=-1e9
        for i in range(PRE-4,PRE+4):
            if m[i] and m[i+1] and r[i]+r[i+1]>bs:bs=r[i]+r[i+1];bp=i
        if bp<0:continue
        # model of two free readings on a straight line: what one or two particle hits give
        m2=m.copy();m2[bp]=False;m2[bp+1]=False;z=np.zeros(SN);A=lin(y,z,m2,lo,hi);c2=A[1]
        # fade: fitted flare shape on the readings after the pair, against the line fitted without them
        num=0.;den=0.;nf=0;q=np.zeros(SN)
        for i in range(bp+2,min(bp+14,SN)):
            if m[i] and bg[i]>0:q[i]=bg[i]
        m3=m2.copy()
        f=lin(y,q,m3,lo,hi);fs=f[0]/np.sqrt(f[2]) if q.sum()>0 else 0.
        # rise readings before the pair (a flare has almost none)
        q2=np.zeros(SN)
        for i in range(max(0,bp-3),bp):q2[i]=1.
        h=lin(y,q2,m3,lo,hi);ps=h[0]/np.sqrt(h[2])
        # time-reversed and symmetric shapes
        rb=1e30;sb=1e30
        for a in range(len(W)):
            for p in range(NP):
                for d in range(-3,3):
                    g[:]=0.
                    for i in range(NG):
                        j=PRE+d+G0-i
                        if 0<=j<SN:g[j]=T[a,p,i]
                    x,c,v,_,_=lin(y,g,m,lo,hi)
                    if x>0 and c<rb:rb=c
        for a in range(14):
            sw=.35*1.33**a
            for p in range(5):
                cc=PRE-1.2+p*.6
                for i in range(SN):g[i]=np.exp(-.5*((i-cc)/sw)**2)
                x,c,v,_,_=lin(y,g,m,lo,hi)
                if x>0 and c<sb:sb=c
        nn=m[lo:hi].sum();ms=0;tt=0
        for i in range(PRE-1,PRE+8):
            if bg[i]>.03*bg.max():
                tt+=1;ms+=not m[i]
        O[e,:]=np.array([pr[0],pr[1],pr[2]*s,pr[3],best,c2-best,rb-best,sb-best,fs,ps,r[bp],r[bp+1],nn,ms/max(tt,1),bg.sum(),s,bp,r[bp+2] if m[bp+2] else np.nan,r[bp+3] if m[bp+3] else np.nan,far.std()/s if s>0 else 0])
    return O
@njit(parallel=True)
def cen(S,O,sg):
    n=S.shape[0];C=np.full((n,6),np.nan)
    for e in prange(n):
        if not np.isfinite(O[e,0]):continue
        bp=int(O[e,16])
        for j,ch in enumerate((3,4,2)):
            y=S[e,ch].astype(np.float64);on=[y[i] for i in range(bp,bp+3) if i<SN and np.isfinite(y[i])]
            of=[y[i] for i in range(max(0,bp-9),min(SN,bp+16)) if np.isfinite(y[i]) and (i<bp-2 or i>bp+6)]
            if len(on)<2 or len(of)<8:continue
            on=np.array(on);of=np.array(of);b=np.median(of);C[e,2*j]=on.mean()-b;C[e,2*j+1]=1.4826*np.median(np.abs(of-b))*np.sqrt(1/len(on)+1.6/len(of))+1e-9
    return C
COL=['fw','ftp','amp','fsnr','chi','d2','drev','dsym','fade','pre','r0','r1','nn','miss','area','s','bp','r2','r3','tail','dx','edx','dy','edy','dbg','ebg']
def vet(f,sel=None,batch=20000):
    d,e=load(f);k=np.arange(len(d)) if sel is None else np.where(sel(d))[0];d=d.iloc[k].copy();out=[]
    for i in range(0,len(k),batch):
        s=np.array(e['s'][k[i:i+batch]]);x=d.iloc[i:i+batch];O=fit(s[:,0],x.sd.values,x.sign.values);out.append(np.hstack([O,cen(s,O,x.sign.values)]))
    d[COL]=np.vstack(out) if out else np.zeros((0,len(COL)));d['ED']=d.amp*d.area*CAD*60;return d
def quick(d,e):
    """cheap first look: is there any light left 1 to 2 hours after the brightest reading"""
    o=np.zeros(len(d))
    for i in range(0,len(d),50000):
        s=np.array(e['s'][i:i+50000,0]);b=np.nanmedian(np.c_[s[:,8:22],s[:,50:]],1);sg=d.sign.values[i:i+50000];sd=d.sd.values[i:i+50000]
        y=(s-b[:,None])*sg[:,None]/sd[:,None];p=np.nanargmax(np.nan_to_num(y[:,PRE-3:PRE+4],nan=-9),1)+PRE-3
        z=np.zeros(len(s));c=np.zeros(len(s));r=np.arange(len(s))
        for k in(2,3):
            v=y[r,p+k];g=np.isfinite(v);z+=np.where(g,v,0);c+=g
        o[i:i+50000]=np.where(c>0,z/np.sqrt(np.maximum(c,1)),0)
    return o
if __name__=='__main__':
    import warnings;warnings.filterwarnings('ignore')
    d,e=load(sys.argv[1]);q=quick(d,e);d['quick']=q;d.to_parquet(sys.argv[2].replace('.parquet','_all.parquet'));print(len(d),(d.snr>7).sum(),((d.snr>7)&(q>2)).sum())
    x=vet(sys.argv[1],lambda d:(d.snr>float(sys.argv[3]))&(q>2)&(d.rv<float(sys.argv[4])));x.to_parquet(sys.argv[2])
    for g in(1,-1):
        q=x[(x.sign==g)&(x.rv<.3)&(x.miss<.1)];print(g,len(q),{c:int(((q.fsnr>8)&(q.fade>c)&(q.drev>9)).sum()) for c in(-9,2,3,4,5,6)},'double-hit look',int(((q.r0>4)&(q.r1>4)&(q.fade<2)).sum()))
