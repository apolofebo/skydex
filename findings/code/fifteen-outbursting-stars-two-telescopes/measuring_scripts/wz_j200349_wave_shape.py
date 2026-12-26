import sys; sys.path.insert(0,".")
from wz_j200349_period_search import *
from scipy.optimize import minimize_scalar, curve_fit
rng=np.random.default_rng(11)
def sel(a,b,dk,src=Y,fl=0):
    m=(T>=a)&(T<b)&(bg<5000); t=T[m]; y=src[m]+fl; r,tr=rel(y,t,dk); s=1.4826*np.median(np.abs(r-np.median(r))); o=np.abs(r)<6*s; w=1/np.sqrt((3**2+tr/158.4)/tr**2+ (0.008)**2); return t[o],y[o],tr[o],r[o],w[o]
def rss(t,r,w,dk,f,nh): return fit(t,r,w,dk,f,nh)[3]
def best(t,r,w,dk,nh,f0,df=1.0):
    g=np.linspace(f0-df,f0+df,161); v=[rss(t,r,w,dk,f,nh) for f in g]; i=int(np.argmin(v)); z=minimize_scalar(lambda f:rss(t,r,w,dk,f,nh),bounds=(g[max(i-1,0)],g[min(i+1,160)]),method="bounded"); return z.x,z.fun
