# blind period search in the event, 1 to 8 h (30-min images: 1 h is the limit; shorter ones fold back), amplitude scaled with the light (relative) and absolute; same search at 40 empty places with the same event injected, and injected humps for the sensitivity
import numpy as np,sys,warnings; warnings.filterwarnings("ignore")
from dn_j143705_tess_tools import *
z=np.load("cuts/ev_s0011.npz"); t,F,w,x,y,tx,ty=load("cuts/ev_s0011.npz",2019.33); n,ny,nx=F.shape; Y,X=np.mgrid[:ny,:nx].astype(float); ps=(0.58,1.48,0.32); tx-=.074; ty+=.063
b=np.quantile(F.reshape(n,-1),.15,axis=1); e=b-np.quantile(b,.05); T0,T1=1603.15,1610.6; tr=((t<T0)|(t>T1))&(e<120); use=e<400; ref=np.median(F[tr&(e<20)],0); D=F-ref
def lc(cx,cy,K=8,inj=None,R=2.6):
    P=psfs(ny,nx,np.array([cx]),np.array([cy]),ps)[0]; Dd=D if inj is None else D+inj[:,None,None]*P; far=(np.hypot(X-cx,Y-cy)>3.5)&(ref<np.quantile(ref,.97)); M=Dd[:,far]; s=np.median(abs(M[tr]),0)+1; U,S,V=np.linalg.svd(M[use]/s,full_matrices=False); A=np.zeros((n,K+1)); A[use,:K]=U[:,:K]*S[:K]/S[0]; A[:,K]=1; m=np.hypot(X-cx,Y-cy)<4.2; C,*_=np.linalg.lstsq(A[tr],Dd[tr][:,m],rcond=None); Z=np.zeros_like(D); Z[:,m]=Dd[:,m]-A @ C; k=np.hypot(X-cx,Y-cy)<R; B=np.stack([P[k],np.ones(k.sum())],1); return np.linalg.lstsq(B,Z[:,k].T,rcond=None)[0][0]
mdl=np.interp(t,[1603.3,1603.6,1603.85,1604.5,1606,1608,1610.5],[0,7.5,13.2,10.3,6.7,4.7,3],left=0,right=0)
def trend(tt,dk): 
    kn=np.linspace(tt[0],tt[-1],max(2,int(round((tt[-1]-tt[0])/dk)))+1); u=(tt[:,None]-kn[None])/(kn[1]-kn[0]); return np.stack([np.maximum(0,1-abs(u[:,i])) for i in range(len(kn))],1)
fs=np.arange(3,24,.02)
def search(a,t0,t1,dk,rel):
    m=(t>=t0)&(t<t1)&(e<100); tt,yy=t[m],a[m]; sc=(mdl[m]/mdl[m].max()) if rel else np.ones(m.sum()); B=trend(tt,dk); ok=np.ones(len(tt),bool)
    for _ in range(3): c,*_=np.linalg.lstsq(B[ok],yy[ok],rcond=None); r=yy-B @ c; s=1.4826*np.median(abs(r[ok])); ok=abs(r)<4*s
    tt,yy,B,sc=tt[ok],yy[ok],B[ok],sc[ok]; Q,_=np.linalg.qr(B); r=yy-Q @ (Q.T @ yy); c0=r @ r; P=np.empty(len(fs)); A_=np.empty(len(fs))
    for i,f in enumerate(fs): A=np.stack([sc*np.sin(2*np.pi*f*tt),sc*np.cos(2*np.pi*f*tt)],1); A=A-Q @ (Q.T @ A); X_,*_=np.linalg.lstsq(A,r,rcond=None); q=r-A @ X_; P[i]=(c0-q @ q)/(c0/(len(tt)-B.shape[1])); A_[i]=np.hypot(*X_)
    return P,A_,len(tt),(c0/(len(tt)-B.shape[1]))**.5
a=lc(tx,ty); rng=np.random.default_rng(4); pl=[]
while len(pl)<40:
    cx,cy=rng.uniform(4.5,nx-5.5,2)
    if np.hypot(cx-tx,cy-ty)>4 and ref[int(cy+.5),int(cx+.5)]<ref[int(ty+.5),int(tx+.5)]*1.5+15: pl.append((cx,cy))
CC=[lc(*c,8,mdl) for c in pl]
for (t0,t1,dk) in ((1603.85,1607,.5),(1603.85,1606,.4),(1604.5,1609.7,.6),(1603.3,1603.9,.3)):
    for rel in (True,False):
        P,A,nn,s=search(a,t0,t1,dk,rel); o=[]
        for j in np.argsort(P)[::-1]:
            if all(abs(fs[j]-fs[i])>.5 for i in o): o.append(j)
            if len(o)>=4: break
        mx=np.array([search(c,t0,t1,dk,rel)[0].max() for c in CC]); i=(fs>14)&(fs<19.5); ms=np.array([search(c,t0,t1,dk,rel)[0][i].max() for c in CC]) if rel else mx*0
        print(f"{t0}-{t1} rel {rel} n {nn} noise {s:.2f}: "+" ".join("%.2f/d (%.0f min, power %.1f, amp %.2f e/s)"%(fs[j],1440/fs[j],P[j],A[j]) for j in o)+" | controls highest power median %.1f, share above target %.2f; in 74-103 min: target %.1f, controls above %.2f"%(np.median(mx),(mx>=P.max()).mean(),P[i].max(),(ms>=P[i].max()).mean()))
# sensitivity: humps of relative half-amplitude h at 80-95 min put on the empty places
exp=np.sinc(17*30/1440.)
for h in (.03,.05,.08,.12):
    ok=[]
    for c in pl[:20]:
        f0=rng.uniform(15,18); ph=rng.uniform(0,6.28); q=lc(*c,8,mdl*(1+h*np.sinc(f0*30/1440)*np.sin(2*np.pi*f0*t+ph))); P,_,_,_=search(q,1603.85,1607,.5,True); ok.append(abs(fs[np.argmax(P)]-f0)<.3)
    print("injected half-amplitude %.0f %% (before smoothing by the 30-min exposure): found as the highest peak at %.0f %% of places"%(100*h,100*np.mean(ok)))
# shape: power law and exponential after the top
m=(t>1604)&(t<1609.7)&(e<100); tt,yy=t[m],a[m]
for nm,f in (("power law",lambda p:p[0]*np.clip(tt-p[2],.01,None)**-p[1]),("exponential",lambda p:p[0]*np.exp(-(tt-1604)/p[1])),):
    r=least_squares(lambda p:(f(p)-yy)/1.28,[12,.6,1603.] if nm[0]=="p" else [12,3.]); print(nm,np.round(r.x,2),"chi2 %.0f/%d"%(2*r.cost,len(tt)-len(r.x)))
m=(t>1603)&(t<1603.95); print("rise:"," ".join("%.3f:%.1f"%q for q in zip(t[m],a[m])))
np.savez("out/hump.npz",t=t,a=a,e=e)
