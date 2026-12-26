"""own extraction: ring light of 5 rings on cubic B-spline nodes in each ring's own co-moving frame, one map per exposure
usage ext.py tag dn(deg/day offset of the frame rate) ids..."""
import sys,os,json,pickle,time,numpy as np,numba as nb
sys.path.insert(0,'work/code'); sys.path.insert(0,'work/wI')
from geom import *
from epsf import fits as sfits,setup
from outer3 import pix2orb
nb.set_num_threads(1)
OUT='work/xR1/'; NN=180; R=dict(beta=45661.,eta=47176.,gamma=47626.,delta=48300.,eps=51149.); D2=86400*180/np.pi
RT={k:float(meanmotion(a)*D2) for k,a in R.items()}; RT.update(eta=1163.8,gamma=1147.33,delta=1123.4)
EP={1:2460708.568074,2:2460955.765057,3:2461321.6055}
EECC=0.00794
def epsr(l,jd,w0): return R['eps']*(1-EECC**2)/(1+EECC*np.cos(l-np.radians(w0+1.36325*(jd-EP[1]))))
@nb.njit(cache=True,fastmath=True)
def add(A,x,y,node,wt,zi,P,h,f):
    """A (px,nodes)+= stamps; x,y (M); node (M) first node, wt (M,4)"""
    ny,nx=zi.shape; c=(P.shape[0]-1)//2; no=A.shape[1]
    for i in range(len(x)):
        ix=int(np.rint(x[i])); iy=int(np.rint(y[i]))
        for yy in range(max(0,iy-h),min(ny,iy+h+1)):
            v=(yy-y[i])*4+c; b=int(v); q=v-b
            if b<0 or b>=2*c: continue
            for xx in range(max(0,ix-h),min(nx,ix+h+1)):
                k=zi[yy,xx]
                if k<0: continue
                u=(xx-x[i])*4+c; a=int(u); p=u-a
                if a<0 or a>=2*c: continue
                s=((1-q)*((1-p)*P[b,a]+p*P[b,a+1])+q*((1-p)*P[b+1,a]+p*P[b+1,a+1]))*f
                for j in range(4): A[k,node[i,j]]+=s*wt[i,j]
def spl(th):
    u=(np.degrees(th)%360)/(360/NN); i=np.floor(u).astype(int); t=u-i; w=np.stack([(1-t)**3,3*t**3-6*t**2+4,-3*t**3+3*t**2+3*t+1,t**3],1)/6; return np.stack([(i+k-1)%NN for k in range(4)],1),w
class SW:
    def __init__(s,j):
        F=sfits('sw'); s.q,m,s.o,s.cam,T,co=setup('sw',j,F); z=np.load('work/data/ring/%02d.npz'%j); s.y=z['y']; s.S=z['S'].astype('f8'); s.c=z['c']; s.cen=s.q['cen'][j]; v=1 if j<11 else 2; s.ep=EP[v]
        s.te=s.o.emit(T); s.co=co; s.P=np.load('work/out/epsf_sw2_v%d.npy'%v).astype('f8'); Y,X=np.mgrid[845:1196,845:1196].astype(float); s.a,s.l=pix2orb(s.o,s.cam,s.cen,X,Y); s.var=np.clip(s.S,0,None)/2.05/9+7.95**2/81; s.ok=(s.c==9).all(0)&np.isfinite(s.y).all(0)
    def pix(s,r,f,k):
        x,y=s.cam.sky2pix(*s.o.proj(r),*s.cen); return x-s.co[f,k,0]-845,y-s.co[f,k,1]-845
class F1:
    def __init__(s,i,nbk=4):
        from g2 import Geo,loadexp
        m,D=loadexp(i); p=pickle.load(open('work/wI/red/parc_%d.pkl'%(1 if i<5 else 2),'rb')); s.G=Geo(m); s.G.par=np.array(p[i],float); s.ep=EP[3]; t=s.G.te(); n=len(t)//nbk; s.te=t[:n*nbk].reshape(n,nbk); D=D.astype('f8'); s.S=np.median(D,0); s.P=np.load('work/wI/red/epsf140.npy').astype('f8')
        Y,X=np.mgrid[:D.shape[1],:D.shape[2]].astype(float); s.a,s.l=s.G.pix2orb(X,Y); last=np.load('work/wI/red/last%02d.npy'%i); y=D[:n*nbk].reshape(n,nbk,*D.shape[1:]).mean(1); r=y-y.mean(0); out=(s.a>57000)&(last<50000); M=np.where(out,r,np.nan)
        import warnings; warnings.simplefilter('ignore')
        for ax,nn in ((2,out.sum(1)),(1,out.sum(0))):
            g=np.where(nn>25,np.nanmedian(M,ax),np.nanmedian(M.reshape(n,-1),1)[:,None]); g=np.expand_dims(g,ax); r=r-g; M=M-g
        s.y=r; h=1.4826*np.median(np.abs(r),0); s.ok=(last<55000); s.var=np.clip(s.S,0,None)/2./nbk+np.median(h[out])**2; s.noi=(np.median(h[out]),)
        bad=(h>3*np.sqrt(s.var)+.1*s.S); s.ok&=~bad
    def pix(s,r,f,k): return s.G.pix(r)
