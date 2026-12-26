import numpy as np
from engine import orbits,_like,fast
from scipy.interpolate import PchipInterpolator
GG=np.round(np.arange(-.40,.5601,.04),3); W=(0.,.15,.5,1.5)
CQ=[0.04260,-0.058881723,-0.000335206,0.023600461,0.001017479,-0.005948573,-0.000204086,0.000582330]
def TQ(lg): x=np.clip(lg,-11.9,-8.)+10; return np.maximum(sum(c*x**i for i,c in enumerate(CQ)),0)*(lg<-8.2)
EDG=np.linspace(0,2.2,221); CEN=(EDG[1:]+EDG[:-1])/2
def los1d(orb,oz,sz):
    h=np.histogram(np.abs(orb[2]),EDG,weights=orb[4])[0]; h=h/orb[4].sum()/2; g=10.0**GG
    r=np.empty((len(oz),len(g)))
    for j,k in enumerate(g):
        r[:,j]=((np.exp(-.5*((oz[:,None]-k*CEN)/sz[:,None])**2)+np.exp(-.5*((oz[:,None]+k*CEN)/sz[:,None])**2))@h)/sz/2.5066
    return r
def Ltab(o,s,vc,orb,mode):
    """o,s in km/s (x,y,z) ; returns npair x (3 widths + clean + flat) x nGamma"""
    n=len(vc); v=vc[:,None]; O=np.c_[o/v,np.zeros(n)]; out=np.empty((n,5,len(GG)))
    for k,w in enumerate(W):
        S=np.c_[np.sqrt(s**2+w**2)/v,np.ones(n)]; S[:,:2]=np.hypot(S[:,:2],.03)
        if mode==2: out[:,k]=los1d(orb,O[:,2],S[:,2]); continue
        m=len(orb[0]) if k==0 else 40000
        out[:,k]=fast([u[:m] for u in orb],O,S,mode,10.0**GG)
    bg=1.0
    if mode&1: bg/=np.pi*49
    if mode&2: bg/=14
    out[:,4]=bg; return out
def em(L,it=60):
    """L: n x 5 -> best mixture log-likelihood (weak prior: clean fraction favours 0.8)"""
    f=np.array([.75,.1,.07,.05,.03]); pr=np.array([4,.5,.3,.2,.1])
    for _ in range(it):
        r=L*f; r/=r.sum(1)[:,None]+1e-300; f=r.sum(0)+pr; f/=f.sum()
    return np.log((L*f).sum(1)+1e-300).sum()+(pr*np.log(f)).sum(),f
FG=np.arange(-.38,.5401,.01)
def fine(T): 
    a=np.log(np.maximum(T,1e-300)); return np.exp(PchipInterpolator(GG,a,axis=2)(FG))
def const(T):
    F=fine(T); r=[em(F[:,:,j]) for j in range(len(FG))]; q=np.array([x[0] for x in r]); return post(FG,q)+(r[int(np.argmax(q))][1],)
def post(x,q):
    X=np.linspace(x[0],x[-1],3001); Q=PchipInterpolator(x,q)(X); p=np.exp(Q-Q.max()); c=np.cumsum(p); c/=c[-1]; return X[np.searchsorted(c,.5)],(X[np.searchsorted(c,.8413)]-X[np.searchsorted(c,.1587)])/2
AG=np.arange(-3,5.01,.25)
def amp(T,lg,g0=np.arange(-.08,.0801,.02)):
    P=PchipInterpolator(GG,np.log(np.maximum(T,1e-300)),axis=2); t=TQ(lg); n=len(lg); Q=np.empty((len(AG),len(g0)))
    F=np.exp(P(np.linspace(-.38,.54,185))); xs=np.linspace(-.38,.54,185)
    for i,a in enumerate(AG):
        for j,g in enumerate(g0):
            G=np.clip(g+a*t,-.379,.539); k=((G-xs[0])/(xs[1]-xs[0])); k0=k.astype(int); w=(k-k0)[:,None]; Q[i,j]=em((1-w)*F[np.arange(n),:,k0]+w*F[np.arange(n),:,k0+1],25)[0]
    m=Q.max(); q=np.log(np.exp(Q-m).sum(1)); return post(AG,q)
