"""sharper model of the spikes and halo of the five large moons (4x oversampled, within 520 px), solved on the residual of outer2"""
import sys,os,time,pickle,numpy as np,numba as nb
sys.path.insert(0,os.path.expanduser('work/code')); from outer2 import *
@nb.njit(parallel=True,cache=True)
def accb(r,w,ex,xm,ym,h,ov,clip,bx,by,br,own,rin,nthr):
    Q,n,_=r.shape; ng=2*h*ov+1; num=np.zeros((nthr,ng,ng),np.float32); den=np.zeros((nthr,ng,ng),np.float32); nbk=bx.shape[0]
    for th in nb.prange(nthr):
        for q in range(th,Q,nthr):
            e=ex[q]; y0=max(0,int(ym[q]-h)+1); y1=min(n,int(ym[q]+h)); x0=max(0,int(xm[q]-h)+1); x1=min(n,int(xm[q]+h))
            for y in range(y0,y1):
                j=int(np.floor((y-ym[q]+h)*ov+0.5))
                if j<0 or j>=ng: continue
                for x in range(x0,x1):
                    z=r[q,y,x]
                    if z==0: continue
                    ww=w[e,y,x]; R2=(x-xm[q])**2+(y-ym[q])**2
                    if ww<=0 or (z*z*ww>clip*clip and R2>rin*rin): continue
                    near=False
                    for b in range(nbk):
                        if b!=own:
                            dy=y-by[b,q]
                            if dy*dy<br[b]*br[b] and (x-bx[b,q])**2+dy*dy<br[b]*br[b]: near=True
                    if near: continue
                    i=int(np.floor((x-xm[q]+h)*ov+0.5))
                    if i<0 or i>=ng: continue
                    num[th,j,i]+=z*ww; den[th,j,i]+=ww
    return num,den
def fine(r,w,ex,tr,h=520,ov=4,s=0.8,nit=3):
    names=list(BIG); bx=np.array([tr[k][0] for k in names]); by=np.array([tr[k][1] for k in names]); br=np.array([45.,60.,50.,50.,50.]); n=r.shape[1]; M={}; t0=time.time()
    for it in range(nit):
        out={}
        for b,k in enumerate(names):
            x,y=tr[k]
            if ((x>-h)&(x<n+h)&(y>-h)&(y<n+h)).sum()<20: continue
            num,den=accb(r,w,ex,x,y,h,ov,6.0,bx,by,br,b,80.,4); num,den=num.sum(0),den.sum(0); d2=gaussian_filter(den,s); dM=np.where(d2>1e-4,gaussian_filter(num,s)/np.maximum(d2,1e-9),0).astype('f4'); M[k]=M.get(k,0)+dM; subm(r,dM,x,y,-float(h),-float(h),ov); out[k]=round(float(np.sqrt(np.mean((dM*np.sqrt(d2))[d2>1e-3]**2))),2)
        print('fine it',it,out,'%.0f s'%(time.time()-t0),flush=True)
    return M
if __name__=='__main__':
    v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); w=np.load(H+'oc/w_v%d.npy'%v); c=pickle.load(open(O+'outer_v%d.pkl'%v,'rb')); r=np.concatenate([np.load(H+'oc/sw_%02d.npy'%j) for j in js]).astype('f4'); M=fine(r,w,c['ex'],c['tr'])
    S=statmean(r,w,c['ex'],len(js),4.5)
    for g,j in enumerate(js): np.save(H+'oc/swf_%02d.npy'%j,r[g*30:(g+1)*30].astype('f2'))
    pickle.dump(M,open(O+'outer_fine_v%d.pkl'%v,'wb'))
