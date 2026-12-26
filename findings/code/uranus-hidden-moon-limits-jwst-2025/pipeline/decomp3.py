"""moving extended light removed after a high-pass filter: five large moons, sky, static remainder per exposure (group level, inner field)"""
import sys,numpy as np,os,time,pickle
sys.path.insert(0,os.path.expanduser('work/code')); from decomp import *; from stampfix import fix
from scipy.ndimage import gaussian_filter,gaussian_filter1d
import concurrent.futures as cf
RMASK=dict(Miranda=13,Ariel=20,Umbriel=16,Titania=18,Oberon=18); SIGHP=5.0
@nb.njit(parallel=True,cache=True)
def hp(r,w,ex,ker):
    """r -> r - weighted gaussian smooth (zeros are invalid)"""
    Q,n,_=r.shape; h=len(ker)//2
    for q in nb.prange(Q):
        e=ex[q]; a=np.zeros((n,n),np.float32); b=np.zeros((n,n),np.float32); f=r[q]; W=w[e]
        for y in range(n):
            for x in range(n):
                s=np.float32(0); t=np.float32(0)
                for k in range(max(0,x-h),min(n,x+h+1)):
                    if f[y,k]!=0: ww=ker[k-x+h]*W[y,k]; s+=ww*f[y,k]; t+=ww
                a[y,x]=s; b[y,x]=t
        for y in range(n):
            y0=max(0,y-h); y1=min(n,y+h+1); s=np.zeros(n,np.float32); t=np.zeros(n,np.float32)
            for k in range(y0,y1): 
                g=ker[k-y+h]
                for x in range(n): s[x]+=g*a[k,x]; t[x]+=g*b[k,x]
            for x in range(n):
                if f[y,x]!=0 and t[x]>0: a[y,x]=a[y,x]; 
                b[y,x]=b[y,x]
            for x in range(n): f[y,x]=f[y,x]*1.0
            # store smooth in a temporary row buffer
            if y==0: sm=np.zeros((n,n),np.float32)
            for x in range(n): sm[y,x]=s[x]/t[x] if t[x]>0 else 0.
        for y in range(n):
            for x in range(n):
                if f[y,x]!=0: f[y,x]-=sm[y,x]
@nb.njit(parallel=True,cache=True)
def acc3(r,w,ex,M,xm,ym,gx0,gy0,ov,clip,rin,nthr,bx,by,br,own):
    """r already has the current M removed; clip on the residual; adds M back"""
    Q,n,_=r.shape; ng=M.shape[0]; num=np.zeros((nthr,ng,ng),np.float32); den=np.zeros((nthr,ng,ng),np.float32)
    for th in nb.prange(nthr):
        for q in range(th,Q,nthr):
            e=ex[q]
            for y in range(n):
                v=(y-ym[q]-gy0)*ov; j=int(np.floor(v+0.5))
                if j<0 or j>=ng: continue
                for x in range(n):
                    if r[q,y,x]==0: continue
                    near=False
                    for b in range(bx.shape[0]):
                        if b!=own and (x-bx[b,q])**2+(y-by[b,q])**2<br[b]*br[b]: near=True
                    if near: continue
                    u=(x-xm[q]-gx0)*ov; i=int(np.floor(u+0.5))
                    if i<0 or i>=ng: continue
                    ww=w[e,y,x]
                    if ww<=0: continue
                    z=r[q,y,x]
                    if z*z*ww>clip*clip and (x-xm[q])**2+(y-ym[q])**2>rin*rin: continue
                    num[th,j,i]+=z*ww; den[th,j,i]+=ww
    return num,den
@nb.njit(parallel=True,cache=True)
def bin3(r,o):
    for q in nb.prange(o.shape[0]):
        for y in range(o.shape[1]):
            for x in range(o.shape[2]):
                s=0.;c=0; v0,v1,v2=r[3*q,y,x],r[3*q+1,y,x],r[3*q+2,y,x]; m=max(min(v0,v1),min(max(v0,v1),v2))
                for v in (v0,v1,v2):
                    if v!=0 and abs(v-m)<70+0.3*abs(m): s+=v;c+=1
                o[q,y,x]=s/c if c>=2 else 0
@nb.njit(parallel=True,cache=True)
def clipmeanE(r,w,ex,E,clip,S):
    Q,n,_=r.shape; o=np.zeros((E,n,n),np.float32)
    for y in nb.prange(n):
        a=np.zeros((E,n)); b=np.zeros((E,n))
        for q in range(Q):
            e=ex[q]
            for x in range(n):
                v=r[q,y,x]
                if v!=0 and (v-S[e,y,x])**2*w[e,y,x]<clip*clip: a[e,x]+=v; b[e,x]+=1
        for e in range(E):
            for x in range(n): o[e,y,x]=a[e,x]/b[e,x] if b[e,x]>5 else 0
    return o
