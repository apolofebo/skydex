""" point sources on the joint ring model of , with own angular speed, and the full source-by-source normal matrix"""
import sys,os,time; sys.path.insert(0,'work/wD'); from cfg import *; from scipy.linalg import cholesky,solve_triangular; import pickle
FD='work/wF/'; LM,SGM=modes(); NM=len(LM); CI,SI,MI,OMI=cidx(LM); MZ=MI==0
A0=47385.; RATE0=1156.2; LAM0={1:208.81,2:247.81}
def kep(a): return float(np.degrees(meanmotion(a))*86400)
class Exp:
    def __init__(s,j,light=False):
        s.j=j; s.v=visit(j); s.EP=np.load(O+'epsf_sw2_v%d.npy'%s.v); d0=np.load(WD+'r%02d.npz'%j); s.d={k:d0[k] for k in ('Z','w','z','S','tg')}; z=s.d['z']; s.z=z; s.w=s.d['w']; s.tg=s.d['tg']; s.E=setupexp(j,nl=1440,amin=AMIN,amax=AMAX); s.Q=nuis(s.d['S'],s.E['a'],s.E['l'],z).astype('f4'); s.npix=int(z.sum()); zi=np.full(351*351,-1); zi[np.flatnonzero(z)]=np.arange(z.sum()); s.zi=zi.reshape(351,351); s.Gm=setup('sw',j); s.QW=s.Q*s.w[:,None]
        if light: return
        s.B=fullbasis(s.E,z); s.BW=s.B*s.w[:,None]; del s.B; Nn=(s.QW.T@s.Q).astype('f8'); s.Ni=np.linalg.inv(Nn+np.diag(1e-7*np.diag(Nn))); s.Gn=s.BW.T@s.Q; s.bn=s.d['Z']@s.QW; s.ZW=s.d['Z']*s.w[None]; s.C,s.S=phases(s.tg,OMI)
    def path(s,a,l0,rate=None,el=None):
        """pixel path in the 351 cut; circular equatorial with own rate (deg/day), or full elements el=[a,lam,h,k,p,q] at the Kepler rate plus an offset of the rate"""
        q,m,o,cam,T,co=s.Gm; te=(o.emit(T.ravel())-q['epoch'])
        if el is None: r=circ(a,np.radians(l0+(kep(a) if rate is None else rate)*te))
        else: r=orbit(np.asarray(el,float),te*86400)
        xi,eta=o.proj(r); x,y=cam.sky2pix(xi,eta,*q['cen'][s.j]); return x-co[...,0].ravel()-845,y-co[...,1].ravel()-845
    def img(s,x,y,h=5,EP=None,only=None):
        EP=s.EP if EP is None else EP; g=np.arange(-h,h+1); R=[];C=[];V=[]
        for k in (range(len(x)) if only is None else only):
            ix,iy=int(np.rint(x[k])),int(np.rint(y[k])); st=stampP(EP,x[k]-ix,y[k]-iy,h); Y,X=np.meshgrid(iy+g,ix+g,indexing='ij'); ok=(X>=0)&(Y>=0)&(X<351)&(Y<351); c=np.where(ok,s.zi[np.clip(Y,0,350),np.clip(X,0,350)],-1); ok=c>=0; R.append(np.full(ok.sum(),k)); C.append(c[ok]); V.append(st[ok])
        return sparse.csr_matrix((np.concatenate(V).astype('f4'),(np.concatenate(R),np.concatenate(C))),shape=(90,s.npix))
    def project(s,imgs,sp=True,cross=True,BWt=None,Gnt=None):
        """QG (ns,2n), GX (ns,6), GG (ns,ns), GD (ns)"""
        ns=len(imgs); QG=np.zeros((ns,2*NM),'f4'); NN=np.zeros((ns,90,s.Q.shape[1])); BAR=np.zeros((ns,s.npix),'f4'); GD=np.zeros(ns)
        BW=s.BW if BWt is None else BWt; Gn=s.Gn if Gnt is None else Gnt
        for i,im in enumerate(imgs):
            bb=im@BW; bb=bb-bb.mean(0); nn=im@s.QW; nn=nn-nn.mean(0); NN[i]=nn; BAR[i]=np.asarray(im.mean(0)).ravel(); bb=bb-(nn@s.Ni@Gn.T); bc=bb[:,CI]; bz=np.where(MZ,0,bb[:,SI]); QG[i]=np.concatenate([(s.C*bc+s.S*bz).sum(0),(-s.S*bc+s.C*bz).sum(0)]); GD[i]=float(im.multiply(s.ZW).sum())-np.einsum('ij,jk,ik',nn,s.Ni,s.bn)
        nf=NN.reshape(ns,-1); nr=(NN@s.Ni).reshape(ns,-1)
        if cross:
            A=sparse.vstack([im.reshape((1,90*s.npix)) for im in imgs]).tocsr(); Aw=A.multiply(np.tile(np.sqrt(s.w),90)[None]).tocsr(); GG=np.asarray((Aw@Aw.T).todense(),'f8')-90*((BAR*s.w[None])@BAR.T).astype('f8')-nr@nf.T
        else: GG=np.array([float((im.multiply(im)@s.w).sum()) for im in imgs])-90*((BAR**2)@s.w).astype('f8')-(nr*nf).sum(1)
        GX=np.zeros((ns,6))
        if sp:
            for q,im in enumerate(specimgs(s.j,s.v,s.Gm,s.EP,s.zi,s.npix)):
                a=np.asarray(im.todense()); nn=im@s.QW; nn=nn-nn.mean(0); dw=(a-a.mean(0))*s.w; GX[:,q]=np.array([float(b.multiply(dw).sum()) for b in imgs])-nr@nn.ravel()
        return QG,GX,GG,GD
