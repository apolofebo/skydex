"""search for one unseen moon that drives waves in several rings at once (same pattern speed, crests locked to one longitude, both visits); leakage from the gamma ring removed first"""
import sys; sys.path.insert(0,'work/wC'); from wf import *
F={v:pickle.load(open(W+'fine_v%d.pkl'%v,'rb')) for v in (1,2)}; EP={1:2460708.5680738916,2:2460955.765057}; dt=EP[2]-EP[1]
WID=dict(zip(RN,[2.,2.5,2.5,7.5,8.,2.,3.38,4.98,2.,58.6])); DIL=dict(zip(RN,[1,1,1,1,1,.1,1,1,0,1])); USE=[r for r in RN if r!='lambda']
def load(v):
    f=F[v]; n=len(f['r']); Z={}
    for q in range(n):
        if abs(f['k'][q])==1: Z[RN[f['r'][q]],int(f['m'][q]),int(f['k'][q])]=100*(f['u'][q]-1j*f['u'][n+q])/f['I0'][f['r'][q]]
    return Z
def clean(Z,I0,known=True):
    """remove leakage: each ring regressed on gamma and delta waves of the same m and type"""
    O=dict(Z); S={}
    for r in USE:
        for k in (-1,1):
            ms=[m for (a,m,c) in Z if a==r and c==k and m>=5]; ms=sorted(ms); z=np.array([Z[r,m,k] for m in ms])
            if r not in('gamma','delta','epsilon'):
                X=np.array([[Z['gamma',m,k],Z['delta',m,k]] for m in ms]); w=np.ones(len(ms)); 
                for _ in range(4): c=np.linalg.lstsq(X*w[:,None],z*w,rcond=None)[0]; e=np.abs(z-X@c); w=1/np.sqrt(1+(e/(1.5*np.median(e)+1e-9))**2)
                z=z-X@c
                for m,x in zip(ms,z): O[r,m,k]=x
            for j,m in enumerate(ms):
                nb=np.abs(z[[x for x in range(len(ms)) if x!=j and abs(ms[x]-m)<=8]]); S[r,m,k]=max(np.median(nb)/1.1774,.008)     # one-component noise from the neighbours
    return O,S
def model(ns,ZS,sg=True):
    """list of (ring,m,k,model amplitude for a^2*mu=1 km^2 in %, sign)"""
    out=[]
    for r in USE:
        i=RN.index(r); d=ND[i]-ns; k=-1 if d>0 else 1; ms=KP[i]/abs(d)
        for m in range(max(int(ms)-1,2),int(ms)+3):
            if (r,m,k) not in ZS: continue
            g=m*ND[i]+k*KP[i]-m*ns; da=g/(1.5*ND[i]/RA[i]*(m+k)); D=abs(da)
            if D>150: continue
            if r=='epsilon': amp=100*.517/max(abs(D-29.),1.5)/58.6
            else: amp=DIL[r]*24.3/(WID[r]*np.hypot(D,.6))
            s=-1. if (da>0)==(k<0) or not sg else 1.
            out.append((r,m,k,amp*s))
    return out
def score(ns,Z,S,lam,sg=True):
    """best amplitude and signal to noise over the moon's longitude in visit 1 (visit 2 tied by ns)"""
    num=np.zeros(len(lam)); den=0.
    for r,m,k,a in model(ns,S[1],sg):
        for v in (1,2):
            if (r,m,k) not in S[v]: continue
            s2=S[v][r,m,k]**2; z=Z[v][r,m,k]*np.exp(1j*np.radians(m*(lam+(ns*dt if v==2 else 0)))); num+=a*z.real/s2; den+=a*a/s2
    return (num/np.sqrt(den),num/den) if den>0 else (num,num)
if __name__=='__main__':
    Z={};S={}
    for v in (1,2): Z0=load(v); Z[v],S[v]=clean(Z0,F[v]['I0'])
    lam=np.arange(0,360,1.); print('noise (one component, %) at m=20 inward: ',{r:(round(S[1].get((r,20,-1),np.nan),3),round(S[2].get((r,20,-1),np.nan),3)) for r in USE})
    grid=np.arange(560,1480,.01); best=np.zeros((len(grid),4))
    for sg in (True,):
        for q,ns in enumerate(grid):
            sn,am=score(ns,Z,S,lam,sg); o=np.argmax(sn); best[q]=(sn[o],am[o],lam[o],len(model(ns,S[1])))
    np.save(W+'moonfilter.npy',np.c_[grid,best]); o=np.argsort(-best[:,0]); seen=[]
    print('strongest candidates: speed, S/N, a^2 mu -> radius for 1 g/cm3, longitude in visit 1, waves used')
    for q in o:
        if any(abs(grid[q]-x)<1.0 for x in seen): continue
        seen.append(grid[q]); ns=grid[q]; mu=best[q,1]/47000.**2; Rk=(max(mu,1e-20)/4.825e-14)**(1/3.); print('%9.2f  S/N %.1f  R %.1f km  lon %.0f  '%(ns,best[q,0],Rk,best[q,2]),', '.join('%s %d%s %.3f%%'%(r,m,'-+'[int(k>0)],abs(Z[1][r,m,k])) for r,m,k,a in sorted(model(ns,S[1]),key=lambda t:-abs(t[3])/S[1][t[0],t[1],t[2]])[:4]))
        if len(seen)>=22: break
