"""separate moving extended light: wide PSFs of the five large moons, sky background (stars, galaxies), static remainder; group level, inner field"""
import sys,numpy as np,os,time
sys.path.insert(0,os.path.expanduser('work/code')); from epsf import *; from prep import subtract,c0; from major import mv
import numba as nb
BIG=dict(Miranda=705,Ariel=701,Umbriel=702,Titania=703,Oberon=704)
@nb.njit(parallel=True,cache=True)
def accum(r,w,Sx,Bg,xm,ym,ex,gx0,gy0,ng,ov,clip,rin,nthr):
    """clipped weighted mean of r-S in the frame moving with (xm,ym); returns num,den"""
    Q,n,_=r.shape; num=np.zeros((nthr,ng,ng),np.float32); den=np.zeros((nthr,ng,ng),np.float32)
    for th in nb.prange(nthr):
        for q in range(th,Q,nthr):
            e=ex[q]
            for y in range(n):
                v=(y-ym[q]-gy0)*ov; j=int(np.floor(v+0.5))
                if j<0 or j>=ng: continue
                for x in range(n):
                    u=(x-xm[q]-gx0)*ov; i=int(np.floor(u+0.5))
                    if i<0 or i>=ng: continue
                    ww=w[e,y,x]
                    if ww<=0: continue
                    z=r[q,y,x]-Sx[e,y,x]
                    if r[q,y,x]==0: continue
                    dv=z-Bg[j,i]
                    if clip>0 and dv*dv*ww>clip*clip and (x-xm[q])**2+(y-ym[q])**2>rin*rin: continue
                    num[th,j,i]+=z*ww; den[th,j,i]+=ww
    return num,den
@nb.njit(parallel=True,cache=True)
def addmodel(r,M,xm,ym,gx0,gy0,ov,sgn):
    Q,n,_=r.shape; ng=M.shape[0]
    for q in nb.prange(Q):
        for y in range(n):
            v=(y-ym[q]-gy0)*ov; j=int(np.floor(v)); fy=v-j
            if j<0 or j>=ng-1: continue
            for x in range(n):
                if r[q,y,x]==0: continue
                u=(x-xm[q]-gx0)*ov; i=int(np.floor(u)); fx=u-i
                if i<0 or i>=ng-1: continue
                r[q,y,x]+=sgn*((1-fy)*((1-fx)*M[j,i]+fx*M[j,i+1])+fy*((1-fx)*M[j+1,i]+fx*M[j+1,i+1]))
@nb.njit(parallel=True,cache=True)
def medE(r,ex,E):
    Q,n,_=r.shape; o=np.zeros((E,n,n),np.float32)
    for y in nb.prange(n):
        for e in range(E):
            s=np.where(ex==e)[0]
            for x in range(n):
                v=r[s[0]:s[-1]+1,y,x].copy(); v=v[v!=0]
                if v.size>9: o[e,y,x]=np.median(v)
    return o
class Comp:
    def __init__(s,name,x,y,n,ov=2):
        s.name=name; s.x=x-c0; s.y=y-c0; s.ov=ov; s.gx0=np.floor(-s.x.max())-2; s.gy0=np.floor(-s.y.max())-2; s.ng=int(max(n+np.ptp(s.x),n+np.ptp(s.y))+6)*ov; s.M=np.zeros((s.ng,s.ng),'f4')
