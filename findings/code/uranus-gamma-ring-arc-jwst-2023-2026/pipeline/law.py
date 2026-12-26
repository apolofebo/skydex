"""own check of the self-gravity edge-wave law and fit to six dates. ring = N streamlines, epicyclic frequency matrix K = kappa - L, L = self-gravity Laplacian (softened below the streamline spacing)"""
import numpy as np,sys
from arc24 import *
G=6.674e-11; a0=RA[g]*1e3; n0=np.radians(ND[g])/86400; ka=np.radians(KP[g])/86400; S1=1.5*ND[g]/RA[g]      # deg/day per km
def Lap(sig,w,N=120,prof='flat'):
    x=(np.arange(N)+.5)/N*w-w/2; dx=w/N; p=np.ones(N) if prof=='flat' else (1-(2*x/w)**2)**.5*4/np.pi if prof=='ell' else np.where(abs(x)>w*.35,2.,4/7.) ; p=p/p.mean()
    d=(x[:,None]-x[None])*1e3; np.fill_diagonal(d,1); M=G*sig*10*p[None]*dx*1e3/(ka*d**2); np.fill_diagonal(M,0); L=np.diag(M.sum(1))-M; return x,np.degrees(L)*86400,p       # sig in g/cm2 -> kg/m2; deg/day
def xeff(js,sig,w=3.38,prof='flat',N=120):
    x,L,p=Lap(1.,w,N,prof); q=np.sqrt(p); Ls=q[:,None]*L/q[None]*1. ; Ls=(Ls+Ls.T)/2; o=[]
    for j in js: o.append(np.linalg.eigvalsh(-S1*j*np.diag(x)+sig*Ls)[0]/(-S1*j))
    return np.array(o)
if __name__=='__main__':
    j=np.array([2,5,10,20,30,40,50,60]); 
    for w in (3.26,): print('distance to own edge, 66 g/cm2:',dict(zip(j,np.round(xeff(j,66.,w),2))))
    # frequency shift: k=-1: w=(m-1)n(x)+..., min eigenvalue; k=+1 mirrored. dw = -k_sign... inner family x<0 -> faster
    js=np.arange(1,81)
    for sg_ in (20,40,66,100,150):
        X=xeff(js,sg_); dw=S1*js*X; rate=np.gradient(dw); print('Sigma %d drift of the envelope (deg in 613 d) m 21-40: %.0f, m 41-60: %.0f'%(sg_,rate[20:40].mean()*613.04,rate[40:60].mean()*613.04))
    ep=['f23','f24','v1','f162','v2','f140']; tt=np.array([T[s]-T['v1'] for s in ep]); floor=float(sys.argv[1]) if len(sys.argv)>1 else 25.
    def data(lo,hi):
        D=[]
        for k in (-1,1):
            ms=np.arange(lo,hi+1); P=[(lambda q,s:(q[0]*np.exp(1j*np.radians((k*KP[g]*(T[s]-T['v1']))%360)),q[1]))(amps(s,k,ms),s) for s in ep]; 
            for i,m in enumerate(ms):
                if (k,m) in((-1,6),(-1,1),(1,0)): continue
                z=np.array([p[0][i] for p in P]); e=np.array([p[1][i] for p in P])*np.array([1.5,1.3,1,1.3,1.6,1.3]); sn=abs(z)/e; s=np.hypot(np.radians(floor),1/np.maximum(sn,.3)); D.append((k,m,np.angle(z),1/s**2,sn))
        return D
    def prep(D): return np.array([d[0] for d in D]),np.array([d[1] for d in D]),np.array([d[2] for d in D]),np.array([d[3] for d in D])
    def score(dw,PH,W,use):       # dw per wave (deg/day); phase of z: brightness Re[z e^{i(m lam-wt)}] -> z(t)=z0 e^{-i dw t}
        R=np.exp(1j*(PH[:,use]+np.radians(np.outer(dw,tt[use])))); W=W[:,use]; return (abs((W*R).sum(1))-0).sum()-0*W.sum()   # von Mises log likelihood up to a constant
    rng=np.random.default_rng(1)
    for lo,hi in ((3,50),(3,20),(21,50),(51,60)):
        kk,mm,PH,W=prep(data(lo,hi)); jj=mm+kk; W=np.minimum(W,1/np.radians(floor)**2)
        for nm,use in (('all six',[0,1,2,3,4,5]),('2024+2023 with visit 1',[0,1,2]),('visit 1, F162M, visit 2, F140M',[2,3,4,5])):
            use=np.array(use); sg=np.r_[0,10,20,30,40,50,60,70,80,100,120,150,200,300,500,1000]
            f=lambda s,PH: score(-kk*0+kk*S1*jj*(xeff(jj,s) if s else np.full(len(jj),1.69)),PH,W,use)
            Xs=[xeff(np.arange(1,90),s)[jj-1] if s else np.full(len(jj),1.69) for s in sg]; sc=np.array([score(kk*S1*jj*X,PH,W,use) for X in Xs]); fr=score(0*jj,PH,W,use); rad=np.array([score(-S1*jj*x,PH,W,use) for x in np.arange(-1.7,1.71,.05)]); off=np.array([score(kk*S1*jj*x,PH,W,use) for x in np.arange(0,1.7,.05)])
            nl=[]
            for _ in range(300):
                P2=rng.uniform(-np.pi,np.pi,PH.shape); 
                if 4 in use: P2[:,4]=P2[:,3]+(PH[:,4]-PH[:,3])
                nl.append(max(score(kk*S1*jj*X,P2,W,use) for X in Xs[1:]))
            i=np.argmax(sc[1:])+1; print('m %d-%d %-32s best Sigma %d, gain over random (mean of best) %+.1f [random spread %.1f, max %+.1f] | over frozen %+.1f | over best single radius (%.2f) %+.1f | over best fixed offset (%.2f) %+.1f |'%(lo,hi,nm,sg[i],sc[i]-np.mean(nl),np.std(nl),max(nl)-np.mean(nl),sc[i]-fr,np.arange(-1.7,1.71,.05)[rad.argmax()],sc[i]-rad.max(),np.arange(0,1.7,.05)[off.argmax()],sc[i]-off.max()),' '.join('%d:%.0f'%(a,b-sc[i]) for a,b in zip(sg,sc)),flush=True)