win=dict(rise=(4202.2,4202.95,.25),top1=(4202.75,4203.35,.3),A1=(4202.95,4203.65,.35),A2=(4203.65,4204.35,.35),A3=(4204.35,4205.09,.35),h1=(4202.95,4204.02,.4),h2=(4204.02,4205.09,.4),after=(4202.95,4205.09,.45),all=(4202.2,4205.09,.3))
f0=17.34
for k,(a,b,dk) in win.items():
    t,y,tr,r,w=sel(a,b,dk); f,s=best(t,r,w,dk,2,f0); tr2,x,e,_=fit(t,r,w,dk,f,2); n=len(t); m0=rss(t,r,w,dk,f,0) if False else None
    A1,A2=np.hypot(*x[:2]),np.hypot(*x[2:]); res=r-(base(t,dk) @ np.linalg.lstsq(np.c_[base(t,dk),*[g(2*np.pi*f*h*t) for h in (1,2) for g in (np.cos,np.sin)]]*w[:,None],r*w,rcond=None)[0][:base(t,dk).shape[1]]); 
    # block bootstrap of residuals (blocks 40 min)
    M=np.c_[base(t,dk),np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t),np.cos(4*np.pi*f*t),np.sin(4*np.pi*f*t)]; X=np.linalg.lstsq(M*w[:,None],r*w,rcond=None)[0]; mod=M @ X; e0=r-mod; L0=12; fs=[]; am=[]
    for _ in range(150):
        ii=np.concatenate([np.arange(q,q+L0) for q in rng.integers(0,n-L0,n//L0+1)])[:n]; rr=mod+e0[ii]; ff,_s=best(t,rr,w,dk,2,f,.5); fs.append(ff); xx=fit(t,rr,w,dk,ff,2)[1]; am.append([np.hypot(*xx[:2]),np.hypot(*xx[2:])])
    fs=np.array(fs); am=np.array(am); lo,hi=np.percentile(1440/fs,[16,84])
    grid=np.arange(n); 
    print("%-5s P=%.3f min (+%.3f -%.3f, sd %.3f) = %.5f d | semi-amp P %.2f+-%.2f%%, P/2 %.2f+-%.2f%% | resid sd %.2f%% (photon+sky %.2f%%)"%(k,1440/f,hi-1440/f,1440/f-lo,np.std(1440/fs),1/f,100*A1,100*am[:,0].std(),100*A2,100*am[:,1].std(),100*e0.std(),100*np.median(np.sqrt(9+tr/158.4)/tr)),flush=True)
# true period: free harmonics; compare P (n harm), 2P, P/2 , 3P with BIC on red-noise scaled chi2
t,y,tr,r,w=sel(*win["after"]); dk=.45
print("\nmodel comparison (after top): RSS/dof scaled")
s0=None
for lab,f,nh in [("P/2 h1",34.68,1),("P/2 h1-3",34.68,3),("P h1",f0,1),("P h1-2",f0,2),("P h1-3",f0,3),("P h1-4",f0,4),("2P h1-4",f0/2,4),("2P h1-6",f0/2,6),("2P h1-8",f0/2,8)]:
    ff,s=best(t,r,w,dk,nh,f,.4 if f<30 else .8); 
    if s0 is None: 
        s0=best(t,r,w,dk,4,f0/2,.4)[1]; sc=s0/(len(t)-20)
        # red noise: effective N from autocorrelation of residuals
    print("%-9s P=%.3f chi2=%.1f  k=%d BIC=%.1f"%(lab,1440/ff,s/sc,2*nh+1,s/sc+(2*nh+1)*np.log(len(t))))
# odd-even: fold on 2P and compare halves
f=best(t,r,w,dk,2,f0)[0]; ph=(t*f)%2; 
def fold(t,r,f,nb,per=1): 
    p=(t*f)%per; b=(p/per*nb).astype(int); return np.array([r[b==i].mean() for i in range(nb)]),np.array([r[b==i].std()/np.sqrt((b==i).sum()) for i in range(nb)])
fo,fe=fold(t,r,f,20,2); d=fo[:10]-fo[10:]; ed=np.hypot(fe[:10],fe[10:]); print("odd-even fold diff chi2 %.1f/10 (white errors)"%((d/ed)**2).sum(), np.round(100*d,2))
# autocorr
e0=r-fit(t,r,w,dk,f,3)[0]
T0=4203.0
print("\nfolds rel. light in % (P from all), phase 0 = BTJD 4203.0")
fa=17.34
for k in ("rise","A1","A2","A3"):
    t,y,tr,r,w=sel(*win[k]); 
    m,e=fold(t-T0,r,fa,12); print("%-5s"%k,np.round(100*m,2),"+-",round(100*e.mean(),2))
# amplitude vs time in 0.25-d sliding
print("\nsliding 0.35 d, f fixed 17.34: t, A(P)%, A(P/2)%, phase P, phase P/2")
for c in np.arange(4202.3,4205.0,.15):
    t,y,tr,r,w=sel(c-.175,c+.175,.18); 
    if len(t)<90: continue
    _,x,e,_=fit(t-T0,r,w,.18,17.34,2); print("%.2f  %.2f+-%.2f  %.2f+-%.2f  %.2f  %.2f"%(c,100*np.hypot(*x[:2]),100*e[:2].mean(),100*np.hypot(*x[2:]),100*e[2:].mean(),(np.arctan2(x[1],x[0])/2/np.pi)%1,(np.arctan2(x[3],x[2])/2/np.pi)%1))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fg,ax=plt.subplots(4,1,figsize=(12,14)); m=(T>4201.8)&(bg<5000); 
b=lambda x,k:x[:len(x)//k*k].reshape(-1,k).mean(1)
ax[0].plot(b(T[m],3),b(Y[m],3),"k.",ms=3)
t,y,tr,r,w=sel(4202.2,4205.09,.3); ax[1].plot(b(t,3),100*b(r,3),"k.-",lw=.5,ms=3); [ax[1].axvline(T0+i/17.34,c="r",lw=.3) for i in range(-14,37)]; ax[1].set_ylim(-6,6)
p,c=pg(t,r,w,.3,1); ax[2].plot(F,p,lw=.7); ax[2].set_xlim(2,80)
for k,cc in zip(("rise","A1","A2","A3"),"kbrg"):
    t,y,tr,r,w=sel(*win[k]); mm,e=fold(t-T0,r,fa,16); x=np.arange(16)/16; ax[3].errorbar(np.r_[x,x+1],100*np.r_[mm,mm],100*np.r_[e,e],c=cc,label=k)
ax[3].legend(); plt.savefig(V+"out/shp.png",dpi=80)
