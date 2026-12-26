"""optimal weighting of ramp differences, matched filter, and sums along orbits"""
import numpy as np,os,sys
sys.path.insert(0,os.path.expanduser('work/code')); from geom import *
import numba as nb
from scipy.signal import fftconvolve
import scipy.fft as sf
@nb.njit(parallel=True,cache=True,fastmath=True)
def cinv(r,fl,var,rn2,ni,nk,e,w):
    """r (ni*nk,ny,nx): group differences; e=C^-1 r, w=diag(C^-1); flagged samples get zero weight. var: photon variance per difference (DN^2)"""
    ny,nx=var.shape
    for y in nb.prange(ny):
        c=np.zeros(nk); d=np.zeros(nk); l=np.zeros(nk); u=np.zeros(nk)
        for x in range(nx):
            v=var[y,x]
            for i in range(ni):
                q0=i*nk
                # LDL^T of tridiagonal with big diagonal where flagged
                for k in range(nk):
                    dk=v+2*rn2
                    if fl[q0+k,y,x] or not np.isfinite(v): dk=1e12
                    c[k]=dk
                d[0]=c[0]
                for k in range(1,nk): l[k]=-rn2/d[k-1]; d[k]=c[k]+rn2*l[k]
                # solve
                u[0]=0. if c[0]>1e11 else r[q0,y,x]
                for k in range(1,nk): u[k]=(0. if c[k]>1e11 else r[q0+k,y,x])-l[k]*u[k-1]
                u[nk-1]=u[nk-1]/d[nk-1]
                for k in range(nk-2,-1,-1): u[k]=u[k]/d[k]-l[k+1]*u[k+1]
                # diag of inverse by backward recursion
                g=1/d[nk-1]; 
                for k in range(nk-1,-1,-1):
                    if k<nk-1: g=1/d[k]+l[k+1]*l[k+1]*g
                    bad=c[k]>1e11
                    e[q0+k,y,x]=0. if bad else u[k]
                    w[q0+k,y,x]=0. if bad else g
def convolve(e,psf,workers=4):
    """correlate each plane with psf"""
    n=e.shape[1]; h=psf.shape[0]//2; m=sf.next_fast_len(n+2*h,real=True); K=sf.rfft2(psf[::-1,::-1].astype('f4'),(m,m)); out=np.empty_like(e)
    for a in range(0,len(e),16):
        f=sf.irfft2(sf.rfft2(e[a:a+16],(m,m),workers=workers)*K,(m,m),workers=workers); out[a:a+16]=f[:,h:h+n,h:h+n]
    return out
def poly_uv(ob,cam,cen,amax=190000.,order=3):
    """pixel offsets (x,y) from the planet centre as polynomial of in-plane coordinates u,v (units of 1e5 km) and height w"""
    g=np.linspace(-1,1,25)*amax; U,V=np.meshgrid(g,g); U,V=U.ravel(),V.ravel(); r=np.multiply.outer(E1,U)+np.multiply.outer(E2,V); xi,eta=ob.proj(r); x,y=cam.sky2pix(xi,eta,*cen)
    T=np.stack([(U/1e5)**i*(V/1e5)**j for i in range(order+1) for j in range(order+1-i)],1); cx=np.linalg.lstsq(T,x-cen[0],rcond=None)[0]; cy=np.linalg.lstsq(T,y-cen[1],rcond=None)[0]
    xi,eta=ob.proj(N[:,None]*1e5); xz,yz=cam.sky2pix(xi,eta,*cen); return cx,cy,np.array([xz[0]-cen[0],yz[0]-cen[1]])
@nb.njit(parallel=True,cache=True,fastmath=True)
def pathsum(F,Dm,px,py,pz,xc,yc,ts,ex,tint,xi_,yi_,ei,AA,nA,LL,hk,pq,c0,num,den,wd):
    """F (Q,n,n) planes; per plane centre xc,yc, time ts (s), exposure index ex; Dm (E,n,n) information per integration; tint,xi_,yi_,ei integration mid-times/centres/exposures
    orbits: AA (km), mean motion nA, epoch longitudes LL; hk=(h,k), pq=(p,q) small eccentricity/inclination; wd apsidal rate per a"""
    nQ,ny,nx=F.shape; nL=len(LL); nI=len(tint); cl=np.cos(LL); sl=np.sin(LL)
    for ia in nb.prange(len(AA)):
        a=AA[ia]/1e5; n=nA[ia]
        for q in range(nQ+nI):
            den_=q>=nQ
            if den_: t=tint[q-nQ]; e=ei[q-nQ]; X0=xi_[q-nQ]-c0; Y0=yi_[q-nQ]-c0
            else: t=ts[q]; e=ex[q]; X0=xc[q]-c0; Y0=yc[q]-c0
            ph=(n*t)%(2*np.pi); cp=np.cos(ph); sp=np.sin(ph); g=wd[ia]*t; cg=np.cos(g); sg=np.sin(g)
            h=hk[0]*cg+hk[1]*sg; k=hk[1]*cg-hk[0]*sg; s=pq[0]*cg-pq[1]*sg; c=pq[1]*cg+pq[0]*sg
            P=px[e]; R=py[e]; zx=pz[e,0]; zy=pz[e,1]
            for il in range(nL):
                C=cl[il]*cp-sl[il]*sp; S=sl[il]*cp+cl[il]*sp
                rr=a*(1-k*C-h*S); dt=2*(k*S-h*C); u=rr*(C-S*dt); v=rr*(S+C*dt); z=a*(c*S-s*C)
                u2=u*u; v2=v*v
                x=X0+P[0]+v*(P[1]+v*(P[2]+v*P[3]))+u*(P[4]+v*(P[5]+v*P[6]))+u2*(P[7]+v*P[8])+u2*u*P[9]+z*zx
                y=Y0+R[0]+v*(R[1]+v*(R[2]+v*R[3]))+u*(R[4]+v*(R[5]+v*R[6]))+u2*(R[7]+v*R[8])+u2*u*R[9]+z*zy
                i0=int(np.floor(x)); j0=int(np.floor(y))
                if i0<0 or j0<0 or i0>=nx-1 or j0>=ny-1: continue
                fx=x-i0; fy=y-j0
                if den_: den[ia,il]+=(1-fy)*((1-fx)*Dm[e,j0,i0]+fx*Dm[e,j0,i0+1])+fy*((1-fx)*Dm[e,j0+1,i0]+fx*Dm[e,j0+1,i0+1])
                else: num[ia,il]+=(1-fy)*((1-fx)*F[q,j0,i0]+fx*F[q,j0,i0+1])+fy*((1-fx)*F[q,j0+1,i0]+fx*F[q,j0+1,i0+1])
def wdot(a): x=(RE/a)**2; return meanmotion(a)*1.5*J2*x