def normal(js,sub=None):
    """normal matrix and right-hand side of ring modes + 6 special terms"""
    n=NM; N=np.zeros((2*n+6,2*n+6),'f8'); h=np.zeros(2*n+6)
    for j in js:
        d=np.load(WD+'q%02d.npz'%j); G,b=d['G'],d['b']; C,S=phases(d['tg'],OMI); Gcc=G[np.ix_(CI,CI)]; Gcs=G[np.ix_(CI,SI)].copy(); Gss=G[np.ix_(SI,SI)].copy(); Gcs[:,MZ]=0; Gss[MZ]=0; Gss[:,MZ]=0; CC=C.T@C; CS=C.T@S; SS=S.T@S
        N[:n,:n]+=Gcc*CC+Gcs*CS+Gcs.T*CS.T+Gss*SS; N[:n,n:2*n]+=-Gcc*CS+Gcs*CC-Gcs.T*SS+Gss*CS.T; N[n:2*n,n:2*n]+=Gcc*SS-Gcs*CS.T-Gcs.T*CS+Gss*CC
        bc=b[:,CI]; bs=np.where(MZ,0,b[:,SI]); h[:n]+=(C*bc+S*bs).sum(0); h[n:2*n]+=(-S*bc+C*bs).sum(0); N[2*n:,:2*n]+=d['QS']; N[2*n:,2*n:]+=d['SS']; h[2*n:]+=d['SD']
    N[n:2*n,:n]=N[:n,n:2*n].T; N[:2*n,2*n:]=N[2*n:,:2*n].T; return N,h
def factor(N,scale=1.,inplace=True):
    P=np.concatenate([1/(SGM*scale)**2,1/(SGM*scale)**2,np.zeros(6)]); i=np.arange(len(P)); M=N if inplace else N.copy(); tr=np.trace(N)/len(P); M[i,i]+=P+1e-10*tr; return cholesky(M,lower=True,overwrite_a=True,check_finite=False)
def tsol(Lc,B): return solve_triangular(Lc,B,lower=True,check_finite=False)
JS={1:list(range(1,11)),2:list(range(11,17))}
