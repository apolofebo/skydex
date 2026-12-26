import numpy as np; from astropy.timeseries import LombScargle
r=np.load('out/s87_ab.npz'); t=r['t']; bg=r['bg']; A=r['a']; rng=np.random.default_rng(5)
# scattered light: response of route A in orbit 1 (star quiet), falling and rising branch, applied to orbit 2
base=np.median(A[(t>3667)&(t<3675.8)]); q=(t<3667.0); o=np.argsort(bg[q]); x=bg[q][o]; y=(A[q]-base)[o]; e=np.quantile(x,np.linspace(0,1,25)); X=[];Y=[]
for a,b in zip(e[:-1],e[1:]):
    m=(x>=a)&(x<=b); X.append(np.median(x[m])); Y.append(np.median(y[m]))
print('quiet level A %.2f'%base,' response:',[(round(a),round(b,1)) for a,b in zip(X,Y)][::3])
c=A-base-np.interp(bg,[89]+X[1:],[0]+Y[1:]); cE=[ (lambda E: E-np.median(E[(t>3667)&(t<3675.8)]))(E) for E in r['E']]
print('S87 star flux, scattered light corrected (quarter days):',' '.join('%.2f:%.1f'%(k+.125,np.median(c[(t>=k)&(t<k+.25)])) for k in np.arange(3675.5,3690,.25) if ((t>=k)&(t<k+.25)).sum()>5))
np.savez('out/s87_corr.npz',t=t,f=c,bg=bg)
def det(t,y,w=.9):
    o=np.empty(len(t))
    for j in range(len(t)):
        m=abs(t-t[j])<w/2; x=t[m]-t[j]; o[j]=np.polyfit(x,y[m],2)[-1]
    return o
def best(T,D,lo=1.6,hi=1.9,n=2):
    fs=np.linspace(24/hi,24/lo,4001); p=LombScargle(T,D,nterms=n,fit_mean=False,center_data=False).power(fs) if n==1 else np.array([0]); 
    if n==1: return 24/fs[np.argmax(p)]
    ch=[]; 
    for f in fs[::4]:
        a=2*np.pi*f*T; M=np.c_[np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a)]; z=np.linalg.solve(M.T @ M,M.T @ D); ch.append(z @ (M.T @ D))
    return 24/fs[::4][np.argmax(ch)]
def prep(a,b):
    m=(t>a)&(t<b); T,Y=t[m],A[m]; d=Y-det(T,Y); s=1.4826*np.median(abs(d)); k=abs(d)<4*s; return T[k],d[k]
for a,b in ((3680.6,3687.2),(3678.3,3687.2),(3676.2,3678.3),(3678.3,3680.6),(3680.6,3682.1),(3682.1,3683.6),(3683.8,3685.5),(3685.5,3687.2),(3680.6,3683.6)):
    T,D=prep(a,b); P=best(T,D); 
    # block bootstrap of the residual, one superhump per block
    al=2*np.pi*24/P*T; M=np.c_[np.cos(al),np.sin(al),np.cos(2*al),np.sin(2*al)]; z=np.linalg.lstsq(M,D,rcond=None)[0]; mod=M @ z; res=D-mod; bl=np.floor(T/.073).astype(int); u=np.unique(bl); I={k:np.where(bl==k)[0] for k in u}; PP=[]
    for _ in range(60):
        rr=np.empty(len(T))
        for k in u: src=I[u[rng.integers(len(u))]]; rr[I[k]]=res[rng.choice(src,len(I[k]))]*rng.choice((-1,1))
        PP.append(best(T,mod+rr))
    m=(t>a)&(t<b); lev=np.median(c[m]); g=np.linspace(0,1,200); al=2*np.pi*g; w=np.c_[np.cos(al),np.sin(al),np.cos(2*al),np.sin(2*al)] @ z
    ph=g[np.argmax(w)]; T0=T.mean(); E0=np.round(T0*24/P); print('%.1f-%.1f n %d P %.4f +- %.4f h | first wave %.2f second %.2f e/s, full height %.2f = %.0f %% of the star (%.1f e/s) | maximum BTJD %.4f'%(a,b,len(T),P,np.std(PP),np.hypot(*z[:2]),np.hypot(*z[2:]),np.ptp(w),100*np.ptp(w)/lev,lev,(E0+ph)*P/24))
