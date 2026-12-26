"""faster orbit sums: blocks of radii share cached image planes; nearest-grid longitude shift"""
import sys,os,numpy as np,numba as nb
sys.path.insert(0,os.path.expanduser('work/wA/code')); from geom import *; from psum import poly_uv,wdot
@nb.njit(parallel=True,cache=True,fastmath=True)
def psum(F,px,py,pz,xc,yc,ts,ex,AA,nA,dL,nL,hk,pq,wd,blk):
    """F (Q,n,n) float32, pixel centres relative to the cut; returns num (nA,nL): sum over planes along each orbit; epoch longitude = index*dL"""
    nQ,ny,nx=F.shape; NA=len(AA); num=np.zeros((NA,nL),np.float32); nB=(NA+blk-1)//blk; nE=px.shape[0]; stat=(hk[0]==0 and hk[1]==0 and pq[0]==0 and pq[1]==0)
    for b in nb.prange(nB):
        i0=b*blk; i1=min(NA,i0+blk); m=i1-i0; X=np.zeros((m,nL),np.float32); Y=np.zeros((m,nL),np.float32); last=-1
        for q in range(nQ):
            e=ex[q]; key=e
            if (key!=last) or not stat:
                if stat or (key!=last) or (q%9==0):
                    P=px[e]; R=py[e]; zx=pz[e,0]; zy=pz[e,1]
                    for ia in range(m):
                        a=AA[i0+ia]/1e5; g=wd[i0+ia]*ts[q]; cg=np.cos(g); sg=np.sin(g); h=hk[0]*cg+hk[1]*sg; k=hk[1]*cg-hk[0]*sg; s=pq[0]*cg-pq[1]*sg; c=pq[1]*cg+pq[0]*sg
                        for il in range(nL):
                            C=np.cos(il*dL); S=np.sin(il*dL); rr=a*(1-k*C-h*S); dt=2*(k*S-h*C); u=rr*(C-S*dt); v=rr*(S+C*dt); z=a*(c*S-s*C); u2=u*u
                            X[ia,il]=P[0]+v*(P[1]+v*(P[2]+v*P[3]))+u*(P[4]+v*(P[5]+v*P[6]))+u2*(P[7]+v*P[8])+u2*u*P[9]+z*zx
                            Y[ia,il]=R[0]+v*(R[1]+v*(R[2]+v*R[3]))+u*(R[4]+v*(R[5]+v*R[6]))+u2*(R[7]+v*R[8])+u2*u*R[9]+z*zy
                    last=key
            f=F[q]; x0=np.float32(xc[q]); y0=np.float32(yc[q])
            for ia in range(m):
                sh=int(np.floor(((nA[i0+ia]*ts[q])%(2*np.pi))/dL+0.5)); out=num[i0+ia]
                for il in range(nL):
                    x=X[ia,il]+x0; y=Y[ia,il]+y0
                    if x<0 or y<0 or x>=nx-1 or y>=ny-1: continue
                    ix=int(x); iy=int(y); fx=x-ix; fy=y-iy
                    val=(1-fy)*((1-fx)*f[iy,ix]+fx*f[iy,ix+1])+fy*((1-fx)*f[iy+1,ix]+fx*f[iy+1,ix+1])
                    t=il-sh
                    if t<0: t+=nL
                    out[t]+=val
    return num
