# extraction for all sectors: (frame - reference) = PSF(target)+plane+drift terms; same at control places
import sys,glob,re,numpy as np,warnings; warnings.filterwarnings("ignore")
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time
from astropy.coordinates import SkyCoord,get_body_barycentric; import astropy.units as u
from scipy.special import erf
W='data/'
RA,DE=86.802042,-52.355859; c=SkyCoord(RA*u.deg,DE*u.deg)
def psf(x0,y0,n):
    g=np.arange(n); o=0
    for s,w in ((.5685,.5364),(1.2835,.4636)):
        ex=.5*(erf((g+.5-x0)/s/2**.5)-erf((g-.5-x0)/s/2**.5)); ey=.5*(erf((g+.5-y0)/s/2**.5)-erf((g-.5-y0)/s/2**.5)); o=o+w*np.outer(ey,ex)
    return o
def bary(t,tc):
    jd=Time(t-tc+2457000,format="jd",scale="tdb"); p=get_body_barycentric("earth",jd).xyz.to(u.au).value
    return t-tc+(p.T @ c.cartesian.xyz.value)*499.004784/86400
def run(fn,refspan=None):
    s=int(re.search(r'cut/s(\d{4})_',fn).group(1)); h=fits.open(fn); d=h[1].data
    t=np.array(d['TIME'],float); q=np.array(d['QUALITY']); f=np.array(d['FLUX'],float); tc=np.array(d['TIMECORR'],float); w=WCS(h[2].header)
    ok=np.isfinite(t)&(t>0)&(q==0)&np.isfinite(f).all((1,2))&(np.abs(f).sum((1,2))>0); t,tc,f=t[ok],tc[ok],f[ok]; n=f.shape[1]
    x0,y0=w.all_world2pix(RA,DE,0); bg=np.median(f.reshape(len(f),-1),1)
    good=bg<np.median(bg)+4*1.4826*np.median(abs(bg-np.median(bg)))+15
    if refspan: good&=(t>refspan[0])&(t<refspan[1])
    ref=np.median(f[good],0); gy,gx=np.gradient(ref); gxx=np.gradient(gx,axis=1); gyy=np.gradient(gy,axis=0)
    yy,xx=np.mgrid[:n,:n]; D=(f-ref).reshape(len(f),-1); out={}
    offs={'tgt':(0,0),'e1':(3.5,0),'e2':(-3.5,0),'e3':(0,3.5),'e4':(0,-3.5),'e5':(3,-3),'e6':(-3,-3),'e7':(3,3)}
    for k,(dx,dy) in offs.items():
        P=psf(x0+dx,y0+dy,n); m=np.hypot(xx-x0-dx,yy-y0-dy).ravel()<4.6
        cols=[P,np.ones((n,n)),xx-x0-dx,yy-y0-dy,gx,gy]
        A=np.array([a.ravel() for a in cols]).T[m]; wt=1/np.sqrt(np.abs(ref.ravel()[m])+60)
        X=np.linalg.pinv(A*wt[:,None]) @ (D[:,m]*wt).T; out[k]=X[0]
        if k=='tgt': out['chi']=((D[:,m].T-A @ X)).std(0); out['drift']=X[4:6]
    b=bary(t,tc)
    np.savez(W+f'out/lc_{s:04d}.npz',t=b,traw=t,tc=tc,bg=bg,ref=ref,x0=x0,y0=y0,**out)
    print('S%d n=%d cad %.1f min %.2f..%.2f xy %.2f %.2f bg %.0f'%(s,len(t),np.median(np.diff(t))*1440,b[0],b[-1],x0,y0,np.median(bg)),'rms(tgt) %.2f ctl %.2f'%(1.4826*np.median(abs(np.diff(out['tgt'])-np.median(np.diff(out['tgt']))))/2**.5,1.4826*np.median(abs(np.diff(out['e1'])))/2**.5),flush=True)
import os; os.makedirs(W+'out',exist_ok=True)
for fn in sorted(glob.glob(W+'cut/s*_*.fits')):
    try: run(fn,(1468.3,1471.0) if 'cut/s0006_' in fn else None)
    except Exception as e: print(fn,'ERR',repr(e))
