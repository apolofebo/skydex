"""fake moons added to the raw group differences (before the static scene, group medians and cosmic-ray clipping), then the same reduction"""
import sys; sys.path.insert(0,'work/wD'); from cfg import *; from pass2 import *
def batch(k):
    """list of (index in gridsrc, flux DN) for batch k: radii 1500 km apart at longitudes 40 and 220, plus the predicted radii at 130 and 310"""
    g=gridsrc(); L=[]; ra=np.arange(41000.,54501.,150.); fl=[6.,10.,16.][k%3]
    for i,(a,l) in enumerate(g):
        if i<2*len(ra): 
            q=int(round((a-41000)/150)); off=(3*k+ (5 if l>100 else 0))%10
            if q%10==off: L.append((i,fl))
        elif l in (130.,310.):
            pick={130.:(44825.,47476.),310.:(45738.,47776.)}[l] if k%2==0 else {130.:(45738.,47876.),310.:(44825.,47376.)}[l]
            if a in pick: L.append((i,fl))
    return L
def injector(j,L):
    G=setup('sw',j); q,m,o,cam,T,co=G; EP=np.load(O+'epsf_sw2_v%d.npy'%visit(j)); g=gridsrc()
    def f(jj,shape,h=25,c0=640):
        M=np.zeros(shape,'f4'); te=(o.emit(T.ravel())-q['epoch'])*86400
        for i,fl in L:
            a,l=g[i]; rv=orbit(np.array([a,np.radians(l),0,0,0,0.]),te); xi,eta=o.proj(rv); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); x=x-co[...,0].ravel(); y=y-co[...,1].ravel()
            for k in range(len(x)): ix,iy=int(round(x[k])),int(round(y[k])); M[k][iy-h-c0:iy+h+1-c0,ix-h-c0:ix+h+1-c0]+=fl*stampP(EP,x[k]-ix,y[k]-iy,h)
        return M
    return f
if __name__=='__main__':
    ks=[int(a) for a in sys.argv[1].split(',')]; fx=pickle.load(open(O+'flux_p4.pkl','rb'))
    for j in [int(a) for a in sys.argv[2:]]:
        t=time.time(); v=visit(j); EP=np.load(O+'epsf_sw2_v%d.npy'%v); dc=pickle.load(open(O+'decomp_v%d.pkl'%v,'rb')); d0=np.load(WD+'r%02d.npz'%j); d={k:d0[k] for k in ('w','z','S','tg')}; z=d['z']; w=d['w']; E=setupexp(j,nl=1440,amin=AMIN,amax=AMAX); B=fullbasis(E,z); Q=nuis(d['S'],E['a'],E['l'],z).astype('f4'); BW=B*w[:,None]; QW=Q*w[:,None]; Gn=BW.T@Q; Nn=(QW.T@Q).astype('f8'); Ni=np.linalg.inv(Nn+np.diag(1e-7*np.diag(Nn)))
        zi=np.full(351*351,-1); zi[np.flatnonzero(z)]=np.arange(z.sum()); zi=zi.reshape(351,351); Gm=setup('sw',j); npix=int(z.sum()); sp=specimgs(j,v,Gm,EP,zi,npix); gs=gridsrc(); src=[srcimg(j,Gm,[a,np.radians(l),0,0,0,0],EP,zi,npix).tocsr() for a,l in gs]; nns=[]
        for s in sp+src: q=s.tocsr()@QW; nns.append(q-q.mean(0))
        out={}
        for k in ks:
            r,S,p=cut(j,fx,dc,inject=injector(j,batch(k))); Y=r[:,z]; ok=np.isfinite(Y); mu=np.nanmean(Y,0); Z=np.where(ok,Y-mu,0).astype('f4'); ZW=Z*w[None]; b=Z@BW; bn=Z@QW; bs=b-(bn@Ni@Gn.T).astype('f4'); D=[float(s.tocsr().multiply(ZW).sum())-np.einsum('ij,jk,ik',nn,Ni,bn) for s,nn in zip(sp+src,nns)]; out['b%d'%k]=bs; out['SD%d'%k]=np.array(D[:len(sp)]); out['GD%d'%k]=np.array(D[len(sp):])
        np.savez(WD+'i%02d.npz'%j,**out); print(j,'%.0f s'%(time.time()-t),flush=True)
