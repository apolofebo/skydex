"""long-wave ring reduction: per-integration images (moons removed, cosmic rays clipped) -> weighted projections on ring x Fourier term x LW PSF; same layout as ringred.py so that the same wave code can read it"""
import sys; sys.path.insert(0,'work/wB/code'); from lwpsf import *
from ringfit import RP,RN,ringpix,harm; from outer3 import pix2orb; from scipy import sparse
MF=int(os.environ.get('MF','100')); PS=pickle.load(open(W+'data/lwpsf.pkl','rb'))
def pmat(nme,EP,G,jd,lam,pix,h=18):
    m,o,T,co,cam,cen=G; x,y=ringpix(nme,lam,o,cam,cen,jd); g=np.arange(-h,h+1); ix=np.rint(x).astype(int); iy=np.rint(y).astype(int); X,Y=np.meshgrid(g,g); fx=x-ix; fy=y-iy
    P=map_coordinates(EP,[((Y.ravel()[None]-fy[:,None])*OV+HP*OV).ravel(),((X.ravel()[None]-fx[:,None])*OV+HP*OV).ravel()],order=1,mode='constant').reshape(len(lam),-1); px=ix[:,None]+X.ravel()[None]-C0X; py=iy[:,None]+Y.ravel()[None]-C0Y; ok=(px>=0)&(px<NN)&(py>=0)&(py<NN); k=pix[np.where(ok,py*NN+px,0)]; ok&=k>=0; L=np.broadcast_to(np.arange(len(lam))[:,None],P.shape); return sparse.csr_matrix((P[ok],(k[ok],L[ok])),shape=(pix.max()+1,len(lam)))
def exposure(j):
    G=setlw(j); v=visit(j); EP,fl=PS['EP'][v],PS['FL'][v]; D=loadlw(j).reshape(-1,NN,NN); r,S,pred,M=clean(j,G,EP,fl,D); f=fitflux(j,r,pred,G,EP,fl); f={a:(f[a] if a in BRM else fl[a]) for a in SMO}; M=moons(j,G,EP,f); D-=M; S=med0(D); q=D.reshape(10,9,NN,NN)
    for k in range(9): m=med0(np.ascontiguousarray(q[:,k])); q[:,k]-=m[None]-S[None]
    r=q-S[None,None]; bad=~(np.abs(r)<6*pred+0.08*np.abs(S)); r[bad]=np.nan; c=(~bad).sum(1); y=np.nansum(r,1)/np.maximum(c,1); y[c<3]=np.nan; return G,EP,y,S,pred,f
def setup_ring(j,G,EP,nl=1080,amin=38000.,amax=56000.):
    m,o,T,co,cam,cen=G; jd=o.emit(o.t0); Y,X=np.mgrid[C0Y:C0Y+NN,C0X:C0X+NN].astype('f8'); a,l=pix2orb(o,cam,cen,X,Y); z=(a>amin)&(a<amax); pix=np.full(NN*NN,-1); pix[np.flatnonzero(z)]=np.arange(z.sum()); lam=(np.arange(nl)+.5)*2*np.pi/nl; Hm=harm(lam,MF); B=np.concatenate([pmat(r,EP,G,jd,lam,pix)@Hm for r in RN],1)/nl*360; return z,a,l,B,jd
def nuis(S,a,l,z):
    Sf=np.nan_to_num(S); gy,gx=np.gradient(Sf); x=(a[z]-47000)/9000; c,s=np.cos(l[z]),np.sin(l[z]); u=Sf[z]/np.median(Sf[z]); sc=lambda q:q/np.std(q); return np.stack([np.ones(z.sum()),u,sc(gx[z]),sc(gy[z]),x,x**2,c,s,x*c,x*s,c*c-s*s,2*c*s],1)
if __name__=='__main__':
    os.makedirs(W+'data/red',exist_ok=True)
    for j in [int(a) for a in sys.argv[1:]]:
        t=time.time(); G,EP,y,S,p,f=exposure(j); z0,a,l,B,jd=setup_ring(j,G,EP); z=z0&np.isfinite(S)&(S<9000); Y=y[:,z].astype('f8'); ok=np.isfinite(Y); mu=np.nanmean(Y,0); Z=np.where(ok,Y-mu,0); w=9/(p[z].astype('f8')**2+(0.004*S[z])**2*9); w[ok.sum(0)<8]=0
        B=B[z[z0]]; Q=nuis(S,a,l,z); BW=B*w[:,None]; GG=BW.T@B; Gn=BW.T@Q; Nn=(Q*w[:,None]).T@Q; b=Z@BW; bn=Z@(Q*w[:,None]); c2=(Z**2*w).sum(1)
        x=(a[z]-47000)/9000; bg=np.stack([x**i*g for i in range(6) for g in [np.ones(z.sum())]+[h(k*l[z]) for k in range(1,7) for h in (np.cos,np.sin)]],1); sel=np.concatenate([np.r_[k*(2*MF+1):k*(2*MF+1)+7,k*(2*MF+1)+1+MF:k*(2*MF+1)+7+MF] for k in range(len(RN))]); A=np.concatenate([B[:,sel],bg],1); ws=1/(p[z]**2/90+(0.01*S[z])**2); MM=(A*ws[:,None]).T@A; pr=np.r_[np.tile(np.r_[1e-6,np.full(12,1/60.**2)],len(RN)),np.zeros(bg.shape[1])]; MM[np.diag_indices(len(MM))]+=pr+1e-9*np.diag(MM); cs=np.linalg.solve(MM,(A*ws[:,None]).T@S[z]); res=S[z]-A@cs; st=np.zeros(B.shape[1]); st[sel]=cs[:len(sel)]
        q=F0[visit(j)]; tg=G[1].emit(G[2])-q['epoch']; np.savez(W+'data/red/red_%02d.npz'%j,G=GG.astype('f4'),Gn=Gn,Nn=Nn,b=b,bn=bn,c2=c2,static=st,tg=tg,npix=(w>0).sum(),jd=jd); np.savez(W+'data/red/img_%02d.npz'%j,y=y,S=S,pred=p,a=a.astype('f4'),l=l.astype('f4'))
        print(j,'pixels',(w>0).sum(),'bad %.4f'%(~ok).mean(),'static mad/S %.4f'%(1.4826*np.median(np.abs(res/S[z]))),'chi2/dof before %.2f'%(c2.sum()/(9*(w>0).sum())),'ring light DN/deg '+' '.join('%s %.0f'%(r,st[k*(2*MF+1)]) for k,r in enumerate(RN)),'U28 %.1f'%f['U28'],'%.0f s'%(time.time()-t),flush=True)
