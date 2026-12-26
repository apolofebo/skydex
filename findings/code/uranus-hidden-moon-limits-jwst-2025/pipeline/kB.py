"""fake moons in the raw group differences -> same cut -> flags against the clean baseline model -> projections"""
from klib import *; from red90 import cut
FK=fakes()
def injector(e,L):
    def f(jj,shape,h=25):
        M=np.zeros(shape,'f4')
        for p in L:
            x,y=fpath(e,p); fl=p['f']*U1[e.v]/U1[1]; x=x+205; y=y+205
            for k in range(90): ix,iy=int(round(x[k])),int(round(y[k])); M[k][iy-h:iy+h+1,ix-h:ix+h+1]+=fl*stampP(e.EP,x[k]-ix,y[k]-iy,h)
        return M
    return f
if __name__=='__main__':
    ks=[int(a) for a in sys.argv[1].split(',')]; fx=pickle.load(open(O+'flux_p4.pkl','rb'))
    for j in [int(a) for a in sys.argv[2:]]:
        t=time.time(); e=Exp(j); sp,spn=specials(e); B=e.BW/np.maximum(e.w,1e-12)[:,None]; u=np.load(KD+'u_v%d.npz'%e.v)['u1']; dc=pickle.load(open(O+'decomp_v%d.pkl'%e.v,'rb')); Zc=cleanZ(e); ok=e.w>0
        for k in ks:
            L=FK[k]; r,S,p=cut(j,fx,dc,inject=injector(e,L)); Y=r[:,e.z]; del r; g=np.isfinite(Y); mu=np.nanmean(Y,0); Z=np.where(g,Y-mu,0).astype('f4'); Z[:,~ok]=0; bn=Z@e.QW; M=model(e,u,bn,sp,spn,B); s=(Z-M)*np.sqrt(e.w)[None]; bad=(~g|(np.abs(s)>5))&ok[None]; Pb=np.flatnonzero(bad.any(0)); c=np.load(FD+'clean_C_%02d.npz'%j)
            im=[e.img(*fpath(e,q)) for q in L]; QG,GX,GG,GD=e.project(im,cross=False); GDc=np.array([float(x.multiply(Zc*e.w[None]).sum()) for x in im]); nn=np.stack([(lambda q:q-q.mean(0))(x@e.QW) for x in im])@e.Ni; bnc=Zc@e.QW; GDc-=np.einsum('itk,tk->i',nn,bnc); GDk=np.array([float(x.multiply(Z*e.w[None]).sum()) for x in im])-np.einsum('itk,tk->i',nn,bn); h,_=hvec(e,Z,sp,spn)
            np.savez(KD+'z_b%d_%02d.npz'%(k,j),Z=Z.astype('f2')); np.savez(KD+'p_b%d_%02d.npz'%(k,j),QG=QG,GX=GX,GG=GG,GDc=GDc,GDk=GDk,h=h,nn=nn,Pb=Pb,bad=bad[:,Pb],Zb=Z[:,Pb],Bb=B[Pb].astype('f2'),Qb=e.Q[Pb],wb=e.w[Pb],Gn=e.Gn,Ni=e.Ni,bn=bn,C=e.C.astype('f4'),S=e.S.astype('f4'),spb=np.array([x[:,Pb].toarray() for x in sp]),spm=np.array([np.asarray(x.mean(0)).ravel()[Pb] for x in sp]),spn=spn,imb=np.array([x[:,Pb].toarray() for x in im],'f2')); print(j,k,'flagged %d (clean run pixels %d vs %d)'%(bad.sum(),len(Pb),len(c['Pb'])),'%.0f s'%(time.time()-t),flush=True)
