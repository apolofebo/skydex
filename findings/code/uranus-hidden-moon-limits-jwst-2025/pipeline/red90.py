"""ring zone at full time resolution (90 group differences per exposure): pixels, weights and projections on [ring] x [Fourier m] x PSF"""
import sys,os,time,pickle,numpy as np
sys.path.insert(0,os.path.expanduser('work/code')); os.environ.setdefault('MF','120'); from ringfit import *; import ringfit
MF=int(os.environ['MF']); WD=os.path.expanduser('work/wD/'); AMIN,AMAX=39600.,55800.
def cut(j,fx,dc,inject=None,c0=640,c1=1400):
    EP=np.load(O+'epsf_sw2_v%d.npy'%visit(j)); d=load('sw',j,c0,c1); ni,nk,n,_=d.shape; D=d.reshape(ni*nk,n,n)
    if inject is not None: D+=inject(j,D.shape)
    D-=smallmodel(D.shape,j,EP,fx); D-=bigmodel(D.shape,j,dc); s=slice(1020-640-175,1020-640+176); D=D[:,s,s].reshape(ni,nk,351,351).copy(); S=med0(D.reshape(-1,351,351)); pred=np.sqrt(np.clip(S,5,None)/2.05+7.95**2)
    for k in range(nk): m=med0(np.ascontiguousarray(D[:,k])); D[:,k]-=m[None]-S[None]
    r=D-S[None,None]; r[~(np.abs(r)<6*pred+0.08*np.abs(S))]=np.nan; return r.reshape(ni*nk,351,351),S.astype('f4'),pred.astype('f4')
def nuis(S,a,l,z):
    Sf=np.where(np.isfinite(S),S,np.nanmedian(S)); gy,gx=np.gradient(Sf); x=(a[z]-47000)/7000; c,s=np.cos(l[z]),np.sin(l[z]); u=Sf[z]/np.median(Sf[z]); sc=lambda q:q/np.std(q)
    return np.stack([np.ones(z.sum()),u,sc(gx[z]),sc(gy[z]),x,x**2,c,s,x*c,x*s,c*c-s*s,2*c*s],1)
def ringbasis(E,z):
    """B (pixels in z) x (10 rings x (1,cos m,sin m)); unit DN per degree"""
    Hm=harm(E['lam'],MF); keep=z[E['z']]; return np.concatenate([(E['P'][r]@Hm)[keep].astype('f4') for r in RN],1)*(360/len(E['lam']))
def zone(E,S): return E['z']&np.isfinite(S)&(S<9000)
if __name__=='__main__':
    fx=pickle.load(open(O+'flux_p4.pkl','rb'))
    for j in [int(a) for a in sys.argv[1:]]:
        t=time.time(); dc=pickle.load(open(O+'decomp_v%d.pkl'%visit(j),'rb')); r,S,p=cut(j,fx,dc); del dc; E=setupexp(j,nl=1440,amin=AMIN,amax=AMAX); z=zone(E,S)
        Y=r[:,z]; ok=np.isfinite(Y); mu=np.nanmean(Y,0); Z=np.where(ok,Y-mu,0).astype('f4'); w=1/(p[z].astype('f8')**2+(0.004*S[z])**2); w[ok.sum(0)<70]=0; w=w.astype('f4')
        B=ringbasis(E,z); Q=nuis(S,E['a'],E['l'],z).astype('f4'); BW=B*w[:,None]; G=BW.T@B; Gn=BW.T@Q; Nn=((Q*w[:,None]).T@Q).astype('f8'); b=Z@BW; bn=Z@(Q*w[:,None]); c2=((Z**2)*w).sum(1); tg=(E['o'].emit(E['T'])-E['q']['epoch']).ravel()
        np.savez(WD+'r%02d.npz'%j,Z=Z,w=w,z=z,S=S,p=p,G=G,Gn=Gn,Nn=Nn,b=b,bn=bn,c2=c2,tg=tg,nb=(~ok).mean()); print(j,'pix',z.sum(),'bad %.4f'%(~ok).mean(),'chi2/dof %.3f'%(c2.sum()/(89*(w>0).sum())),'%.0f s'%(time.time()-t),flush=True)
