"""full SW frame, one visit: moving light of the five large moons and the sky, static remainder per exposure; 3-group sums; result residual cubes"""
import sys,os,time,pickle,numpy as np,numba as nb
sys.path.insert(0,os.path.expanduser('work/code')); from epsf import *; from major import mv
from scipy.ndimage import gaussian_filter
BIG=dict(Miranda=705,Ariel=701,Umbriel=702,Titania=703,Oberon=704); RM=dict(Miranda=16.,Ariel=24.,Umbriel=20.,Titania=26.,Oberon=26.)
@nb.njit(parallel=True,cache=True)
def hpf(r,w,ex,ker,w1):
    """separable weighted gaussian high-pass; zeros invalid; w weights per exposure"""
    Q,n,_=r.shape; h=len(ker)//2
    for q in nb.prange(Q):
        e=ex[q]; f=r[q]; a=np.zeros((n,n),np.float32); b=np.zeros((n,n),np.float32); gw=np.zeros(n+2*h,np.float32); gf=np.zeros(n+2*h,np.float32)
        for y in range(n):
            for x in range(n):
                if f[y,x]!=0: gw[x+h]=w[e,y,x]; gf[x+h]=w[e,y,x]*f[y,x]
                else: gw[x+h]=0; gf[x+h]=0
            for x in range(n):
                s=np.float32(0); t=np.float32(0)
                for k in range(2*h+1): s+=ker[k]*gf[x+k]; t+=ker[k]*gw[x+k]
                a[y,x]=s; b[y,x]=t
        s1=np.zeros(n,np.float32); t1=np.zeros(n,np.float32)
        for y in range(n):
            s1[:]=0; t1[:]=0
            for k in range(max(0,y-h),min(n,y+h+1)):
                g=ker[k-y+h]
                for x in range(n): s1[x]+=g*a[k,x]; t1[x]+=g*b[k,x]
            for x in range(n):
                if f[y,x]!=0 and t1[x]>0: f[y,x]-=s1[x]/t1[x]
@nb.njit(parallel=True,cache=True)
def accf(r,w,ex,xm,ym,gx0,gy0,ng,ov,clip,bx,by,br,own,nthr):
    Q,n,_=r.shape; num=np.zeros((nthr,ng,ng),np.float32); den=np.zeros((nthr,ng,ng),np.float32); nbk=bx.shape[0]
    for th in nb.prange(nthr):
        for q in range(th,Q,nthr):
            e=ex[q]
            for y in range(n):
                j=int(np.floor((y-ym[q]-gy0)*ov+0.5))
                if j<0 or j>=ng: continue
                # columns blocked by other moons
                for x in range(n):
                    z=r[q,y,x]
                    if z==0: continue
                    ww=w[e,y,x]
                    if ww<=0 or z*z*ww>clip*clip: continue
                    near=False
                    for b in range(nbk):
                        if b!=own:
                            dy=y-by[b,q]
                            if dy*dy<br[b]*br[b] and (x-bx[b,q])**2+dy*dy<br[b]*br[b]: near=True
                    if near: continue
                    i=int(np.floor((x-xm[q]-gx0)*ov+0.5))
                    if i<0 or i>=ng: continue
                    num[th,j,i]+=z*ww; den[th,j,i]+=ww
    return num,den
@nb.njit(parallel=True,cache=True)
def subm(r,M,xm,ym,gx0,gy0,ov):
    Q,n,_=r.shape; ng=M.shape[0]
    for q in nb.prange(Q):
        for y in range(n):
            v=(y-ym[q]-gy0)*ov; j=int(np.floor(v)); fy=np.float32(v-j)
            if j<0 or j>=ng-1: continue
            for x in range(n):
                if r[q,y,x]==0: continue
                u=(x-xm[q]-gx0)*ov; i=int(np.floor(u)); fx=np.float32(u-i)
                if i<0 or i>=ng-1: continue
                r[q,y,x]-=(1-fy)*((1-fx)*M[j,i]+fx*M[j,i+1])+fy*((1-fx)*M[j+1,i]+fx*M[j+1,i+1])
@nb.njit(parallel=True,cache=True)
def statmean(r,w,ex,E,clip):
    Q,n,_=r.shape; S=np.zeros((E,n,n),np.float32)
    for e in nb.prange(E):
        a=np.zeros((n,n),np.float32); b=np.zeros((n,n),np.float32)
        for q in range(Q):
            if ex[q]!=e: continue
            for y in range(n):
                for x in range(n):
                    z=r[q,y,x]
                    if z!=0 and z*z*w[e,y,x]<clip*clip: a[y,x]+=z; b[y,x]+=1
        for y in range(n):
            for x in range(n):
                if b[y,x]>6: S[e,y,x]=a[y,x]/b[y,x]
        for q in range(Q):
            if ex[q]!=e: continue
            for y in range(n):
                for x in range(n):
                    if r[q,y,x]!=0: r[q,y,x]-=S[e,y,x]
    return S
