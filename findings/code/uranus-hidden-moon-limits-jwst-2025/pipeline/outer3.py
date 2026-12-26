"""outer region: matched-filter planes from the cleaned full frames and one co-moving stack per exposure (each pixel followed along the circular equatorial orbit through it)"""
import sys,os,time,pickle,numpy as np,numba as nb
sys.path.insert(0,os.path.expanduser('work/code')); from outer2 import *; from prep import stampP,kernel; from prep2 import hpk; from orbfit import orbit
nb.set_num_threads(int(os.environ.get('NUMBA_NUM_THREADS','1')))
RN1=7.95**2/2; GG=2.05; THR=1.0
@nb.njit(parallel=True,cache=True)
def cinv3(r,w0,S,g,rn,e,wt):
    """r (Q,n,n) sums of 3 group differences, 3 per integration; e = C^-1 r with missing entries dropped; wt = diagonal information sum per integration for a source present all the time /3"""
    Q,n,_=r.shape
    for y in nb.prange(n):
        for x in range(n):
            s=S[y,x]
            if not (s==s): 
                for q in range(Q): e[q,y,x]=0
                for i in range(Q//3): wt[i,y,x]=0
                continue
            v=3*max(s,8.)/g+2*rn; c=-rn; d=v*v-c*c; d3=v*(v*v-2*c*c)
            # inverse of tridiagonal 3x3 [[v,c,0],[c,v,c],[0,c,v]]
            i00=(v*v-c*c)/d3; i01=-c*v/d3; i02=c*c/d3; i11=v*v/d3
            for i in range(Q//3):
                a,b,z=r[3*i,y,x],r[3*i+1,y,x],r[3*i+2,y,x]; k=(a!=0)*4+(b!=0)*2+(z!=0)
                if k==7: e[3*i,y,x]=i00*a+i01*b+i02*z; e[3*i+1,y,x]=i01*a+i11*b+i01*z; e[3*i+2,y,x]=i02*a+i01*b+i00*z; wt[i,y,x]=(2*i00+i11+4*i01+2*i02)/3
                elif k==6: e[3*i,y,x]=(v*a-c*b)/d; e[3*i+1,y,x]=(v*b-c*a)/d; e[3*i+2,y,x]=0; wt[i,y,x]=2*(v-c)/d/3
                elif k==3: e[3*i,y,x]=0; e[3*i+1,y,x]=(v*b-c*z)/d; e[3*i+2,y,x]=(v*z-c*b)/d; wt[i,y,x]=2*(v-c)/d/3
                else:
                    e[3*i,y,x]=a/v; e[3*i+1,y,x]=b/v; e[3*i+2,y,x]=z/v; wt[i,y,x]=((a!=0)+(b!=0)+(z!=0))/v/3
@nb.njit(parallel=True,cache=True)
def conv(e,K):
    Q,n,_=e.shape; h=K.shape[0]//2; o=np.zeros_like(e)
    for q in nb.prange(Q):
        f=e[q]
        for a in range(2*h+1):
            for b in range(2*h+1):
                k=K[a,b]
                if k==0: continue
                for y in range(max(0,h-a),min(n,n+h-a)):
                    yy=y+a-h
                    x0=max(0,h-b); x1=min(n,n+h-b)
                    for x in range(x0,x1): o[q,y,x]+=k*f[yy,x+b-h]
    return o
@nb.njit(parallel=True,cache=True)
def conv2(e,K):
    """correlation with a (2a+1)x(2b+1) kernel; zero kernel entries skipped"""
    Q,n,_=e.shape; ha=K.shape[0]//2; hb=K.shape[1]//2; o=np.zeros_like(e); kc=1e-3*np.abs(K).max()
    for q in nb.prange(Q):
        f=e[q]
        for y in range(n):
            for a in range(max(0,ha-y),min(2*ha+1,n-y+ha)):
                g=f[y+a-ha]; t=o[q,y]
                for b in range(2*hb+1):
                    k=K[a,b]
                    if abs(k)<kc: continue
                    d=b-hb; x0=max(0,-d); x1=min(n,n-d)
                    for x in range(x0,x1): t[x]+=k*g[x+d]
    return o
@nb.njit(parallel=True,cache=True)
def stack(F,X0,Y0,X1,Y1,X2,Y2,tau,dx,dy):
    """positions along each track: quadratic through values at tau=-1,0,1"""
    Q,n,_=F.shape; N=np.zeros((n,n),np.float32)
    for y in nb.prange(n):
        for x in range(n):
            s=np.float32(0)
            if not (X1[y,x]==X1[y,x]): continue
            for q in range(Q):
                t=tau[q]; u=X1[y,x]+t*((X2[y,x]-X0[y,x])/2+t*((X2[y,x]+X0[y,x])/2-X1[y,x]))-dx[q]; v=Y1[y,x]+t*((Y2[y,x]-Y0[y,x])/2+t*((Y2[y,x]+Y0[y,x])/2-Y1[y,x]))-dy[q]
                i=int(np.floor(u)); j=int(np.floor(v))
                if i<0 or j<0 or i>=n-1 or j>=n-1: continue
                a=np.float32(u-i); b=np.float32(v-j); f=F[q]; s+=(1-b)*((1-a)*f[j,i]+a*f[j,i+1])+b*((1-a)*f[j+1,i]+a*f[j+1,i+1])
            N[y,x]=s
    return N
@nb.njit(parallel=True,cache=True)
def maskm(r,s,M,xm,ym,gx0,gy0,ov,thr):
    """drop pixels where the subtracted moving light was brighter than thr x noise (its model error would dominate)"""
    Q,n,_=r.shape; ng=M.shape[0]; c=np.zeros(Q)
    for q in nb.prange(Q):
        for y in range(n):
            j=int(np.floor((y-ym[q]-gy0)*ov))
            if j<0 or j>=ng-1: continue
            for x in range(n):
                if r[q,y,x]==0: continue
                i=int(np.floor((x-xm[q]-gx0)*ov))
                if i<0 or i>=ng-1: continue
                m=max(abs(M[j,i]),abs(M[j,i+1]),abs(M[j+1,i]),abs(M[j+1,i+1]))
                if m>thr*s[y,x]: r[q,y,x]=0; c[q]+=1
    return c.sum()/(Q*n*n)
def fconv(e,K):
    """correlation by FFT, frame by frame (same result as conv2 away from wrap-around)"""
    import scipy.fft as sf
    n=e.shape[1]; m=n+64; k=np.zeros((m,m),'f4'); h,w=K.shape[0]//2,K.shape[1]//2; k[:K.shape[0],:K.shape[1]]=K; k=np.roll(k,(-h,-w),(0,1)); KF=np.conj(sf.rfft2(k)); o=np.empty_like(e); nt=nb.get_num_threads()
    for q in range(len(e)): o[q]=sf.irfft2(sf.rfft2(e[q],(m,m),workers=nt)*KF,(m,m),workers=nt)[:n,:n]
    return o
def pix2orb(o,cam,cen,X,Y):
    """pixel -> equatorial-plane polar coordinates (km, rad) at that instant"""
    xi,eta=cam.pix2sky(X,Y,*cen); xi,eta=xi/ARC*o.d,eta/ARC*o.d; A=np.array([[o.P@E1,o.P@E2],[o.Q@E1,o.Q@E2]]); I=np.linalg.inv(A); z=0.
    for _ in range(3):
        u=I[0,0]*xi*(1+z)+I[0,1]*eta*(1+z); v=I[1,0]*xi*(1+z)+I[1,1]*eta*(1+z); z=(u*(o.rho@E1)+v*(o.rho@E2))/o.d
    return np.hypot(u,v),np.arctan2(v,u)
def one(j,save=True,r=None,w=None,small=True):
    t0=time.time(); q,m,o,cam,T,co=setup('sw',j); cen=q['cen'][j]; g=j-1 if j<11 else j-11
    r=np.load(H+('oc/swf_%02d.npy' if os.path.exists(H+'oc/swf_%02d.npy'%j) else 'oc/sw_%02d.npy')%j).astype('f4') if r is None else r; S=np.load(H+'o3/sw_%02d_S.npy'%j); n=S.shape[0]; T3=T.reshape(10,3,3).mean(2).ravel(); d3=co.reshape(10,3,3,2).mean(2).reshape(-1,2); Y,X=np.mgrid[:n,:n]
    # outliers and masks
    s=1/np.sqrt(np.where(np.isfinite(S),1/(3*np.clip(S,8,None)/GG+2*RN1),0)+1e-12); r[np.abs(r)>5.5*s[None]]=0
    for k,num in BIG.items():
        xi,eta=o.proj(mv(num,o.emit(T3))); x,y=cam.sky2pix(xi,eta,*cen); x=x-d3[:,0]; y=y-d3[:,1]; R=dict(Miranda=30,Ariel=40,Umbriel=34,Titania=36,Oberon=36)[k]
        for a in range(len(x)):
            if -R<x[a]<n+R and -R<y[a]<n+R: sl=(slice(max(0,int(y[a]-R)),int(y[a]+R+2)),slice(max(0,int(x[a]-R)),int(x[a]+R+2))); c=r[a][sl]; c[(X[sl]-x[a])**2+(Y[sl]-y[a])**2<R*R]=0
            if -60<x[a]<n+60 and -7<y[a]<n+7:   # electronic streaks: rows of a very bright moon, next to the amplifier boundaries
                y0,y1=max(0,int(y[a]-7)),max(0,int(y[a]+9))
                for bb in (512,1024,1536): r[a][y0:y1,bb-170:bb+170]=0
    oc=pickle.load(open(O+'outer_v%d.pkl'%visit(j),'rb')); sl=slice(g*30,(g+1)*30); fm={}
    for k,A in oc['M'].items(): fm[k]=round(float(maskm(r,s.astype('f4'),A[0].astype('f4'),oc['tr'][k][0][sl],oc['tr'][k][1][sl],A[1],A[2],2,THR)),4)
    del oc
    e=np.empty_like(r); wt=np.empty((10,n,n),'f4'); cinv3(r,0,S.astype('f8'),GG,RN1,e,wt); del r
    EP=np.load(O+'epsf_sw2_v%d.npy'%visit(j)); from wien import rowspec,optkernel; K,_=optkernel(EP,rowspec(e[::4],slice(60,500)),hp=12,hw=16); K=np.ascontiguousarray(K); k0=kernel(EP); K2=np.maximum(np.maximum(k0,0)*K[:,16-6:16+7],0).astype('f4'); F=fconv(e,K); D=fconv(wt,K2); del e,wt
    a,l=pix2orb(o,cam,cen,X.astype('f8'),Y.astype('f8')); a=np.where(a>60000,a,np.nan); nn=meanmotion(a); P=[]; half=1100.
    for s_ in (-1,0,1): rr=circ(a.ravel(),l.ravel()+s_*half*nn.ravel()) if False else (a.ravel()*(E1[:,None]*np.cos(l.ravel()+s_*half*nn.ravel())+E2[:,None]*np.sin(l.ravel()+s_*half*nn.ravel()))); xi,eta=o.proj(rr); x,y=cam.sky2pix(xi,eta,*cen); P+= [x.reshape(n,n).astype('f4'),y.reshape(n,n).astype('f4')]
    tm=T3.mean(); tau=(T3-tm)*86400/half; N=stack(F,*P,tau,d3[:,0],d3[:,1]); ti=T.reshape(10,9).mean(1); DD=stack(D,*P,(ti-tm)*86400/half,co.mean(1)[:,0],co.mean(1)[:,1])*3
    if save: np.savez(H+'os/%02d.npz'%j,N=N,D=DD,t=tm)
    z=N/np.sqrt(np.maximum(DD,1e-9)); ok=DD>0.3*np.nanmedian(DD); print(j,'stack scatter %.3f'%(1.4826*np.median(np.abs(z[ok]))),'tail>5: %d of %d'%((np.abs(z[ok])>5).sum(),ok.sum()),'%.0f s'%(time.time()-t0),fm,flush=True); return N,DD,tm
if __name__=='__main__':
    os.makedirs(H+'os',exist_ok=True)
    for j in sys.argv[1:]: one(int(j))
