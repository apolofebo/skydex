"""cleaned second-pass residuals -> F planes and information maps; masks only the cores that cannot be modelled"""
import sys; import os
sys.path.insert(0,os.path.expanduser('work/code')); import prep2; from prep2 import *
prep2.RSM=dict(Puck=5.,Portia=4.5,Juliet=4.,Belinda=4.,Cressida=4.,Desdemona=4.,Rosalind=4.,Bianca=3.5)
def build4(j,r,EP=None,thr=5.0,mask=True,F0=None):
    F0=F0 or fits('sw'); q,m,o,cam,T,co=setup('sw',j,F0); z=np.load(H+'res2/%02d_s.npz'%j); S,pred=z['S'],z['pred']; n=r.shape[1]; fl,bp=flags(r,pred,thr=thr); Y,X=np.mgrid[:n,:n]; t=T.ravel()
    if mask:
        for k,num in BIGN.items():
            xi,eta=o.proj(mv(num,o.emit(t))); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); x=x-co[...,0].ravel()-c0; y=y-co[...,1].ravel()-c0; R=RCUT[k]
            for a in range(len(t)):
                if -R<x[a]<n+R and -R<y[a]<n+R: fl[a]|=(X-x[a])**2+(Y-y[a])**2<R*R
        for k,R in prep2.RSM.items():
            x,y=moontrack(q,o,cam,T,co,j,k); x=x-c0; y=y-c0
            for a in range(len(t)):
                i0,i1,j0,j1=int(x[a]-R),int(x[a]+R+2),int(y[a]-R),int(y[a]+R+2); s=(slice(max(j0,0),j1),slice(max(i0,0),i1)); fl[a][s]|=(X[s]-x[a])**2+(Y[s]-y[a])**2<R*R
    var=np.where(np.isfinite(S),np.clip(S,8,None)/G,np.nan).astype('f8'); e=np.empty(r.shape,'f4'); w=np.empty(r.shape,'f4'); cinv(r.astype('f4'),fl,var,RN2,r.shape[0]//9,9,e,w)
    EP=np.load(O+'epsf_sw2_v%d.npy'%visit(j)) if EP is None else EP; K=hpk(kernel(EP)).astype('f4'); F=convolve(e,K); K2=np.maximum(np.maximum(kernel(EP),0)*K,0).astype('f4'); ni=r.shape[0]//9; D=convolve(w.reshape(ni,9,n,n).mean(1).astype('f4'),K2)
    return F,D,dict(badpix=float(bp.mean()),flag=float(fl.mean()))
if __name__=='__main__':
    os.makedirs(H+'F2',exist_ok=True)
    for j in [int(a) for a in sys.argv[1:]]:
        t=time.time(); F,D,i=build4(j,np.load(H+'clean2/%02d.npy'%j)); np.save(H+'F2/%02d.npy'%j,F); np.save(H+'F2/D%02d.npy'%j,D); print(j,i,'%.0f s'%(time.time()-t),flush=True)
