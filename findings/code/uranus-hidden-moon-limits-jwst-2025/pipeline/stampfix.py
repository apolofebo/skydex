import numpy as np,numba as nb
from scipy.ndimage import gaussian_filter
@nb.njit(parallel=True,cache=True)
def sacc(r,w,ex,x,y,amp,h,ov,ng,clip,nthr):
    Q,n,_=r.shape; num=np.zeros((nthr,ng,ng)); den=np.zeros((nthr,ng,ng))
    for th in nb.prange(nthr):
        for q in range(th,Q,nthr):
            e=ex[q]; i0=max(0,int(x[q])-h); i1=min(n,int(x[q])+h+2); j0=max(0,int(y[q])-h); j1=min(n,int(y[q])+h+2)
            for j in range(j0,j1):
                v=int(np.floor((j-y[q]+h)*ov+0.5))
                if v<0 or v>=ng: continue
                for i in range(i0,i1):
                    u=int(np.floor((i-x[q]+h)*ov+0.5))
                    if u<0 or u>=ng or r[q,j,i]==0: continue
                    ww=w[e,j,i]; z=r[q,j,i]; R2=(i-x[q])**2+(j-y[q])**2
                    if ww<=0: continue
                    if R2>16 and z*z*ww>clip*clip: continue
                    num[th,v,u]+=z*amp[q]*ww; den[th,v,u]+=ww*amp[q]*amp[q]
    return num,den
@nb.njit(parallel=True,cache=True)
def sapp(r,M,x,y,amp,h,ov):
    Q,n,_=r.shape; ng=M.shape[0]
    for q in nb.prange(Q):
        for j in range(max(0,int(y[q])-h),min(n,int(y[q])+h+2)):
            v=(j-y[q]+h)*ov; b=int(np.floor(v)); fy=v-b
            if b<0 or b>=ng-1: continue
            for i in range(max(0,int(x[q])-h),min(n,int(x[q])+h+2)):
                u=(i-x[q]+h)*ov; a=int(np.floor(u)); fx=u-a
                if a<0 or a>=ng-1 or r[q,j,i]==0: continue
                r[q,j,i]-=amp[q]*((1-fy)*((1-fx)*M[b,a]+fx*M[b,a+1])+fy*((1-fx)*M[b+1,a]+fx*M[b+1,a+1]))
def fix(r,w,ex,x,y,amp,h=36,ov=3,clip=6.,it=2):
    """residual light in the frame of one moon (relative to its flux amp), removed in place"""
    ng=(2*h+1)*ov; T=0
    for _ in range(it):
        a,b=sacc(r,w,ex,x,y,amp,h,ov,ng,clip,4); a,b=a.sum(0),b.sum(0); s=0.7; b2=gaussian_filter(b,s); M=gaussian_filter(a,s)/np.maximum(b2,1e-12); M[b2<=0]=0; sapp(r,M,x,y,amp,h,ov); T=T+M
    return T
