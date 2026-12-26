"""The entry's orbit fit (its own fit_orbit.py) with the 70 thesis velocities added. Free extras: zero point, date of the plot's phase zero, extra scatter."""
import sys,json,numpy as np
from multiprocessing import Pool
sys.path.insert(0,'../../../../code/bd-29-2346-brown-dwarf-mass')
import fit_orbit as fo
from fit_orbit import *
q=np.genfromtxt('quinn_points.csv',delimiter=',',skip_header=1);ph=np.where(q[:,0]<.5,q[:,0],q[:,0]-1);PU=1161.8/np.ptp(ph);tq=ph*PU;vq=q[:,1]/1e3;eq=q[:,2]/1e3
class F2(Fit):
    def __init__(s,*a,use=None,**k):super().__init__(*a,**k);s.names+=['gT','dt','lnq'];s.k={n:i for i,n in enumerate(s.names)};s.use=np.ones(len(tq),bool) if use is None else use
    def __call__(s,x):
        L=super().__call__(x);ok=np.isfinite(L)&(x[:,s.k['lnq']]>np.log(1e-3))&(x[:,s.k['lnq']]<0)&(abs(x[:,s.k['dt']]+530)<300)
        if ok.any():
            y=x[ok];c=lambda v:v[:,None];V=eq[s.use]**2+np.exp(2*c(y[:,s.k['lnq']]));P,e,Tp,w=np.exp(y[:,0]),y[:,1],y[:,2],y[:,5]
            r=vq[s.use]-c(y[:,s.k['gT']])-velocity(tq[None,s.use]+c(y[:,s.k['dt']])-c(Tp),c(P),c(e),0*c(P),c(w),c(s.K1(y)));L[ok]-=.5*(r*r/V+np.log(V)).sum(1)
        L[~ok]=-np.inf;return L
def samp(f,steps,seed):
    rng=np.random.default_rng(seed);d=len(f.names);n=8*d;h=n//2
    st=dict(lnP=(np.log(2650),.03),e=(.826,.004),Tp=(-516,1.5),lna=(np.log(2.7),.03),cosi=(-.42,.015),w=(5.275,.02),O=(5.845,.02),plx=(11.247,.008),lnj=(-4.4,.3),gamma=(-.65,.03),lns=(-2.8,.3),kappa=(1,.03),dS=(.38,.05),gT=(.56,.03),dt=(-528,1.5),lnq=(-4.5,.3))
    c,w=np.array([st[k] for k in f.names]).T;x=c+w*rng.normal(size=(60*n,d));lp=f(x);i=np.argsort(-lp)[:4*n];i=rng.permutation(i)[:n];x,lp=x[i],lp[i];K=[]
    for k in range(steps):
        p=rng.permutation(n)
        for a,b in((p[:h],p[h:]),(p[h:],p[:h])):
            if rng.random()<.4:z=(rng.random(h)+1)**2/2;j=rng.choice(b,h);y=x[j]+z[:,None]*(x[a]-x[j]);qq=(d-1)*np.log(z)
            else:j,l=rng.choice(b,h),rng.choice(b,h);y=x[a]+(2.38/math.sqrt(2*d) if rng.random()>.1 else 1)*(x[j]-x[l])+1e-6*rng.normal(size=(h,d));qq=0
            new=f(y);m=np.log(rng.random(h))<new-lp[a]+qq;x[a[m]],lp[a[m]]=y[m],new[m]
        if k>=.35*steps and k%10==0:K.append(np.c_[x,lp])
    return np.array(K),rng
def mass(a1,P,M):   # dark companion, a1 in au, P in years
    m=np.full(len(a1),.06)
    for _ in range(60):m=(a1**3/P**2*(M+m)**2)**(1/3)
    return m*1047.57
CASES={'joint':((True,True,True),{}),'dark':((True,True,False),{}),'joint, wide Gaia':((True,True,True,'gaia_transits_wide.csv'),{}),'dark, wide Gaia':((True,True,False,'gaia_transits_wide.csv'),{}),'no ELODIE, dark':((True,True,False,'gaia_transits.csv',False),{}),'Gaia + thesis only, dark':((False,False,False),{}),
 'without the climb, dark':((True,True,False),dict(use=abs(ph)>.04))}
def run(nm):
    a,k=CASES[nm];f=F2(*a,**k);ch,rng=samp(f,14000,len(nm));X=ch.reshape(-1,ch.shape[2])[:,:-1];W=f.weight(X);hf=ch.shape[0]//2;A,B=(z[...,:-1].reshape(-1,X.shape[1]) for z in(ch[:hf],ch[hf:]));gap=(abs(A.mean(0)-B.mean(0))/A.std(0)).max()
    X=X[rng.choice(len(X),4000,p=W)];M=rng.normal(.93,.03,len(X));P=np.exp(X[:,0]);plx=X[:,7]-PLX_BIAS;kp=f.get(X,'kappa');ap=np.exp(X[:,3])/plx;m1=mass(ap,P/YR,M);m2=mass(ap*kp,P/YR,M);m0=mass(ap,P/YR,np.full(len(X),.93))
    Q=lambda v:[float(z) for z in np.percentile(v,[2.5,16,50,84,97.5])];K=f.K1(X)
    o=dict(P=Q(P),e=Q(X[:,1]),Tp=Q(X[:,2]),w=Q(np.degrees(X[:,5])),i=Q(np.degrees(np.arccos(X[:,4]))),K=Q(K),kappa=Q(kp),mass_light=Q(m1),mass_vel=Q(m2),mass_fixed_host=Q(m0),aphot=Q(np.exp(X[:,3])),dt=Q(X[:,f.k['dt']]),scatter=Q(np.exp(X[:,f.k['lnq']])),next=Q(X[:,2]+2*P),eff=float(1/(W**2).sum()/len(W)),gap=float(gap),swing=None)
    return nm,o,X[:300].tolist()
if __name__=='__main__':
    with Pool(7) as p:R=p.map(run,list(CASES),chunksize=1)
    json.dump({a:b for a,b,_ in R},open('joint.json','w'),indent=1)
    for a,b,_ in R:print(a,{k:(np.round(v,4).tolist() if isinstance(v,list) else v) for k,v in b.items()},flush=True)
