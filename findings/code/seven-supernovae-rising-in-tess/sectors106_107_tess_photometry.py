"""TESS light curves in 30-minute steps by three methods, for the target, 20 places without a source and seven places beside the bright star nearby.
A fit of the star shape plus tilted sky and shift terms; B aperture of 3 x 3 pixels minus a ring; C the reference image matched by a 3 x 3 kernel and subtracted.
Input: cut/NAME_sSSSS.npz (sectors106_107_tess_pixels.py); gaia_NAME.tsv = Gaia DR3 stars around the place (RA, Dec, separation, G, BP-RP).
Output: three_NAME_S.npz (all places) and lc_NAME_S.csv (the tables at2026vfv_tess_sector106.csv and at2026ymf_tess_sector106.csv are cut from these)"""
import numpy as np,warnings; warnings.filterwarnings('ignore')
from scipy.special import erf; from astropy.io import fits; from astropy.wcs import WCS
D='.'
def psf(n,x,y,s=.75):
    g=np.arange(n); e=lambda c:.5*(erf((g+.5-c)/s/2**.5)-erf((g-.5-c)/s/2**.5)); return np.outer(e(y),e(x))
def load(nm,s,dt=1/48.):
    z=np.load(f'{D}/cut/{nm}_s{s:04d}.npz'); F,t,q=z['F'],z['t'],z['q']; ok=(t>0)&(q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0)
    F,t=F[ok].astype(float),t[ok]; k=np.floor(t/dt).astype(int); T,G,N,S=[],[],[],[]
    for j in np.unique(k):
        m=k==j; f=F[m]
        if len(f)<3: continue
        med=np.median(f,0); sd=1.4826*np.median(abs(f-med),0)+1e-3; c=abs(f-med)<4*sd+.5; G.append((f*c).sum(0)/np.maximum(c.sum(0),1)); T.append(t[m].mean()); N.append(m.sum()); S.append(sd)
    h=fits.Header.fromstring(str(z['wcs'])); return dict(t=np.array(T),F=np.array(G),n=np.array(N),x=float(z['x']),y=float(z['y']),c0=int(z['c0']),r0=int(z['r0']),w=WCS(h),tq=z['t'],q=q)
def design(n,x,y,ref,R,s=.75,jit=True,poly=1):
    yy,xx=np.mgrid[:n,:n]; m=np.hypot(xx-x,yy-y)<R; u,v=(xx-x)/R,(yy-y)/R; L=[psf(n,x,y,s),np.ones((n,n))]
    for a in range(1,poly+1): L+=[u**(a-b)*v**b for b in range(a+1)]
    if jit: gy,gx=np.gradient(ref); L+=[gx,gy]
    A=np.stack([q[m] for q in L],1); return m,np.linalg.pinv(A),A
def lc(F,ref,x,y,R=4.5,**k):
    m,P,A=design(F.shape[1],x,y,ref,R,**k); I=(F-ref)[:,m]; c=I@P.T; r=I-c@A.T; return c[:,0],r.std(1),c
from multiprocessing import Pool
QU={('vfv',104):(4195,4204),('vfv',105):(4226.5,4231.5),('vfv',106):(4236.2,4240.0),('vfv',107):(4284,4290.5),('ymf',104):(4195,4204),('ymf',105):(4226.5,4231.5),('ymf',106):(4250.9,4259.5),('ymf',107):(4287.5,4290.6),
}
SG=.70
def stars(nm,z,n):
    G=[q.split('\t') for q in open(f'gaia_{nm}.tsv') if q[:1].isdigit()]; g=np.array([[float(q[0]),float(q[1]),float(q[3])] for q in G]); X,Y=z['w'].all_world2pix(g[:,0],g[:,1],0); return X-z['c0'],Y-z['r0'],g[:,2]
