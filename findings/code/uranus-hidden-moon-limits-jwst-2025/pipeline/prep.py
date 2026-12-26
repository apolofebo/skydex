"""subtract known moons, flag cosmic rays, weight, matched-filter -> planes F and information maps D"""
import sys,numpy as np,os,time
sys.path.insert(0,os.path.expanduser('work/code')); from epsf import *; from psum import cinv,convolve
from scipy.ndimage import map_coordinates,binary_dilation,gaussian_filter
G=2.05; RN2=(7.95**2)/2; c0=640
def stampP(EP,fx,fy,h):
    """ePSF on integer grid for a source at fractional offset (fx,fy) from stamp centre"""
    X,Y=np.meshgrid(np.arange(-h,h+1.),np.arange(-h,h+1.)); return map_coordinates(EP,[(Y-fy)*OV+HW*OV,(X-fx)*OV+HW*OV],order=1,mode='constant')
def subtract(r,pred,x,y,EP,h=24,rc=3.0,groups=1):
    """fit one flux per exposure (robust) and subtract"""
    n=r.shape[1]; P=[];B=[];W=[];loc=[]
    for k in range(len(x)):
        ix,iy=int(round(x[k])),int(round(y[k])); a0,a1=iy-h-c0,iy+h+1-c0; b0,b1=ix-h-c0,ix+h+1-c0
        if a0<0 or b0<0 or a1>n or b1>n: loc.append(None); continue
        p=stampP(EP,x[k]-ix,y[k]-iy,h); loc.append((a0,a1,b0,b1,p)); s=slice(h-3,h+4); P.append(p[s,s]); B.append(r[k][a0:a1,b0:b1][s,s]); v=pred[a0:a1,b0:b1][s,s]; W.append(np.where(np.isfinite(v),1/v,0))
    if not P: return 0.
    P,B,W=np.array(P),np.array(B),np.array(W); f=np.sum(P*B*W*W)/np.sum(P*P*W*W)
    for it in range(4):
        z=np.abs(B-f*P)*W/np.sqrt(1+(0.06*f*P*W)**2); w=W/np.sqrt(1+(0.06*f*P*W)**2)*(z<4); f=np.sum(P*B*w*w)/np.sum(P*P*w*w)
    per=np.array([np.sum(P[k]*B[k]*w[k]**2)/max(np.sum(P[k]**2*w[k]**2),1e-12) for k in range(len(P))])
    i=0
    for k in range(len(x)):
        if loc[k] is None: continue
        a0,a1,b0,b1,p=loc[k]; q=k//9*9; fk=np.median(per[max(0,i-4):i+5]) if f>300 else f; r[k][a0:a1,b0:b1]-=fk*p; i+=1
    return f
def kernel(EP,h=6):
    """matched-filter kernel: ePSF averaged over pixel phase as seen through bilinear interpolation"""
    K=0
    for fx in (-.25,.25):
        for fy in (-.25,.25): K=K+stampP(EP,fx,fy,h)
    return K/4
def prep(j,moons=True,inject=None,save=True,sub_extra=()):
    ch='sw'; EP=np.load(O+'epsf_sw.npy'); q,m,o,cam,T,co=setup(ch,j); r=np.load(H+'res/%s_%02d.npy'%(ch,j)); z=np.load(H+'res/%s_%02d_s.npz'%(ch,j)); S,pred=z['S'],z['pred']; info={}
    if inject is not None: r=inject(j,r,q,o,cam,T,co,EP)
    order=[a for a in ('Puck','Portia','Juliet','Belinda','Cressida','Desdemona','Rosalind','Bianca','Mab','Cupid','Ophelia','Perdita','Cordelia') if a in q['orb']]
    if moons:
        for a in order: x,y=moontrack(q,o,cam,T,co,j,a); info[a]=float(subtract(r,pred,x,y,EP))
        for a in sub_extra: x,y=moontrack(q,o,cam,T,co,j,a); info[a]=float(subtract(r,pred,x,y,EP))
    bad=~np.isfinite(S)|(r==0); sn=r/pred[None]; sn[~np.isfinite(sn)]=0
    fl=bad|(sn>5.0)|(sn<-5.0); st=np.zeros((3,3,3),bool); st[1,1,:]=st[1,:,1]=True; fl|=binary_dilation(sn>9,st)
    # persistent bad pixels: too many flags or excess variance
    fr=fl.mean(0); rm=np.sqrt(np.mean(np.where(fl,0,sn)**2,0)/np.maximum(1-fr,.1)); badpix=(fr>0.15)|(rm>1.6); fl|=badpix[None]
    var=np.where(np.isfinite(S),np.clip(S,8,None)/G,np.nan).astype('f8')
    e=np.empty_like(r); w=np.empty_like(r); cinv(r,fl,var,RN2,r.shape[0]//9,9,e,w); K=kernel(EP).astype('f4')
    F=convolve(e,K); W=w.mean(0)[None]; D1=convolve(W.astype('f4'),(K**2))[0]
    info.update(badpix=float(badpix.mean()),crfrac=float(fl[:,~badpix].mean()))
    if save: np.save(H+'F/%02d.npy'%j,F); np.save(H+'F/D%02d.npy'%j,D1)
    return F,D1,info
if __name__=='__main__':
    import concurrent.futures as cf, numba; os.makedirs(H+'F',exist_ok=True)
    def g(j): t=time.time(); F,D,i=prep(j); return j,{k:round(v,4) for k,v in i.items()},time.time()-t
    for j in [int(a) for a in sys.argv[1:]]: print(*g(j),flush=True)
