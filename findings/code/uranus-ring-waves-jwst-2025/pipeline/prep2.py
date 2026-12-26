"""clean residuals -> flags, C^-1 weighting, matched filter: F planes and D maps"""
import sys,numpy as np,os,time,pickle
sys.path.insert(0,os.path.expanduser('work/code')); from epsf import *; from psum import cinv,convolve; from prep import stampP,kernel,G,RN2,c0; from major import mv
from scipy.ndimage import binary_dilation,gaussian_filter
BIGN=dict(Miranda=705,Ariel=701,Umbriel=702,Titania=703,Oberon=704); RCUT=dict(Miranda=26,Ariel=34,Umbriel=28,Titania=30,Oberon=30)
RSM=dict(Puck=7.,Portia=6.,Juliet=5.5,Belinda=5.,Cressida=5.,Desdemona=5.,Rosalind=5.,Bianca=4.5)
def hpk(K,s=5.0): return K-gaussian_filter(np.pad(K,20),s)[20:-20,20:-20]
def flags(r,pred,tr=None,small=None,thr=5.0):
    sn=r/pred[None]; sn[~np.isfinite(sn)]=0; bad=(r==0); fl=bad|(np.abs(sn)>thr); st=np.zeros((3,3,3),bool); st[1,1,:]=st[1,:,1]=True; fl|=binary_dilation(sn>9,st)
    fr=fl.mean(0); rm=np.sqrt(np.sum(np.where(fl,0,sn)**2,0)/np.maximum((~fl).sum(0),10)); badpix=(fr>0.25)|(rm>1.5); return fl|badpix[None],badpix
def build(j,r,F0=None,save=False,maskmoons=True,thr=5.0):
    F0=F0 or fits('sw'); q,m,o,cam,T,co=setup('sw',j,F0); z=np.load(H+'res/sw_%02d_s.npz'%j); S,pred=z['S'],z['pred']; n=r.shape[1]; fl,bp=flags(r,pred,thr=thr); Y,X=np.mgrid[:n,:n]
    if maskmoons:
        t=T.ravel()
        for k,num in BIGN.items():
            xi,eta=o.proj(mv(num,o.emit(t))); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); x=x-co[...,0].ravel()-c0; y=y-co[...,1].ravel()-c0; R=RCUT[k]
            for a in range(len(t)):
                if -R<x[a]<n+R and -R<y[a]<n+R: fl[a]|=(X-x[a])**2+(Y-y[a])**2<R*R
        for k,R in RSM.items():
            x,y=moontrack(q,o,cam,T,co,j,k); x=x-c0; y=y-c0
            for a in range(len(t)): 
                i0,i1,j0,j1=int(x[a]-R),int(x[a]+R+2),int(y[a]-R),int(y[a]+R+2); s=(slice(max(j0,0),j1),slice(max(i0,0),i1)); fl[a][s]|=(X[s]-x[a])**2+(Y[s]-y[a])**2<R*R
    var=np.where(np.isfinite(S),np.clip(S,8,None)/G,np.nan).astype('f8'); e=np.empty(r.shape,'f4'); w=np.empty(r.shape,'f4'); cinv(r.astype('f4'),fl,var,RN2,r.shape[0]//9,9,e,w)
    EP=np.load(O+'epsf_sw.npy'); K=hpk(kernel(EP)).astype('f4'); F=convolve(e,K); K2=np.maximum(kernel(EP),0)*K; K2=np.maximum(K2,0).astype('f4')
    # information map per integration group: keep per-integration maps where moons are masked
    ni=r.shape[0]//9; D=convolve(w.reshape(ni,9,n,n).mean(1).astype('f4'),K2)
    return F,D,dict(badpix=float(bp.mean()),flag=float(fl.mean()))
if __name__=='__main__':
    os.makedirs(H+'F',exist_ok=True)
    for j in [int(a) for a in sys.argv[1:]]:
        t=time.time(); F,D,i=build(j,np.load(H+'clean/%02d.npy'%j)); np.save(H+'F/%02d.npy'%j,F); np.save(H+'F/D%02d.npy'%j,D); print(j,i,'%.0f s'%(time.time()-t),flush=True)
