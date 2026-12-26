import numpy as np, glob
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
P='data/prf/'
W='data'
RA,DE=37.7490,-79.2225
class Sec:
    def __init__(s,sec):
        f=glob.glob(W+'/cut/m_%03d/*.fits'%sec)[0]; h=fits.open(f); d=h[1].data; s.w=WCS(h[2].header); s.cam=h[0].header['CAMERA']; s.ccd=h[0].header['CCD']; s.sec=sec
        s.c0=h[1].header['1CRV4P']; s.r0=h[1].header['2CRV4P']; q=d['QUALITY']; F=d['FLUX'].astype(float); t=d['TIME']; ok=(q==0)&np.isfinite(t)&(t>0)&np.isfinite(F).all((1,2)); s.nraw=len(t)
        s.t=t[ok]; s.F=F[ok]; s.E=d['FLUX_ERR'][ok]; s.tc=d['TIMECORR'][ok]; s.ny,s.nx=F.shape[1:]; s.x,s.y=[float(v) for v in s.w.all_world2pix(RA,DE,0)]
        z=np.load(P+('prf_public_s0001.npz' if sec<4 else 'prf_public_s0004.npz')); g=z['prf'][s.cam-1,s.ccd-1]; R,C=z['rows'],z['cols']; r=s.r0+s.y; c=s.c0+s.x
        i=np.clip(np.searchsorted(R,r)-1,0,3); j=np.clip(np.searchsorted(C,c)-1,0,3); a=(r-R[i])/(R[i+1]-R[i]); b=(c-C[j])/(C[j+1]-C[j])
        p=(1-a)*(1-b)*g[i,j]+(1-a)*b*g[i,j+1]+a*(1-b)*g[i+1,j]+a*b*g[i+1,j+1]; s.prf=p/p.sum()*81
        s.sky=np.nanpercentile(s.F,30,axis=(1,2))
    def psf(s,x,y):
        yy,xx=np.mgrid[:s.ny,:s.nx]; return map_coordinates(s.prf,[58+9*(yy-y),58+9*(xx-x)],order=1,cval=0.)
    def lc(s,x,y,ref,h=3,other=()):
        """flux at x,y in every image minus ref: PSF + sloping sky in a (2h+1)^2 box, errors from the scatter of the residuals"""
        x0,y0=int(round(x)),int(round(y)); b=(slice(max(0,y0-h),y0+h+1),slice(max(0,x0-h),x0+h+1)); yy,xx=np.mgrid[:s.ny,:s.nx]
        A=np.array([s.psf(x,y)[b].ravel()]+[s.psf(*o)[b].ravel() for o in other]+[np.ones(s.psf(x,y)[b].size),(xx-x)[b].ravel(),(yy-y)[b].ravel()]).T
        D=(s.F-ref)[(slice(None),)+b].reshape(len(s.t),-1); X=np.linalg.lstsq(A,D.T,rcond=None)[0]; r=D.T-A @ X; e=np.sqrt((r**2).sum(0)/(A.shape[0]-A.shape[1])*np.linalg.inv(A.T @ A)[0,0])
        return X[0],e
