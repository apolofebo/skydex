"""SN 2026icy and SN 2024ox: brightness in the public ATLAS difference images.
Usage: python3 sn2026icy_sn2024ox_atlas_photometry.py FOLDER RA DEC   (FOLDER holds *.fits and *.diff.fits from CATCH, NASA PDS Small Bodies Node)"""
import sys
# own forced photometry on ATLAS difference images: gaussian-weighted (matched) at the fixed position; error from random empty places; zero point from header; plus centroid and host-subtracted direct-image check
import os,glob,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
d,ra,de=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); R=[]; rng=np.random.default_rng(1)
def psf(im,x,y,s=1.0,r=5):
    X,Y=int(round(x)),int(round(y)); 
    if X<9 or Y<9 or X>im.shape[1]-10 or Y>im.shape[0]-10: return np.nan
    yy,xx=np.mgrid[Y-r:Y+r+1,X-r:X+r+1]; p=np.exp(-((xx-x)**2+(yy-y)**2)/2/s**2); p/=p.sum(); c=im[Y-r:Y+r+1,X-r:X+r+1]
    A=np.c_[p.ravel(),np.ones(p.size)]; return np.linalg.lstsq(A,c.ravel(),rcond=None)[0][0]
st={}
for f in sorted(glob.glob(d+'/*.diff.fits')):
    h=fits.open(f)[0]; g=fits.open(f.replace('.diff',''))[0]; H=g.header; im=h.data.astype(float); w=WCS(h.header)
    if not np.isfinite(w.wcs.crval).all() or w.wcs.crval[0]==0: w=WCS(H)
    x,y=[float(v) for v in w.all_world2pix(ra,de,0)]; zp=H.get('MAGZPT',np.nan)+2.5*np.log10(H.get('EXPTIME',30)); k=10**(-.4*(zp-23.9)); fw=H.get('FWHM',H.get('SEEING',np.nan))
    S=(fw if np.isfinite(fw) and 1.2<fw<6 else 2.3)/2.355; f0=psf(im,x,y,S); nn=[psf(im,x+a,y+b,S) for a,b in rng.uniform(-30,30,(300,2)) if np.hypot(a,b)>8]; nn=np.array(nn); nn=nn[np.isfinite(nn)]; s=1.4826*np.median(abs(nn-np.median(nn))); t=H['MJD-OBS']+15/86400+2400000.5-2457000
    X,Y=int(round(x)),int(round(y)); st.setdefault((int(np.floor(t)),H.get('FILTER','?')),[]).append((t,(f0-np.median(nn))*k,s*k,im[Y-9:Y+10,X-9:X+10]*k,x-X,y-Y,f))
    R.append((t,f0*k))
for (n,b),v in sorted(st.items()):
    f=np.array([u[1] for u in v]); s=np.array([u[2] for u in v]); W=1/s**2; m=(f*W).sum()/W.sum(); er=W.sum()**-.5
    I=np.average([u[3] for u in v],axis=0,weights=W); yy,xx=np.mgrid[-9:10,-9:10]; c=np.hypot(xx,yy)<4; J=np.clip(I-np.median(I),0,None)*np.exp(-(xx**2+yy**2)/2/2.**2); dx,dy=(J*xx).sum()/J.sum()-np.mean([u[4] for u in v]),(J*yy).sum()/J.sum()-np.mean([u[5] for u in v])
    print('%.3f %s n%d  %7.1f +- %5.1f uJy  chi2 %.1f  off %.2f %.2f px '%(np.mean([u[0] for u in v]),str(b)[:3],len(v),m,er,((f-m)**2*W).sum(),dx,dy),np.round(f,0))
