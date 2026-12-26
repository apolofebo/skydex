# per frame linear fit of (frame - reference) with PSF(target) + plane + drift terms from the reference image
import sys,numpy as np,warnings; warnings.filterwarnings("ignore")
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord,get_body_barycentric
import astropy.units as u
from scipy.special import erf
W="data/"
RA,DE=56.80097,-82.91310   # NSC DR2 / LS DR10 counterpart
c=SkyCoord(RA*u.deg,DE*u.deg)
def psf(x0,y0,s,n):
    g=np.arange(n)
    ex=0.5*(erf((g+.5-x0)/s/2**.5)-erf((g-.5-x0)/s/2**.5)); ey=0.5*(erf((g+.5-y0)/s/2**.5)-erf((g-.5-y0)/s/2**.5))
    return np.outer(ey,ex)
def load(s):
    h=fits.open(W+f"cut2/s{s:04d}.fits"); d=h[1].data
    t=np.array(d["TIME"],float); q=np.array(d["QUALITY"]); f=np.array(d["FLUX"],float); tc=np.array(d["TIMECORR"],float)
    w=WCS(h[2].header)
    ok=np.isfinite(t)&(t>0)&(q==0)&np.isfinite(f).all((1,2))&(np.abs(f).sum((1,2))>0)
    return t[ok],tc[ok],f[ok],w,h[1].header
def bary(t,tc):
    jd=Time(t-tc+2457000,format="jd",scale="tdb"); p=get_body_barycentric("earth",jd).xyz.to(u.au).value
    n=c.cartesian.xyz.value; return t-tc+(p.T @ n)*499.004784/86400
def extract(s,offs):
    t,tc,f,w,hd=load(s); n=f.shape[1]
    x0,y0=w.all_world2pix(RA,DE,0)
    bg=np.median(f.reshape(len(f),-1),1)
    good=bg<np.percentile(bg,50)+4*1.4826*np.median(abs(bg-np.median(bg)))+15
    ref=np.median(f[good],0)
    gy,gx=np.gradient(ref); gx-=gx.mean(); gy-=gy.mean()
    yy,xx=np.mgrid[:n,:n]; xx=xx-n/2.; yy=yy-n/2.
    D=(f-ref).reshape(len(f),-1); out={}
    for k,(dx,dy) in offs.items():
        P=psf(x0+dx,y0+dy,0.85,n)
        r=np.hypot(np.arange(n)[None,:]-x0-dx,np.arange(n)[:,None]-y0-dy).ravel(); m=r<4.3
        A=np.c_[P.ravel(),np.ones(n*n),xx.ravel(),yy.ravel(),gx.ravel(),gy.ravel()][m]
        X,*_=np.linalg.lstsq(A,D[:,m].T,rcond=None); res=D[:,m].T-A @ X
        out[k]=X[0]
        if k=="tgt": out["chi"]=res.std(0); out["drift"]=X[4:6]
    return dict(t=bary(t,tc),traw=t,tc=tc,bg=bg,good=good,x0=x0,y0=y0,ref=ref,**out)
OFFS={"tgt":(0,0),"e1":(3,0),"e2":(-3,0),"e3":(0,3),"e4":(0,-3),"e5":(-2.5,-2.5),"e6":(2.5,-2.5)}
if __name__=="__main__":
    for s in map(int,sys.argv[1:]):
        try: r=extract(s,OFFS)
        except Exception as e: print(s,"ERR",repr(e)); continue
        np.savez(W+f"out/lc_{s:04d}.npz",**r)
        cad=np.median(np.diff(r["t"]))*1440
        print("S%d n=%d good=%d cad=%.1f min t=%.1f..%.1f xy=(%.2f,%.2f) bgmed %.0f refmax %.0f"%(s,len(r["t"]),r["good"].sum(),cad,r["t"][0],r["t"][-1],r["x0"],r["y0"],np.median(r["bg"]),r["ref"].max()),flush=True)