def trk(js,ch='sw'):
    F=fits(ch); T0=None; tr={k:([],[]) for k in list(BIG)+['sky']}; ex=[]; tt=[]
    for g,j in enumerate(js):
        q,m,o,cam,T,co=setup('sw',j,F); T=T.reshape(-1,3).mean(1) if False else T.reshape(10,3,3).mean(2).ravel(); d=co.reshape(10,3,3,2).mean(2).reshape(-1,2); cen=q['cen'][j]; ex+=[g]*len(T); tt.append(T)
        for k,n in BIG.items(): xi,eta=o.proj(mv(n,o.emit(T))); x,y=cam.sky2pix(xi,eta,*cen); tr[k][0].append(x-d[:,0]); tr[k][1].append(y-d[:,1])
        rh=[]
        for t in T: p=o.p+o.v*(t-o.t0)*86400; v=uranus(tdb(t)-o.lt/86400)-p; rh.append(v/np.linalg.norm(v))
        rh=np.array(rh)
        if T0 is None: T0=rh[0]
        d0=T0[None]-rh; x,y=cam.sky2pix(d0@o.P*ARC,d0@o.Q*ARC,*cen); tr['sky'][0].append(x-d[:,0]); tr['sky'][1].append(y-d[:,1])
    return {k:(np.concatenate(a),np.concatenate(b)) for k,(a,b) in tr.items()},np.array(ex),np.concatenate(tt)
def solve(js,niter=2,sig=6.0,ov=2):
    t0=time.time(); tr,ex,tt=trk(js); E=len(js); S0=np.array([np.load(H+'o3/sw_%02d_S.npy'%j) for j in js]); n=S0.shape[1]; w=np.where(np.isfinite(S0),1/(3*np.clip(S0,8,None)/2.05+7.95**2),0).astype('f4'); del S0
    r=np.empty((30*E,n,n),'f4')
    for g,j in enumerate(js): r[g*30:(g+1)*30]=np.load(H+'o3/sw_%02d.npy'%j)
    print('loaded %.0f s'%(time.time()-t0),flush=True); Y,X=np.mgrid[:n,:n].astype('f4')
    names=list(BIG); bx=np.array([tr[k][0] for k in names]); by=np.array([tr[k][1] for k in names])
    for q in range(len(r)):
        for b,k in enumerate(names):
            R=RM[k]; x,y=bx[b,q],by[b,q]
            if -R<x<n+R and -R<y<n+R:
                s=(slice(max(0,int(y-R)),max(0,int(y+R+2))),slice(max(0,int(x-R)),max(0,int(x+R+2)))); c=r[q][s]; c[(X[s]-x)**2+(Y[s]-y)**2<R*R]=0
    # strong isolated spikes out before smoothing (not near the moons)
    h=int(2.5*sig); ker=np.exp(-np.arange(-h,h+1)**2/(2*sig**2)).astype('f4'); hpf(r,w,ex,ker,0); print('high-pass %.0f s'%(time.time()-t0),flush=True)
    br=np.array([70.,90.,70.,80.,80.]); M={}
    S=statmean(r,w,ex,E,5.0)
    for it in range(niter):
        for k in names+['sky']:
            x,y=tr[k]; 
            if k not in M: gx0=np.floor(-x.max())-2; gy0=np.floor(-y.max())-2; ng=int(max(n+np.ptp(x),n+np.ptp(y))+6)*ov; M[k]=[np.zeros((ng,ng),'f4'),gx0,gy0]
            A,gx0,gy0=M[k]; num,den=accf(r,w,ex,x,y,gx0,gy0,A.shape[0],ov,30. if it==0 else 12.,bx,by,br,names.index(k) if k in names else -1,4); num,den=num.sum(0),den.sum(0); s=0.6; d2=gaussian_filter(den,s); dM=np.where(d2>1e-4,gaussian_filter(num,s)/np.maximum(d2,1e-9),0).astype('f4'); A+=dM; subm(r,dM,x,y,gx0,gy0,ov); 
            if it==niter-1: M[k].append(d2.astype('f4'))
        dS=statmean(r,w,ex,E,4.5); S+=dS; z=r[::7,::9,::9]; print('iter',it,'residual/noise %.4f'%(1.4826*np.median(np.abs((z*np.sqrt(w[ex[::7]][:,::9,::9]))[z!=0]))),'%.0f s'%(time.time()-t0),flush=True)
    return r,w,ex,tr,tt,M,S
if __name__=='__main__':
    v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); t0=time.time(); r,w,ex,tr,tt,M,S=solve(js); os.makedirs(H+'oc',exist_ok=True)
    for g,j in enumerate(js): np.save(H+'oc/sw_%02d.npy'%j,r[g*30:(g+1)*30].astype('f2'))
    np.save(H+'oc/w_v%d.npy'%v,w); pickle.dump(dict(tr=tr,ex=ex,tt=tt,M=M),open(O+'outer_v%d.pkl'%v,'wb')); print('saved %.0f s'%(time.time()-t0))
