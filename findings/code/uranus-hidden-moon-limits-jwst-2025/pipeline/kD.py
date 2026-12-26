"""matched-filter maps of residuals: forward, reversed, and wrong speeds. usage: kD.py tag j... ; tag 'base', 'orig', or 'b0'..'b3' (fake batches)"""
from klib import *; from psearch import polar,stamptab,geotab; import numba as nb
AG=np.arange(41000.,54501.,50.); NL=1800; LG=np.arange(NL)*360./NL; OFFS=[('f',1,0.),('r',-1,0.),('m30',1,-30.),('m20',1,-20.),('p20',1,20.),('p30',1,30.)]
@nb.njit(parallel=True,fastmath=True)
def osum(P,tg,rate,LG,out):
    na,nl=out.shape; nt=len(tg); NT=P.shape[2]-1
    for ia in nb.prange(na):
        for il in range(nl):
            v=0.
            for k in range(nt):
                u=((LG[il]+rate[ia]*tg[k])%360.)/360.*NT; i=int(u); f=u-i; v+=P[k,ia,i]*(1-f)+P[k,ia,i+1]*f
            out[ia,il]+=v
def domap(e,r,T,only=None):
    cu=np.zeros((90,351,351),'f4'); cu[:,e.z]=r*e.w[None]; W=np.zeros((1,351,351),'f4'); W[0][e.z]=e.w; x,y,tg,co=geotab(e.j,ag=AG); x=x.astype('f4'); y=y.astype('f4'); P=np.zeros((90,)+x.shape,'f4'); polar(cu,T,x,y,co,P); P1=np.zeros((1,)+x.shape,'f4'); polar(W,T**2,x,y,co.mean(0)[None],P1); P1=np.repeat(P1,90,0); n0=np.degrees(meanmotion(AG))*86400; o={}
    for nm,s,d in OFFS:
        if only and nm not in only: continue
        N=np.zeros((len(AG),NL)); D=np.zeros_like(N); osum(P,tg,s*n0+d,LG,N); osum(P1,tg,s*n0+d,LG,D); o['N'+nm]=N.astype('f4'); o['D'+nm]=D.astype('f4')
    return o
if __name__=='__main__':
    tag=sys.argv[1]
    for j in [int(a) for a in sys.argv[2:]]:
        t=time.time(); e=Exp(j); sp,spn=specials(e); B=e.BW/np.maximum(e.w,1e-12)[:,None]; T=stamptab(e.EP)
        if tag=='base': Z=cleanZ(e); u=np.load(KD+'u_v%d.npz'%e.v)['u1']
        elif tag=='orig': Z=e.d['Z']; u=np.load(KD+'u_v%d.npz'%e.v)['u0']
        else: q=np.load(KD+'z_%s_%02d.npz'%(tag,j)); Z=q['Z'].astype('f4'); c=np.load(KD+'em_%s_%02d.npz'%(tag,j)); Z[:,c['Pb']]+=c['dZ']; u=np.load(KD+'uf_%s_v%d.npz'%(tag,e.v))['u']
        r=Z-model(e,u,Z@e.QW,sp,spn,B); r-=r.mean(0); ok=e.w>0; o=domap(e,r,T,None if tag in('base','orig') else ('f',)); np.savez(KD+'m_%s_%02d.npz'%(tag,j),**o); c2=(r**2).sum(0)*e.w/89
        if tag=='base': np.savez(KD+'res_%02d.npz'%j,r=r.astype('f2'))
        print(tag,j,'chi2/dof %.4f'%c2[ok].mean(),'%.0f s'%(time.time()-t),flush=True)
