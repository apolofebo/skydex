"""LW moon search with the ring waves taken out: residual cubes -> matched filter -> sums along circular equatorial orbits"""
import sys; sys.path.insert(0,'work/wB/code'); from lwring import *
import numba as nb
from scipy.signal import fftconvolve
from geom import meanmotion
@nb.njit(cache=True,fastmath=True)
def mfsum(F,Dn,PX,PY,l0,dl,nph,co,N,D):
    """F,Dn (90,n,n) numerator/denominator; PX,PY (90,na,nl) pixel tracks tabulated at nl longitudes; trial longitudes l0"""
    nk,na,nl=PX.shape; s=F.shape[1]
    for k in range(nk):
        for a in range(na):
            sh=nph[k,a]
            for q in range(N.shape[1]):
                z=(q*dl+sh)%nl; i0=int(z); f=z-i0; i1=i0+1 if i0+1<nl else 0
                x=PX[k,a,i0]*(1-f)+PX[k,a,i1]*f-co[k,0]; y=PY[k,a,i0]*(1-f)+PY[k,a,i1]*f-co[k,1]; i=int(x); j=int(y)
                if x<0 or y<0 or i>=s-1 or j>=s-1: continue
                fu=x-i; fw=y-j; N[a,q]+=(1-fw)*((1-fu)*F[k,j,i]+fu*F[k,j,i+1])+fw*((1-fu)*F[k,j+1,i]+fu*F[k,j+1,i+1]); D[a,q]+=(1-fw)*((1-fu)*Dn[k,j,i]+fu*Dn[k,j,i+1])+fw*((1-fu)*Dn[k,j+1,i]+fu*Dn[k,j+1,i+1])
def waves(j,G,EP,wv):
    """group-level ring-wave images (90,NN,NN) from a list of waves (ring,m,speed) and amplitudes (DN/deg)"""
    z,a,l,B,jd=setup_ring(j,G,EP); tg=(G[1].emit(G[2])-F0[visit(j)]['epoch']).ravel(); C=np.zeros((90,B.shape[1])); 
    for (r,m,o),(A,Bq) in zip(wv['modes'],wv['u']): ph=np.radians(m*o*tg); k=r*(2*MF+1); C[:,k+m]+=A*np.cos(ph)-Bq*np.sin(ph); C[:,k+MF+m]+=A*np.sin(ph)+Bq*np.cos(ph)
    out=np.zeros((90,NN*NN),'f4'); out[:,z.ravel()]=(B@C.T).T; return out.reshape(90,NN,NN),z
def resid_cube(j,G,wv,keep=(),extra=None):
    v=visit(j); EP,fl=PS['EP'][v],PS['FL'][v]; D=loadlw(j).reshape(-1,NN,NN)
    if extra is not None: D+=extra
    r,S,pred,M=clean(j,G,EP,fl,D); f=fitflux(j,r,pred,G,EP,fl); f={a:(f[a] if a in BRM else fl[a]) for a in SMO}
    for a in keep: f[a]=0
    D-=moons(j,G,EP,f); mm=moons(j,G,EP,f).max(0)
    if wv is not None: Wv,z=waves(j,G,EP,wv); D-=Wv
    S=med0(D); pred=np.sqrt(np.clip(S,5,None)/GL+RL**2); r=D-S; Sf=np.nan_to_num(S); gy,gx=np.gradient(Sf); co=G[3].reshape(-1,2); co=co-co.mean(0); r-=(co[:,0,None,None]*gx+co[:,1,None,None]*gy); q=r.reshape(10,9,NN,NN)
    for k in range(9): m=med0(np.ascontiguousarray(q[:,k])); q[:,k]-=np.nan_to_num(m)
    # leftover pointing drift per group, from the ring gradients
    Y,X=np.mgrid[C0Y:C0Y+NN,C0X:C0X+NN]; a,l=pix2orb(G[1],G[4],G[5],X.astype('f8'),Y.astype('f8')); zz=(a>40000)&(a<54000)&np.isfinite(S); A=np.stack([gx[zz],gy[zz],Sf[zz]/np.median(Sf[zz]),np.ones(zz.sum())],1); w=1/pred[zz]
    for k in range(90): y=np.nan_to_num(r[k][zz]); W_=w*(np.abs(y)*w<5); c=np.linalg.lstsq(A*W_[:,None],y*W_,rcond=None)[0]; r[k]-=np.where(a<60000,c[0]*gx+c[1]*gy+c[2]*Sf/np.median(Sf[zz]),0)
    e=np.sqrt(pred**2+(0.05*mm)**2+(0.004*Sf)**2); ok=np.isfinite(r)&(np.abs(r)<5*e); bgz=S<200; m0=np.array([np.median(r[k][ok[k]&bgz]) for k in range(90)]); r-=np.where(a<56000,0,1)[None]*m0[:,None,None]; return r,ok,e,S
def mf(r,ok,e,EP):
    w=np.where(ok,1/e**2,0).astype('f4'); z=np.where(ok,r*w,0).astype('f4'); p=stamp(EP,0,0,4).astype('f4'); A=np.empty_like(z); B=np.empty_like(z); K1=p[None,::-1,::-1]; K2=(p*p)[None,::-1,::-1]; A=fftconvolve(z,K1,mode='same',axes=(1,2)); B=fftconvolve(w,K2,mode='same',axes=(1,2)); return A.astype('f4'),np.maximum(B,0).astype('f4')
AA=np.concatenate([np.arange(27000,60000,125.),np.arange(60000,110001,250.)]); DL=0.5
def run(v,wv,tag,keep=(),inj=None,js=None,AA=AA,verbose=True):
    js=js or (list(range(1,11)) if v==1 else list(range(11,17))); nL=int(360/DL); N=np.zeros((len(AA),nL)); D=N.copy(); nl=360; lg=np.arange(nl)*2*np.pi/nl; t=time.time(); nn=np.degrees(meanmotion(AA))*86400
    for j in js:
        G=setlw(j); m,o,T,co,cam,cen=G; EP=PS['EP'][v]; r,ok,e,S=resid_cube(j,G,wv,keep,None if inj is None else inj(j,G,EP)); A,B=mf(r,ok,e,EP); del r,ok; tg=(o.emit(T)-F0[v]['epoch']).ravel(); PX=np.zeros((len(AA),nl),'f4');PY=PX.copy()
        for ia,a in enumerate(AA): x,y=cam.sky2pix(*o.proj(circ(a,lg)),*cen); PX[ia]=x-C0X; PY[ia]=y-C0Y
        nph=(np.outer(tg,nn)/(360/nl)); cc=co.reshape(-1,2); Nj=np.zeros_like(N); Dj=np.zeros_like(N); mfsum(A,B,np.broadcast_to(PX,(90,)+PX.shape),np.broadcast_to(PY,(90,)+PY.shape),0.,DL/(360/nl),nph,cc,Nj,Dj); N+=Nj; D+=Dj
        if verbose: print(j,'%.0f s'%(time.time()-t),flush=True)
    np.savez(W+'data/map_%s_v%d.npz'%(tag,v),N=N,D=D,AA=AA,DL=DL); return N,D