def rad(name,l,jd,w0): return epsr(l,jd,w0) if name=='eps' else np.full_like(l,R[name])
def build(E,w0,dn=0.,rot=None,amin=44300.,amax=53000.,rings=('beta','eta','gamma','delta','eps')):
    z=(E.a>amin)&(E.a<amax)&E.ok; zi=np.full(z.shape,-1); zi[z]=np.arange(z.sum()); nf,nk=E.te.shape; no=NN*len(rings); th=np.radians(np.arange(0,360,.25)+.125); nd,wt=spl(th); w=1/(E.var[z]+(np.where(E.a[z]>49700,.012,.004)*E.S[z])**2); Sg=np.where(np.isfinite(E.S),E.S,np.nanmedian(E.S[z])); gy,gx=np.gradient(Sg); x=(E.a[z]-48000)/4000; c,q=np.cos(E.l[z]),np.sin(E.l[z]); sc=lambda v:v/np.std(v)
    Q0=np.stack([np.ones(z.sum()),sc(gx[z]),sc(gy[z]),sc(Sg[z]),x,c,q,x*c,x*q],1); nq=Q0.shape[1]+1
    Ab=np.zeros((z.sum(),no)); H=np.zeros((no,no)); L=[]; bs=np.zeros(no); yb=E.y[:,z].astype('f8'); yb=yb-yb.mean(0)
    Hq=np.zeros((nf*nq,nf*nq)); Hx=np.zeros((no,nf*nq)); bq=np.zeros(nf*nq); Qs=[]
    for f in range(nf):
        A=np.zeros((z.sum(),no)); cd=np.zeros((z.sum(),4))
        for k in range(nk):
            t=E.te[f,k]
            for i,nme in enumerate(rings):
                l=th+np.radians((RT[nme]+dn)*(t-E.ep)); rr=rad(nme,l,t,w0); X,Y=E.pix(rr*(E1[:,None]*np.cos(l)+E2[:,None]*np.sin(l)),f,k); add(A,X,Y,nd+i*NN,wt,zi,E.P,10,.25/nk)
            l=np.radians(291.10+1074.5232*(np.array([t])-EP[2])); X,Y=E.pix(49752.*(E1[:,None]*np.cos(l)+E2[:,None]*np.sin(l)),f,k); add(cd,X,Y,np.array([[0,1,2,3]]),np.ones((1,4))/nk,zi,E.P,10,1.)
        Q=np.concatenate([Q0,cd[:,:1]],1); Ab+=A/nf; wA=A*w[:,None]; H+=A.T@wA; bs+=wA.T@yb[f]; s=slice(f*nq,(f+1)*nq); Hq[s,s]+=Q.T@(Q*w[:,None]); Hx[:,s]=wA.T@Q; bq[s]=(Q*w[:,None]).T@yb[f]; Qs.append(Q)
    H-=nf*Ab.T@(Ab*w[:,None])   # static light per pixel projected out
    for f in range(nf): Hx[:,f*nq:(f+1)*nq]-=(Ab*w[:,None]).T@Qs[f]
    for f in range(nf):
        for g in range(nf): Hq[f*nq:(f+1)*nq,g*nq:(g+1)*nq]-=Qs[f].T@(Qs[g]*w[:,None])/nf
    d=np.sqrt(np.maximum(np.diag(Hq),1e-12)); Hn=Hq/d/d[:,None]+1e-8*np.eye(len(d)); G=np.linalg.solve(Hn,(Hx/d).T).T/d; Hs=H-G@Hx.T; b=bs-G@bq
    # static ring light: mean image fitted with the same columns
    chi=(yb**2*w).sum()/((nf-1)*z.sum()); return Hs,b,chi,Ab,z,w
if __name__=='__main__':
    tag,dn=sys.argv[1],float(sys.argv[2])
    for a in sys.argv[3:]:
        t0=time.time(); j=int(a[1:]); E=SW(j) if a[0]=='v' else F1(j); 
        # orientation of the epsilon ring from the mean image
        th=np.radians(np.arange(0,360,2.)); from scipy.ndimage import map_coordinates; best=[]; S0=np.where(np.isfinite(E.S),E.S,0)
        for w0 in range(0,360,3):
            jd=E.te.mean(); X,Y=E.pix(rad('eps',th,jd,w0)*(E1[:,None]*np.cos(th)+E2[:,None]*np.sin(th)),0,0); best.append((np.sum(map_coordinates(S0,[Y,X],order=1)),w0))
        w0=304.; H,b,chi,Ab,z,w=build(E,w0,dn); 
        # brightness level of the rings
        Q=np.stack([np.ones(z.sum()),(E.a[z]-48000)/4000,np.cos(E.l[z]),np.sin(E.l[z])],1); B=np.concatenate([Ab.reshape(len(Ab),5,NN).sum(2),Q],1); lev=np.linalg.lstsq(B*np.sqrt(w)[:,None],(E.S[z])*np.sqrt(w),rcond=None)[0][:5]
        x=np.linalg.solve(H+np.eye(len(b))*1e-4*np.median(np.diag(H)),b); c2=(chi*(len(E.te)-1)*z.sum()-2*x@b+x@H@x)/((len(E.te)-1)*z.sum())
        np.savez(OUT+'n/%s_%s.npz'%(tag,a),H=H.astype('f4'),b=b,lev=lev,t=E.te.mean()-E.ep,te=E.te,chi=chi,c2=c2,dn=dn); print(a,'t %.4f'%(E.te.mean()-E.ep),'eps w0',w0,'px',z.sum(),'lev',lev.round(1),'chi2 %.2f -> %.2f'%(chi,c2),'rms/level',[round(float(np.std(x[i*NN:(i+1)*NN])/lev[i]),4) for i in range(5)],'%.0fs'%(time.time()-t0),flush=True)
