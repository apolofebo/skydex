"""full SW frame, one exposure: cosmic rays by temporal comparison, static median scene, row noise, sums of 3 consecutive group differences (30 frames per exposure)"""
import sys,os,time,numpy as np,numba as nb
sys.path.insert(0,os.path.expanduser('work/wA/code')); from geom import *
nb.set_num_threads(1); GAIN=dict(sw=2.05,lw=1.82); RN=dict(sw=7.95,lw=9.0)
@nb.njit(cache=True)
def med(t,n):
    """median of t[:n] by quickselect, t is scrambled"""
    k=n//2; lo=0; hi=n-1
    while lo<hi:
        p=t[(lo+hi)//2]; i=lo; j=hi
        while i<=j:
            while t[i]<p: i+=1
            while t[j]>p: j-=1
            if i<=j: u=t[i]; t[i]=t[j]; t[j]=u; i+=1; j-=1
        if k<=j: hi=j
        elif k>=i: lo=i
        else: break
    return t[k]
@nb.njit(cache=True)
def clean(D,sg,ni,nk,g,rn2,S,fl):
    """D (90,h,w) in place -> D-S, CR-flagged entries NaN; S static median. The temporal window is only looked at for values far from the static median"""
    Q,h,w=D.shape; v=np.empty((Q,w),np.float32); t=np.empty(Q,np.float32)
    for y in range(h):
        for q in range(Q):
            i=q//nk; k=q%nk
            for x in range(w): v[q,x]=D[q,y,x] if sg[i,y,x]>=k+2 else np.nan
        for x in range(w):
            n=0
            for q in range(Q):
                a=v[q,x]
                if a==a: t[n]=a; n+=1
            if n<30:
                S[y,x]=np.nan
                for q in range(Q): D[q,y,x]=np.nan
                continue
            m=med(t,n); s=np.sqrt(max(m,8.)/g+rn2); S[y,x]=m
            for q in range(Q):
                a=v[q,x]
                if not (a==a): D[q,y,x]=np.nan; continue
                if abs(a-m)<4*s: D[q,y,x]=a-m; continue
                a0=max(0,q-4); a1=min(Q,q+5); c=0
                for p in range(a0,a1):
                    if v[p,x]==v[p,x]: t[c]=v[p,x]; c+=1
                mm=med(t,c) if c>3 else m; e=a-mm; lim=5.0*s+0.35*abs(mm-m)
                if abs(e)>lim:
                    D[q,y,x]=np.nan
                    if abs(e)>14*s+0.5*abs(mm-m): fl[q,y,x]=1
                else: D[q,y,x]=a-m
@nb.njit(cache=True)
def rowmed(z):
    Q,h,w=z.shape; o=np.zeros((Q,h),np.float32); t=np.empty(w,np.float32)
    for q in range(Q):
        for y in range(h):
            n=0
            for x in range(w):
                a=z[q,y,x]
                if a==a: t[n]=a; n+=1
            o[q,y]=med(t,n) if n>40 else 0.
    return o
INJ=None
def run(ch,j):
    t=time.time(); d=np.load(H+'diff/%s_%02d.npy'%(ch,j),mmap_mode='r'); sg=np.load(H+'diff/%s_%02d_sg.npy'%(ch,j),mmap_mode='r'); ni,nk,N,_=d.shape; out=np.zeros((ni*3,N,N),'f2'); SS=np.zeros((N,N),'f4'); g=GAIN[ch]; rn2=RN[ch]**2; bad=np.zeros((N,N),bool); st=''
    for y0 in range(0,N,512):
        s=slice(y0,y0+512); D=np.array(d[:,:,s],dtype='f4').reshape(ni*nk,512,N); G=np.array(sg[:,s]); (INJ(D,j,y0) if INJ else None); S=np.zeros((512,N),'f4'); fl=np.zeros(D.shape,'u1'); clean(D,G,ni,nk,g,rn2,S,fl)
        from scipy.ndimage import binary_dilation
        big=binary_dilation(fl>0,np.ones((1,3,3),bool)); D[big]=np.nan; pred=np.sqrt(np.clip(S,8,None)/g+rn2)
        for a in range(4):
            c=slice(a*512,(a+1)*512); b=D[:,:,c]; z=np.where(np.abs(b)<4*pred[None,:,c],b,np.nan)
            for k in range(nk): m=np.nanmedian(z[k::nk][:,::3,::3]); b[k::nk]-=m; z[k::nk]-=m
            m=rowmed(z.astype('f4')); b-=m[:,:,None]; D[:,:,c]=b
        R=D.reshape(ni,3,3,512,N); f=np.isfinite(R); nn=f.sum(2); R3=np.where(nn==3,np.nansum(R,2),np.where(nn==2,1.5*np.nansum(R,2),0)); R3=np.where(nn<2,0,np.clip(np.where(R3==0,1e-3,R3),-6e4,6e4))
        # noisy pixels
        sn=R3.reshape(ni*3,512,N)/np.sqrt(3*np.clip(S,8,None)/g+2*rn2/2)[None]; rm=np.sqrt(np.nanmean(np.where((sn!=0)&(np.abs(sn)<8),sn,np.nan)**2,0)); bad[s]=~(rm<1.6)|((sn==0).mean(0)>.3)|~np.isfinite(S)
        out[:,s]=R3.reshape(ni*3,512,N); SS[s]=S; q=~bad[s]; st+=' %.3f'%(1.4826*np.nanmedian(np.abs(np.where(sn==0,np.nan,sn)[::3][:,q])))
    out[:,bad]=0; np.save(H+'o3/%s_%02d.npy'%(ch,j),out); np.save(H+'o3/%s_%02d_S.npy'%(ch,j),SS); print(ch,j,'scatter/pred by strip'+st,'bad %.4f empty %.4f %.0f s'%(bad.mean(),(out==0).mean(),time.time()-t),flush=True)
if __name__=='__main__':
    os.makedirs(H+'o3',exist_ok=True)
    for j in sys.argv[2:]: run(sys.argv[1],int(j))
