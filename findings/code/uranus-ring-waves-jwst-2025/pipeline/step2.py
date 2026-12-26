"""static scene removal, jitter regression, row noise, cosmic-ray flags for the inner field; writes residual cube r (ni*9, n, n) + flags"""
import sys,time,numpy as np,os,json
sys.path.insert(0,os.path.expanduser('work/code')); from geom import *
import numba as nb
nb.set_num_threads(1)
CUT={'sw':(640,1400),'lw':None}
GAIN={'sw':2.05,'lw':1.82}; RNC={'sw':7.95,'lw':9.0}
@nb.njit(parallel=True,cache=True)
def med0(a):
    n,h,w=a.shape; o=np.zeros((h,w),np.float32)
    for y in nb.prange(h):
        for x in range(w): 
            v=a[:,y,x]; v=v[np.isfinite(v)]; o[y,x]=np.median(v) if v.size>max(3,n//9) else np.nan
    return o
def load(ch,j,c0,c1):
    d=np.load(H+'diff/%s_%02d.npy'%(ch,j),mmap_mode='r')[:,:,c0:c1,c0:c1]; d=np.array(d,dtype='f4'); sg=np.load(H+'diff/%s_%02d_sg.npy'%(ch,j),mmap_mode='r')[:,c0:c1,c0:c1]; sg=np.array(sg)
    for k in range(9): d[:,k][sg<k+2]=np.nan
    return d
@nb.njit(parallel=True,cache=True)
def pixreg(D,zone,A,sig,out,co):
    """per-pixel robust regression of the 90 samples on the columns of A (constant, dx, dy, time, group index terms)"""
    Q,h,wd=D.shape; p=A.shape[1]
    for y in nb.prange(h):
        for x in range(wd):
            if not zone[y,x]: continue
            v=D[:,y,x]; ok=np.isfinite(v); s=sig[y,x]
            if ok.sum()<30 or not np.isfinite(s): 
                for q in range(Q): out[q,y,x]=np.nan
                continue
            med=np.median(v[ok]); use=ok.copy()
            for q in range(Q):
                if ok[q] and abs(v[q]-med)>6*s+0.1*abs(med): use[q]=False
            c=np.zeros(p)
            for it in range(4):
                M=np.zeros((p,p)); b=np.zeros(p)
                for q in range(Q):
                    if use[q]:
                        for i in range(p):
                            b[i]+=A[q,i]*(v[q]-med)
                            for j in range(p): M[i,j]+=A[q,i]*A[q,j]
                for i in range(p): M[i,i]+=1e-6*(1 if i==0 else M[i,i]+1e-3)
                c=np.linalg.solve(M,b)
                for q in range(Q):
                    if ok[q]:
                        e=v[q]-med; 
                        for i in range(p): e-=A[q,i]*c[i]
                        use[q]=abs(e)<3.5*s
                if use.sum()<25: break
            for q in range(Q):
                if ok[q]:
                    e=v[q]-med
                    for i in range(p): e-=A[q,i]*c[i]
                    out[q,y,x]=e
                else: out[q,y,x]=np.nan
            for i in range(p): co[i,y,x]=c[i]
def mad(v): v=v[np.isfinite(v)]; m=np.median(v); return 1.4826*np.median(np.abs(v-m))
def process(ch,j,c0,c1,cx,cy,verbose=True):
    t=time.time(); d=load(ch,j,c0,c1); ni,nk,n,_=d.shape; D=d.reshape(ni*nk,n,n); S=med0(D); G=GAIN[ch]; rn=RNC[ch]/np.sqrt(2)
    yy,xx=np.mgrid[c0:c1,c0:c1]; R=np.hypot(xx-cx,yy-cy); pred=np.sqrt(np.clip(S,5,None)/G+2*rn**2)
    r=D-S[None]
    # jitter/drift regression in the ring zone, robust
    p=1 if ch=='sw' else 0.5; Sf=np.where(np.isfinite(S),S,0); gy,gx=np.gradient(Sf); z=(R>64*p)&(R<150*p)&np.isfinite(S)&(S<4000)
    A=np.stack([gx[z],gy[z],Sf[z]/np.median(Sf[z]),np.ones(z.sum())],1); w=1/pred[z]; co=np.zeros((len(r),4))
    for q in range(len(r)):
        y=r[q][z]; ok=np.isfinite(y); W=w*ok; y=np.where(ok,y,0)
        for it in range(3):
            c=np.linalg.lstsq(A*W[:,None],y*W,rcond=None)[0]; e=np.abs(y-A@c)*w; W=w*ok*(e<4)
        co[q]=c
    zone=(R<190*p); 
    for q in range(len(r)): r[q]-=np.where(zone,co[q,0]*gx+co[q,1]*gy+co[q,2]*Sf/np.median(Sf[z]),0)+co[q,3]*0
    # pixel-level regression on drift and time in the bright zone (undersampled rings)
    tt=np.linspace(-1,1,len(r)); kk=np.tile(np.arange(nk)-4.,ni)/4; hp=lambda u:(u-u.mean())/max(u.std(),1e-4)
    u,v=hp(co[:,0]),hp(co[:,1]); A2=np.stack([np.ones(len(r)),u,v,tt,kk,kk**2-np.mean(kk**2),u*u-1,v*v-1,u*v-np.mean(u*v)],1).astype('f8'); z2=(R<190*p)&np.isfinite(S); cp=np.zeros((A2.shape[1],n,n)); r2=r.copy(); pixreg(D,z2,A2,pred.astype('f8'),r2,cp); r=r2
    # per-k static pattern (reset/linearity residue): median over integrations, smoothed 5x5 where bright
    from scipy.ndimage import uniform_filter,median_filter
    rr=r.reshape(ni,nk,n,n)
    for k in range(nk):
        m=med0(np.ascontiguousarray(rr[:,k])); m=np.nan_to_num(m); m=np.where(zone,0,np.median(m[~zone])); rr[:,k]-=m[None]
    # row noise per amplifier: median of clipped residual outside the bright zone
    amp=np.arange(c0,c1)//512
    for q in range(len(r)):
        f=r[q]; g=np.where((np.abs(f)<4*pred)&(S<400),f,np.nan)
        for a in np.unique(amp):
            s=amp==a
            if s.sum()<60: continue
            m=np.nanmedian(g[:,s],1); f[:,s]-=np.nan_to_num(m)[:,None]
    # cosmic rays: positive outliers over noise; grow to neighbours
    fl=~np.isfinite(r); sn=r/pred[None]; hot=np.nan_to_num(sn)>6.0; low=np.nan_to_num(sn)<-6.0
    from scipy.ndimage import binary_dilation
    big=np.nan_to_num(sn)>12.; st=np.zeros((3,3,3),bool); st[1]=True; fl|=hot|low|binary_dilation(big,st)
    r[~np.isfinite(r)]=0
    if verbose:
        for lo,hi in ((62,75),(75,100),(100,115),(115,125),(125,140),(140,180),(180,250),(250,350)):
            m=(R>=lo*p)&(R<hi*p); v=(r/pred[None])[:,m][~fl[:,m]]; a=(np.where(fl,0,r)/pred[None]).reshape(ni,nk,n,n)[:,:,m]; print('   r %d-%d S %.0f  sigma/pred %.3f  corr %.3f  flagged %.4f'%(lo*p,hi*p,np.median(S[m]),mad(v),np.mean(a[:,:-1]*a[:,1:])/np.mean(a*a),fl[:,m].mean()))
        print(ch,j,'jitter dx,dy rms %.4f %.4f px  range %.3f %.3f'%(co[:,0].std(),co[:,1].std(),np.ptp(co[:,0]),np.ptp(co[:,1])),'%.0f s'%(time.time()-t),flush=True)
    return r,fl,S,pred,co
if __name__=='__main__':
    ch=sys.argv[1]; c0,c1=(640,1400) if ch=='sw' else (int(sys.argv[2]),int(sys.argv[3])); os.makedirs(H+'res',exist_ok=True)
    js=[int(x) for x in sys.argv[4:]] if ch=='lw' else [int(x) for x in sys.argv[2:]]
    for j in js:
        m=meta(ch,j); cx,cy=(1018.5,1020.2) if ch=='sw' else ((c0+c1)/2,(c0+c1)/2)
        r,fl,S,pred,co=process(ch,j,c0,c1,cx,cy)
        np.save(H+'res/%s_%02d.npy'%(ch,j),r.astype('f4')); np.save(H+'res/%s_%02d_fl.npy'%(ch,j),fl); np.savez(H+'res/%s_%02d_s.npz'%(ch,j),S=S,pred=pred,co=co)
