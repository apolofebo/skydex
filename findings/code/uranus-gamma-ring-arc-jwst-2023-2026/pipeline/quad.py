"""gamma ring: (a) are k=0 and k=+-2 waves products of pairs of k=+-1 waves? (b) is the pattern gathered in one place (moonlet, clump)? (c) do sizes really change? ring-frame phases at each epoch"""
from ml import *; import sys
from scipy.stats import spearmanr
r=int(sys.argv[1]) if len(sys.argv)>1 else 6; I0=pickle.load(open('work/wC/fine_v1.pkl','rb'))['I0'][r]; rng=np.random.default_rng(5); M=80; TT=('v1','v2','f140','f162'); INF=dict(INFL,f162=(1.,.1))
def vec(t,k):
    z=np.zeros(2*M+1,complex); e=np.full(2*M+1,np.nan)      # index m+M
    for m in range(0,M+1):
        q=pick(t,r,m,k)
        if q is None or m+k==0: continue
        z[m+M]=q[0]/I0; e[m+M]=np.hypot(q[1]*INF[t][0],INF[t][1]*abs(q[0]))/I0
    return z,e
def conv(a,b): return np.convolve(a,b)[M:3*M+1]                     # sum over m1+m2=m
def full(zk,zmk):                                                # real signal: component (m,k) for negative m is conj of (-m,-k)
    f=zk.copy(); f[:M]=np.conj(zmk[::-1][:M]); return f
if __name__=='__main__':
    Z={};E={}
    for t in TT:
        for k in range(-2,3): Z[t,k],E[t,k]=vec(t,k)
    ms=np.arange(-M,M+1)
    print('ring',RN[r],'rms (% of light):',{t:[round(100*np.sqrt((abs(Z[t,k])**2).sum()/2),2) for k in range(-2,3)] for t in TT})
    def regress(t,k,A,lo,hi,Y=None):
        """target k-waves m lo..hi against products; the products use complete two-sided spectra A[k']"""
        g=(ms>=lo)&(ms<=hi)&np.isfinite(E[t,k]); y=(Z[t,k] if Y is None else Y)[g]; w=1/(E[t,k][g]**2+(.3*np.median(abs(y)))**2)
        cols=[conv(A[a],A[b])[g] for a,b in {0:[(-1,1)],-2:[(-1,-1)],2:[(1,1)]}[k]]; 
        x=cols[0]; c=(w*np.conj(x)*y).sum()/(w*abs(x)**2).sum(); coh=abs((w*np.conj(x)*y).sum())/np.sqrt((w*abs(x)**2).sum()*(w*abs(y)**2).sum()); return c,coh,g.sum()
    for k in (0,-2,2):
        for lo,hi in ((3,40),(3,15),(16,40)):
            o=[]
            for t in TT:
                A={a:full(Z[t,a],Z[t,-a]) for a in (-1,1)}
                for a in (-1,1): A[a][np.abs(ms)>50]=0; A[a][M]=0 if a<0 else A[a][M]
                A[-1][M]=np.conj(A[1][M])
                c,coh,nn=regress(t,k,A,lo,hi); rd=[]
                for _ in range(400):
                    s=rng.uniform(-np.pi,np.pi,2*M+1); Y=Z[t,k]*np.exp(1j*s); rd.append(regress(t,k,A,lo,hi,Y)[1])
                o.append('%s coh %.2f (rand 50/99%% %.2f/%.2f) c=%.1f at %+.0f'%(t,coh,np.median(rd),np.percentile(rd,99),abs(c),np.degrees(np.angle(c))))
            print('k=%+d m %d-%d | '%(k,lo,hi)+' | '.join(o),flush=True)
    # (b)
    for t in TT:
        for k in (-1,1,0):
            s=np.where((ms>=4)&(ms<=50),Z[t,k],0); ph=np.radians(np.arange(0,360,.5)); F=np.exp(1j*np.outer(ph,ms)); 
            def st(s): a=abs(F@s)**2; return a.max()/a.mean(),(a**2).mean()/a.mean()**2
            a=st(s); R=np.array([st(s*np.exp(1j*rng.uniform(0,2*np.pi,len(s)))) for _ in range(600)]); f=abs(F@s).argmax(); print('%s k=%+d peak/mean power %.1f (random %.1f, 99%% %.1f; p %.3f), 4th moment %.2f (random %.2f, p %.3f)'%(t,k,a[0],np.median(R[:,0]),np.percentile(R[:,0],99),(R[:,0]>=a[0]).mean(),a[1],np.median(R[:,1]),(R[:,1]>=a[1]).mean()))
    # (c)
    def P(t,k,lo,hi): return np.array([abs(pick(t,r,m,k)[0]) if pick(t,r,m,k) else np.nan for m in range(lo,hi+1) if m+k>0])
    for k in (-1,1,0):
        for lo,hi in ((3,20),(21,50),(3,50)):
            c=lambda a,b:spearmanr(P(a,k,lo,hi),P(b,k,lo,hi),nan_policy='omit')[0]; rel={t:c(t+'o',t+'e') for t in TT}; rel={t:2*v/(1+v) for t,v in rel.items()}
            print('k=%+d m %d-%d reliability of sizes from halves'%(k,lo,hi),{t:round(float(v),2) for t,v in rel.items()},'| rank correlations '+', '.join('%s-%s %.2f (noise-corrected %.2f)'%(a,b,c(a,b),c(a,b)/np.sqrt(max(rel[a],.01)*max(rel[b],.01))) for a,b in (('v1','v2'),('v2','f162'),('v2','f140'),('v1','f140'))))
