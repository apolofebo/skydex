"""SN 2019fmb: brightness in the public ZTF difference images.
Input: d_*.fits (difference images) and p_*.fits (their star shapes) from the ZTF archive at IRSA"""
import glob,numpy as np,warnings,sys; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
for f in sorted(glob.glob('d_*.fits')):
    h=fits.open(f); e=[x for x in h if x.data is not None and x.data.ndim==2][0]; H=e.header; D=e.data.astype(float); D[D<-9000]=np.nan; P=fits.getdata(f.replace('d_','p_')).astype(float); w=WCS(H); n=P.shape[0]//2
    zp=H.get('MAGZP') or H.get('MAGZPSCI'); jd=H.get('OBSJD'); 
    def ph(x,y,D=D):
        X,Y=int(round(x)),int(round(y)); r=5; b=(slice(Y-r,Y+r+1),slice(X-r,X+r+1)); yy,xx=np.mgrid[Y-r:Y+r+1,X-r:X+r+1]; p=map_coordinates(P/P.sum(),[n+yy-y,n+xx-x],order=3); d=D[b]
        if d.shape!=p.shape or not np.isfinite(d).all(): return np.nan
        A=np.column_stack([p.ravel(),np.ones(p.size)]); return np.linalg.lstsq(A,d.ravel(),rcond=None)[0][0]
    x,y=w.all_world2pix([[186.68196,56.07579]],0)[0]; F=ph(x,y); hx,hy=w.all_world2pix([[186.6833,56.0708]],0)[0]
    rng=np.random.default_rng(1); R=[ph(a,b) for a,b in zip(rng.uniform(8,D.shape[1]-9,400),rng.uniform(8,D.shape[0]-9,400)) if np.hypot(a-x,b-y)>12 and np.hypot(a-hx,b-hy)>15]; R=np.array(R); R=R[np.isfinite(R)]; s=1.4826*np.median(np.abs(R-np.median(R)))
    ring=np.array([ph(hx+(np.hypot(x-hx,y-hy))*np.cos(t),hy+np.hypot(x-hx,y-hy)*np.sin(t)) for t in np.arctan2(y-hy,x-hx)+np.radians([60,120,180,240,300])])
    m=zp-2.5*np.log10(F) if F>0 else np.nan
    print(f[2:-5],'JD',jd,'zp',zp,'flux %.1f +- %.1f (S/N %.1f)'%(F,s,F/s),'mag %.2f +- %.2f'%(m,1.086*s/abs(F)),'3sig limit %.2f'%(zp-2.5*np.log10(3*s)),'ring',np.round(ring,0),'uJy %.2f +- %.2f'%(3631e6*10**(-.4*zp)*F,3631e6*10**(-.4*zp)*s))