def tracks(js):
    F=fits('sw'); q=F[visit(js[0])]; T0=None; tr={k:([],[]) for k in list(BIG)+['sky']}; ex=[]
    for g,j in enumerate(js):
        q,m,o,cam,T,co=setup('sw',j,F); t=T.ravel(); cen=q['cen'][j]; dx,dy=co[...,0].ravel(),co[...,1].ravel(); ex+= [g]*t.size
        for k,n in BIG.items(): xi,eta=o.proj(mv(n,o.emit(t))); x,y=cam.sky2pix(xi,eta,*cen); tr[k][0].append(x-dx); tr[k][1].append(y-dy)
        # fixed sky direction: Uranus direction at the visit reference time
        rh=[]; 
        for tt in t:
            p=o.p+o.v*(tt-o.t0)*86400; v=uranus(tdb(tt)-o.lt/86400)-p; rh.append(v/np.linalg.norm(v))
        rh=np.array(rh)
        if T0 is None: T0=rh[0]
        d=(T0[None]-rh); xi,eta=d@o.P*ARC,d@o.Q*ARC; x,y=cam.sky2pix(xi,eta,*cen); tr['sky'][0].append(x-dx); tr['sky'][1].append(y-dy)
    return {k:(np.concatenate(a),np.concatenate(b)) for k,(a,b) in tr.items()},np.array(ex)
def run(js,niter=3,verbose=True):
    from scipy.ndimage import gaussian_filter
    t0=time.time(); tr,ex=tracks(js); EP=np.load(O+'epsf_sw.npy'); r=np.concatenate([np.load(H+'res/sw_%02d.npy'%j) for j in js]); n=r.shape[1]; E=len(js)
    pred=np.array([np.load(H+'res/sw_%02d_s.npz'%j)['pred'] for j in js]); w=np.where(np.isfinite(pred),1/pred**2,0).astype('f4')
    print('loaded %.0f s'%(time.time()-t0),r.shape,flush=True); fx={}
    for g,j in enumerate(js):
        q,m,o,cam,T,co=setup('sw',j); s=slice(g*90,(g+1)*90); a=r[s]
        for nme in ('Puck','Portia','Juliet','Belinda','Cressida','Desdemona','Rosalind','Bianca','Mab','Cupid'): x,y=moontrack(q,o,cam,T,co,j,nme); fx[(j,nme)]=float(subtract(a,pred[g],x,y,EP))
    print('small moons subtracted %.0f s'%(time.time()-t0),flush=True)
    C=[]
    for k in list(BIG)+['sky']:
        x,y=tr[k]; dist=np.hypot(np.clip(x,640,1400)-x,np.clip(y,640,1400)-y).min(); c=Comp(k,x,y,n); C.append(c)
        if verbose: print(k,'motion px %.1f %.1f'%(np.ptp(x),np.ptp(y)),'min distance to field %.0f'%dist,'grid',c.ng)
    S=np.zeros((E,n,n),'f4')
    for it in range(niter):
        for c in C:
            if it>0: addmodel(r,c.M,c.x,c.y,c.gx0,c.gy0,c.ov,1.0)
            rin=60. if c.name=='Miranda' else 0.
            num,den=accum(r,w,S,c.M,c.x,c.y,ex,c.gx0,c.gy0,c.ng,c.ov,6.0 if it==0 else 4.0,rin,4); num,den=num.sum(0),den.sum(0)
            sm=0.6; M=gaussian_filter(num,sm)/np.maximum(gaussian_filter(den,sm),1e-6); M[gaussian_filter(den,sm)<1e-4]=0
            c.M=M.astype('f4'); c.den=den; addmodel(r,c.M,c.x,c.y,c.gx0,c.gy0,c.ov,-1.0)
        S1=medE(r,ex,E); S=S1
        print('iter',it,'%.0f s'%(time.time()-t0),{c.name:round(float(np.percentile(np.abs(c.M[c.den>0]),99)),2) for c in C},'S rms %.2f'%(1.4826*np.median(abs(S[w>0]))),flush=True)
    for q in range(len(r)): z=r[q]!=0; r[q]-=np.where(z,S[ex[q]],0)
    return r,ex,pred,C,tr,fx
if __name__=='__main__':
    v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); r,ex,pred,C,tr,fx=run(js); os.makedirs(H+'clean',exist_ok=True)
    for g,j in enumerate(js): np.save(H+'clean/%02d.npy'%j,r[g*90:(g+1)*90])
    import pickle; pickle.dump(dict(tr=tr,fx=fx,M={c.name:(c.M,c.gx0,c.gy0,c.ov) for c in C}),open(O+'decomp_v%d.pkl'%v,'wb'))
