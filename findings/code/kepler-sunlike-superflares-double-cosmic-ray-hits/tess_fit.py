"""Shape, centroid and background measures for every candidate, right way up or upside down or planted."""
from tess_events import *
from numba import njit,prange
CAD=2.0
@njit
def dav(x):
    if x<-1:return 0.
    if x<=0:return 1+1.941*x-.175*x*x-2.246*x**3-1.125*x**4
    return .689*np.exp(-1.6*x)+.303*np.exp(-.2783*x)
@njit
def lsq(y,g,ok,lo,hi,tt):
    n=0;st=0.;stt=0.;sg=0.;sgt=0.;sgg=0.;sy=0.;syt=0.;syg=0.;yy=0.
    for i in range(lo,hi):
        if ok[i]:
            t=tt[i];u=g[i];w=y[i];n+=1;st+=t;stt+=t*t;sg+=u;sgt+=u*t;sgg+=u*u;sy+=w;syt+=w*t;syg+=u*w;yy+=w*w
    D=n*stt-st*st
    if n<12 or D<=0:return 0.,1e30,0.,n,0.,0.
    b0=(stt*sg-st*sgt)/D;b1=(n*sgt-st*sg)/D;a0=(stt*sy-st*syt)/D;a1=(n*syt-st*sy)/D
    G=sgg-b0*sg-b1*sgt;Y=yy-a0*sy-a1*syt;X=syg-b0*sy-b1*syt
    if G<=1e-12:return 0.,1e30,0.,n,0.,0.
    a=X/G
    return a,Y-X*X/G,1./G,n,a0-a*b0,a1-a*b1
WG=np.array([1.,1.5,2.2,3.2,4.6,6.8,10,15,22,32,46,68,100])
@njit(parallel=True)
def fit(R,sd,sign,w0):
    n,N=R.shape;O=np.full((n,16),np.nan)
    for e in prange(n):
        y=R[e].astype(np.float64)*sign[e]/sd[e];ok=np.isfinite(y);y=np.where(ok,y,0.);tt=(np.arange(N)-70)/60.
        best=np.array([1e30,1e30,1e30]);g=np.zeros(N);par=np.zeros((3,3));a_=0.;ea=1.;nn=0;c0=0.;c1=0.;bg=np.zeros(N)
        # common window from the search width, so that chi2 values can be compared
        lo=max(0,int(70-2.5*w0[e]-20));hi=min(N,int(70+5*w0[e]+30))
        for wi in range(len(WG)):
            w=WG[wi]
            if w>3.2*w0[e] or w<w0[e]/4.5:continue
            st=max(.34,w/CAD/4)
            K=int(max(3.,1.2*w0[e]/CAD+1)/st)
            for k in range(-K,K+1):
                tp=70.5+k*st
                for kind in range(3):
                    for i in range(lo,hi):
                        s=0.
                        for q in range(4):
                            x=(i+(q+.5)/4-tp)*CAD/w
                            if kind==0:s+=dav(x)
                            elif kind==1:s+=np.exp(-2.77*x*x)
                            else:s+=dav(-x)
                        g[i]=s/4
                    a,c2,va,nu,k0,k1=lsq(y,g,ok,lo,hi,tt)
                    if a>0 and c2<best[kind]:
                        best[kind]=c2;par[kind,0]=w;par[kind,1]=tp;par[kind,2]=a
                        if kind==0:a_=a;ea=np.sqrt(va);nn=nu;c0=k0;c1=k1;bg[:]=g
        if best[0]>1e29:continue
        r=y-c0-c1*tt
        # highest reading left out
        im=lo;mx=-1e9
        for i in range(lo,hi):
            if ok[i] and bg[i]>.2 and r[i]>mx:mx=r[i];im=i
        o2=ok.copy();o2[im]=False
        a2,_,v2,_,_,_=lsq(y,bg,o2,lo,hi,tt)
        run=0;m=0
        for i in range(lo,hi):
            if ok[i]:
                if r[i]>2.:
                    run+=1;m=max(m,run)
                else:run=0
        miss=0;tot=0
        for i in range(lo,hi):
            if bg[i]>.05:
                tot+=1;miss+=not ok[i]
        O[e,:]=np.array([par[0,0],par[0,1],a_*sd[e],a_/ea,best[0]/max(nn-5,1),best[1]-best[0],best[2]-best[0],a2/np.sqrt(v2),m,mx,miss/max(tot,1),nn,par[1,0],par[2,0],bg.sum(),im])
    return O
@njit(parallel=True)
def cen(S,O,sign):
    """shift of the light centre during the event, in pixels, and the same for the background"""
    n=S.shape[0];C=np.full((n,8),np.nan)
    for e in prange(n):
        if not np.isfinite(O[e,0]):continue
        w,tp=O[e,0],O[e,1];g=np.array([dav((i+.5-tp)*CAD/w) for i in range(260)])
        lo=max(0,int(tp-w/2-30));hi=min(260,int(tp+4*w/2+30));out=np.zeros(4)
        for j,ch in enumerate((3,4,2,1)):
            y=S[e,ch].astype(np.float64);m=np.isfinite(y)
            for i in range(260):
                if i<lo or i>=hi:m[i]=False
            if m.sum()<20:continue
            on=m&(g>.35);of=m&(g<.05)
            if on.sum()<2 or of.sum()<12:continue
            b=np.median(y[of]);s=1.4826*np.median(np.abs(y[of]-b))+1e-12
            C[e,2*j]=y[on].mean()-b;C[e,2*j+1]=s*np.sqrt(1./on.sum()+1.57/of.sum())
    return C
def vet(f,batch=20000):
    d,e=load(f);out=[]
    for i in range(0,len(d),batch):
        s=np.array(e['s'][i:i+batch]);x=d.iloc[i:i+batch]
        O=fit(s[:,0],x.sd.values,x.sign.values,x.w.values);C=cen(s,O,x.sign.values)
        out.append(np.hstack([O,C]))
    c=['fw','ftp','amp','fsnr','chi','dsym','drev','sn2','run','mx','miss','nn','wsym','wrev','area','im','dx','edx','dy','edy','dbg','ebg','dsap','esap']
    d[c]=np.vstack(out) if out else np.zeros((0,24));d['ED']=d.amp*d.area*120
    return d
if __name__=='__main__':
    d=vet(sys.argv[1]);d.to_parquet(sys.argv[2]);print(len(d))
