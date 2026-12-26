# per frame linear fit of (frame - reference) with star shape at the place + plane + drift terms; same at empty places. usage: at2016isf_tess_photometry.py DIR RA DEC, DIR/cut holds the TESS cutouts
import sys,glob,os,numpy as np,warnings; warnings.filterwarnings("ignore")
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord,get_body_barycentric
import astropy.units as u
from scipy.special import erf
D,RA,DE=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); c=SkyCoord(RA*u.deg,DE*u.deg)
def psf(x0,y0,s,n):
    g=np.arange(n); e=lambda a:0.5*(erf((g+.5-a)/s/2**.5)-erf((g-.5-a)/s/2**.5)); return np.outer(e(y0),e(x0))
def load(f):
    h=fits.open(f); d=h[1].data; t=np.array(d["TIME"],float); q=np.array(d["QUALITY"]); F=np.array(d["FLUX"],float); tc=np.array(d["TIMECORR"],float)
    ok=np.isfinite(t)&(t>0)&(q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0)
    return t[ok],tc[ok],F[ok],WCS(h[2].header)
def bary(t,tc):
    jd=Time(t-tc+2457000,format="jd",scale="tdb"); p=get_body_barycentric("earth",jd).xyz.to(u.au).value; return t-tc+(p.T @ c.cartesian.xyz.value)*499.004784/86400
if __name__=="__main__":
    os.makedirs(D+"/out",exist_ok=True)
    offs={"tgt":(0,0),"e1":(3.2,0),"e2":(-3.2,0),"e3":(0,3.2),"e4":(0,-3.2)}
    for f in sorted(glob.glob(D+"/cut/s*.fits")):
        s=int(f[-9:-5]); 
        try: t,tc,F,w=load(f)
        except Exception as e: print(s,"ERR",repr(e)[:150]); continue
        if len(t)<50: print(s,"few frames",len(t)); continue
        n=F.shape[1]; x0,y0=w.all_world2pix(RA,DE,0); bg=np.median(F.reshape(len(F),-1),1)
        good=bg<np.percentile(bg,50)+4*1.4826*np.median(abs(bg-np.median(bg)))+15
        ref=np.median(F[good],0); gy,gx=np.gradient(ref); gx-=gx.mean(); gy-=gy.mean(); yy,xx=np.mgrid[:n,:n]; xx=xx-n/2.; yy=yy-n/2.; X2=(F-ref).reshape(len(F),-1); out={}
        for k,(dx,dy) in offs.items():
            P=psf(x0+dx,y0+dy,0.80,n); r=np.hypot(np.arange(n)[None,:]-x0-dx,np.arange(n)[:,None]-y0-dy).ravel(); m=r<4.3
            A=np.c_[P.ravel(),np.ones(n*n),xx.ravel(),yy.ravel(),gx.ravel(),gy.ravel()][m]; X,*_=np.linalg.lstsq(A,X2[:,m].T,rcond=None); out[k]=X[0]
            if k=="tgt": out["chi"]=(X2[:,m].T-A@X).std(0); out["drift"]=X[4:6]
        T=bary(t,tc); np.savez(D+f"/out/lc_{s:04d}.npz",t=T,bg=bg,good=good,x0=x0,y0=y0,ref=ref,**out)
        y=out["tgt"][good]; tg=T[good]; bl=[(b,np.median(y[(tg>=b)&(tg<b+.25)]),((tg>=b)&(tg<b+.25)).sum()) for b in np.arange(np.floor(tg[0]),tg[-1],.25)]
        bl=[q for q in bl if q[2]>=4]; v=np.array([q[1] for q in bl]); md=np.median(v); sg=1.4826*np.median(abs(v-md)); j=int(np.argmax(v))
        em=[max(abs(np.array([np.median(out[k][good][(tg>=q[0])&(tg<q[0]+.25)]) for q in bl])-np.median(out[k][good]))) for k in ("e1","e2","e3","e4")]
        print("S%d n=%d good=%d cad=%.1f min t=%.2f..%.2f xy=(%.2f,%.2f) bg %.0f ref %.0f | 6-h bins: med %.1f rob.sd %.2f max +%.1f at %.2f min %.1f | empty max "%(s,len(t),good.sum(),1440*np.median(np.diff(t)),T[0],T[-1],x0,y0,np.median(bg),ref[int(round(float(y0))),int(round(float(x0)))],md,sg,v[j]-md,bl[j][0],v.min()-md),np.round(em,1),flush=True)
