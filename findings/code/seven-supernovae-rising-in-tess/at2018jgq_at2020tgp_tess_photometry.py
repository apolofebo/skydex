"""AT 2018jgq and AT 2020tgp: TESS brightness by fitting the shape of a star to the difference to a quiet mean image, in one-hour steps, and the same at comparison places.
Input: NAME_sS.npz with t (BTJD), F (pixels around the place) and xy (place in pixels), cut out of the public TESS images. AT 2018jgq: sector 5, quiet days 1438 to 1439.2, half=4, quad=False; AT 2020tgp: sectors 29 and 30, quiet days 2088.2 to 2088.9 and 2138 to 2143, half=4, quad=False"""
import numpy as np
from scipy.special import erf
e=lambda a,s:.5*(1+erf(a/np.sqrt(2)/s)); gs=lambda xx,yy,cx,cy,s:(e(xx-cx+.5,s)-e(xx-cx-.5,s))*(e(yy-cy+.5,s)-e(yy-cy-.5,s))
def psf(xx,yy,cx,cy): return .52*gs(xx,yy,cx,cy,.45)+.48*gs(xx,yy,cx,cy,1.15)
def lc(obj,s,qw,off=(0,0),half=5,quad=True,seed=2,nk=80,gradon=True):
    z=np.load(f'{obj}_s{s}.npz'); t,C,xy=z['t'],z['F'].astype(float),z['xy']; n=C.shape[1]; yy,xx=np.mgrid[:n,:n].astype(float); sky=np.median(C.reshape(len(C),-1),1)
    q=(t>qw[0])&(t<qw[1])&(sky<np.percentile(sky,20)*1.2+3); ref=np.median(C[q],0); D=C-ref; gy,gx=np.gradient(ref); cx,cy=xy+np.array(off)
    # weights from quiet scatter
    sc=1.48*np.median(abs(D[q]-np.median(D[q],0)),0); wtm=1/np.sqrt(sc**2+.15**2+(.004*np.clip(ref-np.median(ref),0,None))**2)
    def fit(a,b):
        m=(abs(xx-a)<=half)&(abs(yy-b)<=half); u,v=(xx[m]-a)/half,(yy[m]-b)/half
        X=[psf(xx,yy,a,b)[m],np.ones(m.sum()),u,v]+([u*u,u*v,v*v] if quad else [])+([gx[m],gy[m]] if gradon else []); w=wtm[m]; return (np.linalg.pinv(np.stack(X,-1)*w[:,None])@(D[:,m]*w).T)[0]
    L=fit(cx,cy); rng=np.random.default_rng(seed); K=[]; lim=ref[int(round(cy))-1:int(round(cy))+2,int(round(cx))-1:int(round(cx))+2].max()
    for _ in range(6000):
        if len(K)>=nk: break
        a,b=rng.uniform(2.5,n-3.5,2)
        if np.hypot(a-cx,b-cy)<3.5 or ref[int(round(b))-1:int(round(b))+2,int(round(a))-1:int(round(a))+2].max()>lim*1.05: continue
        K.append(fit(a,b))
    return t,L,np.array(K),sky,D,ref,xy
def tab(t,L,K,sky,lo,hi,st):
    for d in np.arange(lo,hi,st):
        m=(t>=d)&(t<d+st)
        if m.sum()<1: continue
        c=np.median(K[:,m],1); print(f"  {t[m].mean():.2f} n{m.sum():2d} {np.median(L[m]):6.2f}  ctl {np.median(c):5.2f} +- {1.48*np.median(abs(c-np.median(c))):.2f}  sky {np.median(sky[m]):.0f}")
