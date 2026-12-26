"""outer region, one visit: sum the per-exposure stacks along near-circular orbits; every pixel at mid-visit is a start point; velocity offsets allow eccentricity and inclination"""
import sys,os,time,pickle,numpy as np,numba as nb
sys.path.insert(0,os.path.expanduser('work/wA/code')); from outer3 import *
from scipy.ndimage import maximum_filter
@nb.njit(parallel=True,cache=True)
def link(N,D,PX,PY,tau,vx,vy,best,bd,bi,idx,sN,dmin):
    """N,D (E,n,n) stacks; PX,PY base tracks; adds velocity offset (vx,vy) px per unit tau; keeps the best S/N per start pixel"""
    E,n,_=N.shape
    for y in nb.prange(n):
        for x in range(n):
            if not (PX[0,y,x]==PX[0,y,x]): continue
            s=0.;d=0.
            for g in range(E):
                u=PX[g,y,x]+vx*tau[g]; v=PY[g,y,x]+vy*tau[g]
                if u<0 or v<0 or u>=n-1 or v>=n-1: continue
                i=int(u); j=int(v); a=u-i; b=v-j; c00=(1-a)*(1-b); c10=a*(1-b); c01=(1-a)*b; c11=a*b
                s+=c00*N[g,j,i]+c10*N[g,j,i+1]+c01*N[g,j+1,i]+c11*N[g,j+1,i+1]; d+=c00*D[g,j,i]+c10*D[g,j,i+1]+c01*D[g,j+1,i]+c11*D[g,j+1,i+1]
            if d<=dmin: continue
            z=s/np.sqrt(d)
            if z>best[y,x]: best[y,x]=z; bd[y,x]=s/d; bi[y,x]=idx
def base(js,t0=None):
    F0=fits('sw'); N=[];D=[];t=[]
    for j in js: z=np.load(H+'os/%02d.npz'%j); N.append(z['N']); D.append(z['D']); t.append(float(z['t']))
    t=np.array(t); t0=t0 or t.mean(); n=N[0].shape[0]; q,m,o,cam,T,co=setup('sw',js[len(js)//2],F0); cen=q['cen'][js[len(js)//2]]; Y,X=np.mgrid[:n,:n].astype('f8'); a,l=pix2orb(o,cam,cen,X,Y); a=np.where(a>60000,a,np.nan); nn=meanmotion(a); PX=[];PY=[]; te=o.emit(o.t0)
    for g,j in enumerate(js):
        q,m,o2,cam,T,co=setup('sw',j,F0); th=l+nn*(o2.emit(t[g])-te)*86400; rr=np.empty((3,n*n)); c,s=(a*np.cos(th)).ravel(),(a*np.sin(th)).ravel()
        for i in range(3): rr[i]=c*E1[i]+s*E2[i]
        xi,eta=o2.proj(rr); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); PX.append(x.reshape(n,n).astype('f4')); PY.append(y.reshape(n,n).astype('f4'))
    return np.array(N),np.array(D),np.array(PX),np.array(PY),t,a,l,o,te
def spin(v): return v
if __name__=='__main__':
    v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); t0=time.time(); N,D,PX,PY,t,a,l,o,te=base(js); E=len(js); n=N.shape[1]; print('base %.0f s'%(time.time()-t0),flush=True)
    # per-exposure noise scaling from the stacks themselves, smooth in blocks
    for g in range(E):
        z=N[g]/np.sqrt(np.maximum(D[g],1e-9)); ok=D[g]>0.3*np.median(D[g]); s=1.4826*np.median(np.abs(z[ok])); N[g]/=s*s; D[g]/=s*s; bad=~ok; N[g][bad]=0; D[g][bad]=0
    tau=(t-t.mean())/(np.ptp(t)/2); dmin=0.35*np.median(D.sum(0)); Rv=float(sys.argv[2]) if len(sys.argv)>2 else 5.; st=1.0; V=[(0.,0.)]+[(i*st,k*st) for i in range(-9,10) for k in range(-9,10) if 0<np.hypot(i,k)*st<=Rv]; print('velocity offsets',len(V),'arc h %.2f'%(np.ptp(t)*24)); R={}
    for tag,VV in (('circular',V[:1]),('general',V)):
        best=np.full((n,n),-9.,'f4'); bd=np.zeros((n,n),'f4'); bi=np.zeros((n,n),'i4')
        for i,(vx,vy) in enumerate(VV): link(N,D,PX,PY,tau,vx,vy,best,bd,bi,i,0,dmin)
        ok=(best>-8)&(a>125000); s=1.4826*np.median(np.abs(best[ok])) if tag=='circular' else 1.; 
        if tag=='circular': sc=s
        Z=best/sc; R[tag]=(Z,bd,bi); m=(Z==maximum_filter(Z,9))&ok&(Z>4.6 if tag=='circular' else Z>5.6); iy,ix=np.nonzero(m); od=np.argsort(-Z[iy,ix])[:22]; print(tag,'scale %.3f'%sc,'cells %d'%ok.sum(),'peaks %d'%len(iy),'%.0f s'%(time.time()-t0)); jm=js[E//2]; F0=fits('sw'); q,mm,oo,cam,T,co=setup('sw',jm,F0)
        bm={}
        for k,num in BIG.items(): xi,eta=oo.proj(mv(num,oo.emit(np.array([oo.t0])))); x,y=cam.sky2pix(xi,eta,*q['cen'][jm]); bm[k]=(float(x[0]),float(y[0]))
        for i in od: 
            y,x=iy[i],ix[i]; nr=min(bm,key=lambda k:np.hypot(bm[k][0]-x,bm[k][1]-y)); print('  Z %.2f flux %.2f (3-sum/3 units) x %d y %d a %.0f lon %.2f dv %s  nearest %s %.0f px'%(Z[y,x],bd[y,x],x,y,a[y,x],np.degrees(l[y,x])%360,V[bi[y,x]],nr,np.hypot(bm[nr][0]-x,bm[nr][1]-y)))
    for lo,hi in ((130,160),(160,200),(200,250),(250,300),(300,350),(350,400),(400,450),(450,520),(520,620)):
        k=(a>lo*1e3)&(a<hi*1e3)&(R['circular'][0]>-8); d=D.sum(0)[k]; 
        if k.sum()>1000: print('a %d-%d thousand km: coverage %.2f, 5-sigma flux %.2f DN/group'%(lo,hi,k.sum()/max(((a>lo*1e3)&(a<hi*1e3)).sum(),1),5*sc/np.sqrt(np.median(d))))
    np.savez(O+'outer4_v%d.npz'%v,Zc=R['circular'][0],Zg=R['general'][0],fc=R['circular'][1],fg=R['general'][1],ig=R['general'][2],V=np.array(V),a=a.astype('f4'),l=l.astype('f4'),t=t,sc=sc)
