"""Uniform search for signals of 0.25 to 10 days (rule in notes.md)."""
import numpy as np,pandas as pd,io,re,sys,warnings,urllib.request as U;warnings.filterwarnings('ignore')
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
from scipy.ndimage import median_filter
from scipy.stats import gamma
from astropy.io import fits
NF=1<<15;FR=np.fft.rfftfreq(NF,1/48.94);SEL=(FR>=.02)&(FR<=5);F=FR[SEL];LG=np.geomspace(.02,5,1200)
def spec(b):
    d=fits.open(io.BytesIO(b))[1].data;y=d['PDCSAP_FLUX'].astype(float);q=d['SAP_QUALITY'];c=d['CADENCENO'];y[(q&~(8192|128|4096|64))!=0]=np.nan
    if np.isfinite(y).sum()<800:return None
    y=y/np.nanmedian(y)-1;x=(c-c.min()).astype(int);z=np.full(x.max()+1,np.nan);z[x]=y;g=np.isfinite(z)
    m=pd.Series(z).rolling(49,center=True,min_periods=8).median().values;r=z-m;s=1.4826*np.nanmedian(np.abs(r));z[(r>4*s)|(r<-6*s)]=np.nan
    for i in np.where(r>6*s)[0]:z[max(i-1,0):i+5]=np.nan
    g=np.isfinite(z);t=np.arange(len(z))/len(z)-.5;z[g]-=np.polyval(np.polyfit(t[g],z[g],3),t[g]);w=np.hanning(len(z));v=np.where(g,z*w,0);n=(w*g).sum()
    P=np.abs(np.fft.rfft(v,NF))[SEL]**2/n**2*4;lp=np.interp(LG,F,P);bg=np.exp(median_filter(np.log(lp+1e-30),size=121,mode='nearest'));return (P/np.interp(F,LG,bg)*np.log(2)).astype('f4'),P.astype('f4')
def star(a):
    k,L=a;S=[]
    def get(u):
        for i in range(3):
            try:return U.urlopen('https://stpubdata.s3.us-east-1.amazonaws.com/'+u,timeout=60).read()
            except Exception:pass
    with ThreadPoolExecutor(6) as p:B=list(p.map(get,L))
    for b in B:
        if b:
            try:r=spec(b)
            except Exception:r=None
            if r is not None:S.append(r)
    n=len(S)
    if n<4:return dict(kic=k,nq=n)
    X=np.array([s[0] for s in S]);A=np.array([s[1] for s in S]);X=np.minimum(X,np.maximum(30,8*np.median(X,0)));M=X.mean(0);u=(F>=.1)&(F<=4);i=np.where(u)[0][M[u].argmax()];th=gamma.isf(1e-3/700,n,scale=1/n);f=F[i]
    ok=M[i]>th;h=[]
    for j in(0,1):Y=X[j::2].mean(0);e=np.where(u)[0][Y[u].argmax()];h.append(abs(F[e]-f)<max(.02,.05*f))
    return dict(kic=k,nq=n,f=f,P=1/f,snr=float(M[i]),th=float(th),h=all(h),amp=float(np.sqrt(A[:,i].mean())*1e6),sig=bool(ok and all(h)))
if __name__=='__main__':
    K=pd.read_csv(sys.argv[1]).kic.astype(int).tolist();s=set(K);L={}
    for f in('K1.txt','K2.txt'):
        for l in open(f):
            k=int(l[l.index('kplr')+4:][:9])
            if k in s:L.setdefault(k,[]).append(l.split()[0])
    with ProcessPoolExecutor(10) as p:
        o=[]
        for r in p.map(star,[(k,L[k]) for k in K if k in L],chunksize=4):
            o.append(r)
            if len(o)%200==0:print(len(o),flush=True);pd.DataFrame(o).to_parquet(sys.argv[2])
    pd.DataFrame(o).to_parquet(sys.argv[2]);print('DONE',len(o))
