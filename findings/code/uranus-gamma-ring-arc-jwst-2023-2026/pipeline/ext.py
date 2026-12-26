"""ring-space normal matrices of the other-date exposures, all ten rings, one file per exposure (time axis kept)"""
import sys,time; sys.path.insert(0,'work/wI'); import projg; from projg import *
projg.KEEP=list(range(10)); X='work/xP/'; idx=np.arange(KT)
def go(i,amin=41000.):
    t0=time.time(); st=setof(i); s=Exg(i,PC[i],amin=amin,amax=52900.); B=projg.ringB7(s); w=s.w; BW=B*w[:,None]; QW=s.Q*w[:,None]; Nn=(QW.T@s.Q).astype('f8'); Ni=np.linalg.inv(Nn+np.diag(1e-7*np.diag(Nn))); Gn=(BW.T@s.Q).astype('f8'); G=BW.T@B-(Gn@Ni@Gn.T).astype('f4'); bn=(s.Z@QW).astype('f8'); b=s.Z@BW-bn@Ni@Gn.T; c2=float((s.Z**2@w).sum()-np.einsum('ij,jk,ik',bn,Ni,bn)); full=[]; nn=[]; sb=[]
    for Y in spec(s): D=s.U@np.asarray(Y.todense(),'f4'); full.append(D); q=(D@QW).astype('f8'); nn.append(q); sb.append(D@BW-q@Ni@Gn.T)
    SS=np.array([[float((full[a]*full[d]@w).sum()-np.einsum('ij,jk,ik',nn[a],Ni,nn[d])) for d in range(6)] for a in range(6)]); SD=np.array([float((full[a]*s.Z@w).sum()-np.einsum('ij,jk,ik',nn[a],Ni,bn)) for a in range(6)])
    np.savez(X+'e_%02d.npz'%i,G=G.astype('f4'),b=b,U=s.U,tg=s.te-s.ep,c2=c2,dof=(len(s.te)-1)*len(w),sb=np.array(sb).astype('f4'),SS=SS,SD=SD); print(i,st,len(w),'chi2/dof %.3f'%(c2/((len(s.te)-1)*len(w))),'%.0f s'%(time.time()-t0),flush=True)
for i in [int(a) for a in sys.argv[1:]]: go(i)
