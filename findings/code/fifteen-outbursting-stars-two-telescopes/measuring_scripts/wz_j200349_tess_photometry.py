# own reduction of the S104 cut: scene tied to Gaia, position of the new light, per-frame forced photometry
import sys,numpy as np,pandas as pd,warnings; warnings.filterwarnings("ignore")
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord,get_body_barycentric
import astropy.units as u
from scipy.special import erf
from scipy.optimize import least_squares
V="data/"
RA,DE=300.95788,-71.61337   # NSC object
def load(fn):
    h=fits.open(fn); d=h[1].data
    return dict(t=np.array(d["TIME"],float),tc=np.array(d["TIMECORR"],float),q=np.array(d["QUALITY"]),f=np.array(d["FLUX"],float),bk=np.array(d["FLUX_BKG"],float),w=WCS(h[2].header),cad=np.array(d["CADENCENO"]))
def gaia(w,n,mlim=19.5,ep=2026.45):
    g=pd.read_csv(V+"gaia.csv"); g["rp"]=g.phot_rp_mean_mag.fillna(g.phot_g_mean_mag-.6)
    dt=ep-2016.; de=g.dec+g.pmdec.fillna(0)*dt/3.6e6; ra=g.ra+g.pmra.fillna(0)*dt/3.6e6/np.cos(np.radians(g.dec))
    x,y=w.all_world2pix(ra,de,0); g["x"]=x;g["y"]=y; return g[(x>-4)&(x<n+3)&(y>-4)&(y<n+3)&(g.rp<mlim)].reset_index(drop=True)
def gpsf(x0,y0,sx,sy,n):
    e=np.arange(n); f=lambda c,s:0.5*(erf((e+.5-c)/s/2**.5)-erf((e-.5-c)/s/2**.5)); return np.outer(f(y0,sy),f(x0,sx))
def psf(x0,y0,p,n):   # two round-ish gaussians
    s1,r,s2,a=p; return (1-a)*gpsf(x0,y0,s1,s1*r,n)+a*gpsf(x0,y0,s2,s2,n)
def scene(par,g,n,xc,flux=False,im=None):
    dx,dy,a,b,c,d=par[:6]; p=par[6:10]
    X=g.x.values+dx+a*(g.x-xc)+b*(g.y-xc); Y=g.y.values+dy+c*(g.x-xc)+d*(g.y-xc)
    fl=10**(-.4*(g.rp.values-20.44)); M=np.zeros((n,n)); 
    B=np.where(g.rp<15.5)[0]; F=np.where(g.rp>=15.5)[0]
    for i in F: M+=fl[i]*psf(X[i],Y[i],p,n)
    P=[psf(X[i],Y[i],p,n).ravel() for i in B]; return np.array(P),M.ravel()
def fitscene(ref,g,n):
    xc=n/2; yy,xx=np.mgrid[:n,:n]; pl=np.c_[np.ones(n*n),(xx-xc).ravel(),(yy-xc).ravel()]
    wt=1/np.sqrt(np.maximum(ref.ravel(),30)+ (0.03*np.maximum(ref.ravel(),0))**2)
    def lin(par):
        P,M=scene(par,g,n,xc); A=np.c_[P.T,M,pl]; X,*_=np.linalg.lstsq(A*wt[:,None],ref.ravel()*wt,rcond=None); return A @ X,X
    f=lambda par:np.clip((ref.ravel()-lin(par)[0])*wt,-12,12)
    r=least_squares(f,[0,0,0,0,0,0,.75,1.,1.6,.15],x_scale=[.05]*2+[.002]*4+[.05,.05,.2,.05],bounds=([-1]*2+[-.03]*4+[.4,.6,.9,0],[1]*2+[.03]*4+[1.3,1.6,4,.6])); m,X=lin(r.x)
    return r.x,m.reshape(n,n),X,r.fun
def where(par,x,y,n):
    xc=n/2;dx,dy,a,b,c,d=par[:6]; return x+dx+a*(x-xc)+b*(y-xc), y+dy+c*(x-xc)+d*(y-xc)
C=SkyCoord(RA*u.deg,DE*u.deg)
def bary(t,tc):
    jd=Time(t-tc+2457000,format="jd",scale="tdb"); p=get_body_barycentric("earth",jd).xyz.to(u.au).value; return t-tc+(p.T @ C.cartesian.xyz.value)*499.004784/86400