def run3(js,niter=4,rin=70.,verbose=True,r=None,small=True):
    t0=time.time(); tr,ex=tracks(js); F=fits('sw'); q0=F[visit(js[0])]; r=np.concatenate([np.load(H+'res/sw_%02d.npy'%j) for j in js]) if r is None else r; n=r.shape[1]; E=len(js)
    pred=np.array([np.load(H+'res/sw_%02d_s.npz'%j)['pred'] for j in js]); w=np.where(np.isfinite(pred),1/pred**2,0).astype('f4'); fx={}; EP=np.load(O+'epsf_sw.npy')
    BRI=['Puck','Portia','Juliet','Belinda','Cressida','Desdemona','Rosalind','Bianca','Mab','Cupid']; names=BRI+[a for a in q0['orb'] if a not in BRI]
    if small:
        for g,j in enumerate(js):
            q,m,o,cam,T,co=setup('sw',j,F); a=r[g*90:(g+1)*90]
            for nme in names: x,y=moontrack(q,o,cam,T,co,j,nme); fx[(j,nme)]=float(subtract(a,pred[g],x,y,EP))
    Y,X=np.mgrid[:n,:n]
    for k in BIG:
        x,y=tr[k][0]-c0,tr[k][1]-c0; R=RMASK[k]
        for q in range(len(r)):
            if -R<x[q]<n+R and -R<y[q]<n+R: r[q][(X-x[q])**2+(Y-y[q])**2<R*R]=0
    h=int(3*SIGHP); ker=np.exp(-np.arange(-h,h+1)**2/(2*SIGHP**2)).astype('f4')
    # hide strong isolated cosmic rays from the smoothing
    for g in range(E):
        s=r[g*90:(g+1)*90]; b=np.abs(s)*np.sqrt(w[g])>8; near=np.zeros_like(b)
        for k in BIG:
            x,y=tr[k][0][g*90:(g+1)*90]-c0,tr[k][1][g*90:(g+1)*90]-c0
            for q in range(90): 
                if -80<x[q]<n+80 and -80<y[q]<n+80: near[q]|=(X-x[q])**2+(Y-y[q])**2<(80 if k!='Ariel' else 120)**2
        s[b&~near]=0
    hp(r,w,ex,ker); print('high-passed %.0f s'%(time.time()-t0),flush=True)
    r3=np.zeros((len(r)//3,n,n),'f4'); bin3(r,r3); sel=np.arange(1,len(r),3); ex3=ex[sel]; w3=w*3; S=np.zeros((E,n,n),'f4')
    C=[Comp(k,*tr[k],n) for k in list(BIG)+['sky']]; bx=np.array([tr[k][0][sel]-c0 for k in BIG]); by=np.array([tr[k][1][sel]-c0 for k in BIG]); br=np.array([dict(Miranda=50.,Ariel=75.,Umbriel=50.,Titania=60.,Oberon=60.)[k] for k in BIG])
    for it in range(niter):
        for c in C:
            if c.name in ('Titania','Oberon') and it==0: continue
            x,y=c.x[sel],c.y[sel]
            num,den=acc3(r3,w3,ex3,c.M,x,y,c.gx0,c.gy0,c.ov,(7.,5.,4.5,4.5,4.5,4.5)[it],rin if c.name!='sky' else 0.,4,bx,by,br,C.index(c)); num,den=num.sum(0),den.sum(0); s=0.5
            d2=gaussian_filter(den,s); dM=gaussian_filter(num,s)/np.maximum(d2,1e-9); dM[d2<(1e-3)]=0; 
            c.M+=dM.astype('f4'); c.den=den; addmodel(r3,dM.astype('f4'),x,y,c.gx0,c.gy0,c.ov,-1.0)
        dS=clipmeanE(r3,w3,ex3,E,4.5,np.zeros_like(S)); S+=dS
        for q in range(len(r3)): r3[q]-=np.where(r3[q]!=0,dS[ex3[q]],0)
        if verbose: print('iter',it,'%.0f s'%(time.time()-t0),'residual/noise %.3f'%(1.4826*np.median(np.abs(r3[:,60:-60:7,60:-60:7]*np.sqrt(w3[ex3][:,60:-60:7,60:-60:7])))),{c.name:round(float(np.percentile(np.abs(c.M),99)),2) for c in C},flush=True)
    del r3
    for c in C: addmodel(r,c.M,c.x,c.y,c.gx0,c.gy0,c.ov,-1.0)
    for q in range(len(r)): r[q]-=np.where(r[q]!=0,S[ex[q]],0)
    if small:
        for nme in names:
            if nme in ('Mab','Cupid','Perdita','U28','Cordelia'): continue
            X=[];Y_=[];A=[]
            for g,j in enumerate(js):
                q,m,o,cam,T,co=setup('sw',j,F); x,y=moontrack(q,o,cam,T,co,j,nme); X.append(x-c0); Y_.append(y-c0); A.append(np.full(x.size,fx[(j,nme)]))
            M=fix(r,w,ex,np.concatenate(X),np.concatenate(Y_),np.concatenate(A)); print(nme,'residual psf max %.4f'%np.abs(M).max(),end='; ')
    dS=clipmeanE(r,w,ex,E,4.5,np.zeros_like(S))
    for q in range(len(r)): r[q]-=np.where(r[q]!=0,dS[ex[q]],0)
    S=S+dS
    print('applied %.0f s'%(time.time()-t0),flush=True); return r,ex,pred,C,tr,fx,S
if __name__=='__main__':
    v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); r,ex,pred,C,tr,fx,S=run3(js,int(sys.argv[2]) if len(sys.argv)>2 else 3); os.makedirs(H+'clean',exist_ok=True)
    for g,j in enumerate(js): np.save(H+'clean/%02d.npy'%j,r[g*90:(g+1)*90])
    pickle.dump(dict(tr=tr,fx=fx,S=S,M={c.name:(c.M,c.gx0,c.gy0,c.ov) for c in C}),open(O+'decomp_v%d.pkl'%v,'wb'))