def job(a):
    nm,s=a; z=load(nm,s); t,F=z['t'],z['F']; n=F.shape[1]; q=QU[a]; ref=np.median(F[(t>q[0])&(t<q[1])],0); x0,y0=z['x'],z['y']; yy,xx=np.mgrid[:n,:n]; bg=np.median(F.reshape(len(F),-1),1)
    X,Y,G=stars(nm,z,n); c=ref-np.median(ref)
    # control places
    b3=lambda x,y:c[int(round(y))-1:int(round(y))+2,int(round(x))-1:int(round(x))+2]; tg=b3(x0,y0).sum(); L=[]
    for r in np.arange(4.5,16,.5):
        for th in np.arange(0,2*np.pi,.7/r*2):
            x,y=x0+r*np.cos(th),y0+r*np.sin(th)
            if 5<x<n-6 and 5<y<n-6 and np.hypot(X[G<15]-x,Y[G<15]-y).min(initial=99)>2.2 and b3(x,y).max()<80: L.append((abs(np.log((max(b3(x,y).sum(),0)+20)/(max(tg,0)+20))),x,y))
    L.sort(); C=[]
    for l,x,y in L:
        if all(np.hypot(x-a,y-b)>2.2 for a,b in C): C.append((x,y))
        if len(C)==20: break
    # beside the bright star near the target: same distance, other angles
    i=np.argmin(np.where(G<16,np.hypot(X-x0,Y-y0),99)); d=np.hypot(X[i]-x0,Y[i]-y0); S=[]
    if d<5:
        t0=np.arctan2(y0-Y[i],x0-X[i])
        for dt in (.4,.6,.8,1.,1.2,1.4,1.6): S.append((X[i]+d*np.cos(t0+dt*np.pi),Y[i]+d*np.sin(t0+dt*np.pi)))
    PL=[(x0,y0)]+C+S; info='%s S%d frames %d; brightest near star G %.1f at %.2f px; target 3x3 %.0f, controls 3x3 %s'%(nm,s,len(t),G[i],d,tg,np.round([b3(*p).sum() for p in C]).astype(int).tolist())
    free=c<np.percentile(c,45); R=np.zeros((3,len(PL),len(t)))
    for j,(x,y) in enumerate(PL):
        R[0,j]=lc(F,ref,x,y,4.5,s=SG)[0]
        m3=np.zeros((n,n),bool); m3[int(round(y))-1:int(round(y))+2,int(round(x))-1:int(round(x))+2]=1; an=free&(np.hypot(xx-x,yy-y)>3)&(np.hypot(xx-x,yy-y)<9); I=F-ref; R[1,j]=(I[:,m3]-np.median(I[:,an],1)[:,None]).sum(1)/psf(n,x,y,SG)[m3].sum()
    # C
    sh=[np.roll(np.roll(ref,a,0),b,1) for a in (-1,0,1) for b in (-1,0,1)]; u,v=(xx-20)/20,(yy-20)/20; B=sh+[np.ones((n,n)),u,v,u*u,u*v,v*v]; A=np.stack([b.ravel() for b in B],1); edge=(xx>1)&(xx<n-2)&(yy>1)&(yy<n-2)
    W=1/np.sqrt(4+.02*np.maximum(c,0)+(.004*np.maximum(c,0))**2); g=(edge&(np.hypot(xx-x0,yy-y0)>1.9)&(c<3000)).ravel(); Aw=(A*W.ravel()[:,None])[g]; Pi=np.linalg.pinv(Aw); Fr=F.reshape(len(F),-1); co=(Fr*W.ravel())[:,g]@Pi.T; D=(Fr-co@A.T).reshape(F.shape)
    for j,(x,y) in enumerate(PL):
        # small local fit: PSF + constant
        R[2,j]=lc(D,np.zeros((n,n)),x,y,3.2,s=SG,jit=False,poly=1)[0]
    drift=co[:,:9]@np.array([[b,a] for a in (-1,0,1) for b in (-1,0,1)]); np.savez(f'three_{nm}_{s}.npz',t=t,R=R,bg=bg,PL=np.array(PL),nc=len(C),ns=len(S),drift=drift,D=D.astype('f4'),ref=ref); return info
J=[(a,b) for b in (106,107,105,104) for a in ('vfv','ymf')]
if __name__=='__main__':
    with Pool(6) as p:
        for r in p.imap(job,J): print(r,flush=True)
    for nm in ('vfv','ymf'):
        for s in (104,105,106,107):
            z=np.load(f'three_{nm}_{s}.npz'); R=z['R']; nc=int(z['nc']); cs=1.4826*np.median(abs(R[:,1:1+nc]-np.median(R[:,1:1+nc],1)[:,None]),1); np.savetxt(f'lc_{nm}_{s}.csv',np.c_[z['t'],R[:,0].T,np.median(R[:,1:1+nc],1).T,cs.T,z['bg']],fmt='%.5f',delimiter=',',header='btjd,A,B,C,ctrlmedA,ctrlmedB,ctrlmedC,ctrlsdA,ctrlsdB,ctrlsdC,bg',comments='')
