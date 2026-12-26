"""reduce the per-integration ring images to weighted projections on [ring r] x [Fourier term m] x PSF; everything later (waves, clumps) is linear algebra on these"""
import sys,os,time,pickle,numpy as np
sys.path.insert(0,os.path.expanduser('work/code')); from ringfit import *
MF=int(os.environ.get('MF','100'))
def nuis(S,a,l,z):
    Sf=np.where(np.isfinite(S),S,np.nanmedian(S)); gy,gx=np.gradient(Sf); x=(a[z]-47000)/7000; c,s=np.cos(l[z]),np.sin(l[z]); u=Sf[z]/np.median(Sf[z]); sc=lambda q:q/np.std(q)
    L=[np.ones(z.sum()),u,sc(gx[z]),sc(gy[z]),x,x**2,c,s,x*c,x*s,c*c-s*s,2*c*s]; return np.stack(L,1),gx,gy
def basis(E): 
    Hm=harm(E['lam'],MF); return np.concatenate([E['P'][r]@Hm for r in RN],1)/len(E['lam'])*360   # unit: per degree of longitude
def model_images(E,coef,B=None):
    """coef (...,K) -> images on the 351x351 cut"""
    B=basis(E) if B is None else B; out=np.zeros((len(coef),351*351),'f4'); out[:,E['z'].ravel()]=(B@coef.T).T; return out.reshape(-1,351,351)
if __name__=='__main__':
    for j in [int(a) for a in sys.argv[1:]]:
        t=time.time(); E=setupexp(j); d=np.load(H+'ring/%02d.npz'%j); y,S,p=d['y'],d['S'],d['pred']; z=E['z']&np.isfinite(S)&(S<8000)
        Y=y[:,z].astype('f8'); ok=np.isfinite(Y); mu=np.nanmean(Y,0); Z=np.where(ok,Y-mu,0); w=9/(p[z].astype('f8')**2+(0.004*S[z])**2*9); w[ok.sum(0)<8]=0
        B=basis(E); keep=z[E['z']]; B=B[keep]; Q,gx,gy=nuis(S,E['a'],E['l'],z)
        BW=B*w[:,None]; G=BW.T@B; Gn=BW.T@Q; Nn=(Q*w[:,None]).T@Q; b=Z@BW; bn=Z@(Q*w[:,None]); c2=(Z**2*w).sum(1)
        # static ring light: ring terms m<=12 plus a smooth background (radial x azimuth polynomials)
        x=(E['a'][z]-47000)/7000; bg=np.stack([x**i*f for i in range(6) for f in [np.ones(z.sum())]+[g(k*E['l'][z]) for k in range(1,7) for g in (np.cos,np.sin)]],1); sel=np.concatenate([np.r_[k*(2*MF+1):k*(2*MF+1)+13,k*(2*MF+1)+1+MF:k*(2*MF+1)+13+MF] for k in range(len(RN))]); A=np.concatenate([B[:,sel],bg],1); ws=1/(p[z]**2/90+(0.01*S[z])**2); M=(A*ws[:,None]).T@A; M[np.diag_indices(len(M))]*=1+1e-6; cs=np.linalg.solve(M,(A*ws[:,None]).T@S[z]); res=S[z]-A@cs; st=np.zeros(B.shape[1]); st[sel]=cs[:len(sel)]
        tg=(E['o'].emit(E['T'])-E['q']['epoch'])     # days from the epoch of the visit, all group differences
        np.savez(H+'ring/red_%02d.npz'%j,G=G.astype('f4'),Gn=Gn,Nn=Nn,b=b,bn=bn,c2=c2,static=st,tg=tg,npix=(w>0).sum(),rms=1.4826*np.median(np.abs(res/S[z])),jd=E['jd'])
        print(j,'pixels',(w>0).sum(),'bad %.4f'%(~ok).mean(),'static fit mad/S %.4f S med %.0f p95 %.0f'%(1.4826*np.median(np.abs(res/S[z])),np.median(S[z]),np.percentile(S[z],95)),'chi2/dof before %.2f'%(c2.sum()/(9*(w>0).sum())),'ring light (DN/deg) '+' '.join('%s %.0f'%(r,st[k*(2*MF+1)]) for k,r in enumerate(RN)),'%.0f s'%(time.time()-t),flush=True)
