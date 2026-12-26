import numpy as np
from scipy.interpolate import BSpline
V="data/"
L=np.load(V+"out/lc104.npz"); T=L["t"]; bg=L["bg"]; Q=(T>4198.4)&(T<4201.7)&(bg<130)
Y=L["tgt"]-np.median(L["tgt"][Q]); starF=L["starF"]; star=L["star"]; emp=L["emp"]
F=np.arange(2.4,144,0.02)
def base(t,dk):   # cubic spline trend, knots every dk days
    a,b=t[0],t[-1]; n=max(int(round((b-a)/dk)),1); k=np.r_[[a]*3,np.linspace(a,b,n+1),[b]*3]; return np.nan_to_num(BSpline.design_matrix(np.clip(t,a,b-1e-9),k,3).toarray())
def pg(t,y,w,dk,nh=1,F=F):   # delta chi2 of nh harmonics over the trend, exact joint fit through projection
    B=base(t,dk)*w[:,None]; U,s,_=np.linalg.svd(B,full_matrices=False); U=U[:,s>1e-9*s[0]]; r=y*w; r=r-U @ (U.T @ r); c0=(r**2).sum(); out=np.empty(len(F))
    for i,f in enumerate(F):
        A=np.c_[tuple(g(2*np.pi*f*h*t) for h in range(1,nh+1) for g in (np.cos,np.sin))]*w[:,None]; A=A-U @ (U.T @ A); x,*_=np.linalg.lstsq(A,r,rcond=None); out[i]=c0-((r-A @ x)**2).sum()
    dof=len(t)-U.shape[1]; return out*dof/c0, c0/dof
def fit(t,y,w,dk,f,nh):
    B=base(t,dk); A=np.c_[tuple(g(2*np.pi*f*h*t) for h in range(1,nh+1) for g in (np.cos,np.sin))]; M=np.c_[B,A]*w[:,None]; x,*_=np.linalg.lstsq(M,y*w,rcond=None); C=np.linalg.pinv(M.T @ M); r=y*w-M @ x; return B @ x[:B.shape[1]],x[B.shape[1]:],np.sqrt(np.diag(C))[B.shape[1]:],(r**2).sum()
def tops(p,F=F,n=5,sep=.5):
    got=[]
    for j in np.argsort(p)[::-1]:
        if all(abs(F[j]-F[i])>sep for i in got): got.append(j)
        if len(got)==n: break
    return got
W=dict(rise=(4202.2,4202.95),after=(4202.95,4205.09),A1=(4202.95,4203.65),A2=(4203.65,4204.35),A3=(4204.35,4205.09),h1=(4202.95,4204.02),h2=(4204.02,4205.09),all=(4202.2,4205.09))
DK=dict(rise=.25,after=.45,A1=.35,A2=.35,A3=.35,h1=.4,h2=.4,all=.3)
def rel(y,t,dk):  # relative light
    B=base(t,dk); x,*_=np.linalg.lstsq(B,y,rcond=None); tr=B @ x; return y/tr-1,tr
if __name__=="__main__":
    for k,(a,b) in W.items():
        m=(T>=a)&(T<b)&(bg<5000); t=T[m]; y=Y[m]; r,tr=rel(y,t,DK[k]); w=tr/np.sqrt(3**2+tr/158.4)   # weight in relative units
        o=np.abs(r-np.median(r))<6*1.4826*np.median(np.abs(r-np.median(r))); t,r,w=t[o],r[o],w[o]
        for nh in (1,2):
            p,c=pg(t,r,w,DK[k],nh); j=tops(p); print("%-5s nh=%d n=%d chi2/dof %.2f | "%(k,nh,len(t),c)+"  ".join("P=%.3f min(f=%.2f) D=%.0f"%(1440/F[i],F[i],p[i]) for i in j),flush=True)
            if nh==1: # controls
                ce=[]
                for e in emp: 
                    ee=e[m][o]; q,_=pg(t,ee/tr[o],w,DK[k],1,F[::3]); ce.append(q.max())
                cs=[]
                for s,fl in zip(star,starF):
                    if not 180<fl<900: continue
                    yy=s[m][o]+fl; rr,_t=rel(yy,t,DK[k]); q,_=pg(t,rr,np.ones(len(t)),DK[k],1,F[::3]); i=q.argmax(); cs.append((round(q[i]),round(1440/F[::3][i],1)))
                print("      empties max D: median %.0f max %.0f (n=%d); stars (D,P):"%(np.median(ce),max(ce),len(ce)),cs,flush=True)
