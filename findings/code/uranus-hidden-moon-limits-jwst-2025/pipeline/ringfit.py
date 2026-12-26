"""forward model of the narrow rings: per-integration images -> brightness (and radial displacement) of every ring as Fourier series in longitude, separated with the measured PSF"""
import sys,os,time,pickle,numpy as np
sys.path.insert(0,os.path.expanduser('work/code')); from pass2 import *
from scipy import sparse
JD0=2446450.0   # TDB 1986 Jan 19 12:00 (French et al. 2024)
#        a        ae      w0       wdot       a sin i  node0    nodedot
RP={'6':(41837.092,42.499,181.657,2.7619579,44.643,89.727,-2.7565287),'5':(42234.893,80.237,176.819,2.6715756,40.951,296.068,-2.6663516),'4':(42571.124,45.347,255.880,2.5980293,23.413,336.828,-2.5932795),
 'alpha':(44718.473,33.916,206.074,2.1855003,12.005,203.837,-2.1813455),'beta':(45661.056,20.106,317.925,2.0308229,4.004,232.878,-2.0279790),'eta':(47176.0,0,0,0,0,0,0),'gamma':(47626.170,5.306,48.720,1.7514650,0,0,0),'delta':(48300.227,0,0,0,0,0,0),'lambda':(50026.557,0,0,0,0,0,0),'epsilon':(51149.279,405.894,307.076,1.3632575,0,0,0)}
RN=list(RP)
def ringpos(nme,lam,jd):
    a,ae,w0,wd,asi,n0,nd=RP[nme]; dt=jd-JD0; r=a-ae*np.cos(lam-np.radians(w0+wd*dt))-ae*ae/a*(-0.5+0.5*np.cos(2*(lam-np.radians(w0+wd*dt)))) ; z=asi*np.sin(lam-np.radians(n0+nd*dt)); return r,z
def ringpix(nme,lam,o,cam,cen,jd,dr=0.):
    r,z=ringpos(nme,lam,jd); r=r+dr; v=E1[:,None]*(r*np.cos(lam))+E2[:,None]*(r*np.sin(lam))+N[:,None]*z; xi,eta=o.proj(v); return cam.sky2pix(xi,eta,*cen)
def ringdata(j,fx,dc,c0=640,c1=1400):
    """mean group difference per integration with all moons removed, cosmic rays clipped; also static median and noise"""
    EP=np.load(O+'epsf_sw2_v%d.npy'%visit(j)); d=load('sw',j,c0,c1); ni,nk,n,_=d.shape; D=d.reshape(ni*nk,n,n); D-=smallmodel(D.shape,j,EP,fx); D-=bigmodel(D.shape,j,dc); s=slice(1020-640-175,1020-640+176); D=D[:,s,s].reshape(ni,nk,351,351); 
    S=med0(D.reshape(-1,351,351)); G=2.05; pred=np.sqrt(np.clip(S,5,None)/G+7.95**2)
    for k in range(nk): m=med0(np.ascontiguousarray(D[:,k])); D[:,k]-=m[None]-S[None]
    r=D-S[None,None]; bad=~(np.abs(r)<6*pred+0.08*np.abs(S)); r[bad]=np.nan; c=(~bad).sum(1); y=np.nansum(r,1)/np.maximum(c,1); y[c<3]=np.nan
    return y.astype('f4'),c.astype('u1'),S.astype('f4'),pred.astype('f4')
def psfmat(nme,EP,o,cam,cen,jd,lam,pix,dr=0.,HW2=25,c0=1020-175):
    """sparse (pixels x longitude) matrix: PSF images of unit sources on the ring"""
    x,y=ringpix(nme,lam,o,cam,cen,jd,dr); n=351; h=HW2; g=np.arange(-h,h+1); ix=np.rint(x).astype(int); iy=np.rint(y).astype(int); X,Y=np.meshgrid(g,g); rows=[];cols=[];vals=[]
    fx=(x-ix); fy=(y-iy); P=map_coordinates(EP,[((Y.ravel()[None]-fy[:,None])*OV+26*OV).ravel(),((X.ravel()[None]-fx[:,None])*OV+26*OV).ravel()],order=1,mode='constant').reshape(len(lam),-1)
    px=ix[:,None]+X.ravel()[None]-c0; py=iy[:,None]+Y.ravel()[None]-c0; ok=(px>=0)&(px<n)&(py>=0)&(py<n); k=pix[np.where(ok,py*n+px,0)]; ok&=k>=0; L=np.broadcast_to(np.arange(len(lam))[:,None],P.shape); return sparse.csr_matrix((P[ok],(k[ok],L[ok])),shape=(pix.max()+1,len(lam)))
from scipy.ndimage import map_coordinates
from outer3 import pix2orb
def setupexp(j,F0=None,nl=1440,amin=40200.,amax=53600.):
    q,m,o,cam,T,co=setup('sw',j,F0); cen=q['cen'][j]; EP=np.load(O+'epsf_sw2_v%d.npy'%visit(j)); jd=o.emit(o.t0); Y,X=np.mgrid[845:1196,845:1196].astype('f8'); a,l=pix2orb(o,cam,cen,X,Y); z=(a>amin)&(a<amax); pix=np.full(351*351,-1); pix[np.flatnonzero(z)]=np.arange(z.sum()); lam=(np.arange(nl)+.5)*2*np.pi/nl; P={r:psfmat(r,EP,o,cam,cen,jd,lam,pix) for r in RN}; return dict(q=q,o=o,cam=cam,T=T,co=co,cen=cen,EP=EP,jd=jd,z=z,pix=pix,lam=lam,P=P,a=a,l=l)
def harm(lam,M):
    m=np.arange(1,M+1); return np.concatenate([np.ones((len(lam),1)),np.cos(np.outer(lam,m)),np.sin(np.outer(lam,m))],1)
if __name__=='__main__':
    os.makedirs(H+'ring',exist_ok=True)
    for j in [int(a) for a in sys.argv[1:]]:
        t=time.time(); fx=pickle.load(open(O+'flux_p4.pkl','rb')); dc=pickle.load(open(O+'decomp_v%d.pkl'%visit(j),'rb')); y,c,S,p=ringdata(j,fx,dc); np.savez(H+'ring/%02d.npz'%j,y=y,c=c,S=S,pred=p); print(j,y.shape,'%.0f s'%(time.time()-t),flush=True)
