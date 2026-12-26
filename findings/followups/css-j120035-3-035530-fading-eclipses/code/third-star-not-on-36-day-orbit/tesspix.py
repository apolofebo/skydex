"""TESS cutout photometry with a Gaia scene model. Downloads public data (TESScut, Gaia DR3) into ./cache on first use.
Needs numpy, scipy, astropy, astroquery, requests."""
import io, os, zipfile, requests
import numpy as np, warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.table import Table
from scipy.optimize import least_squares
from scipy.special import erf
CACHE = os.environ.get('TESS_CACHE', 'cache') + '/'
os.makedirs(CACHE, exist_ok=True)
def Tm(g,x):
    x=np.where(np.isfinite(x),x,1.2);return g-.00522555*x**3+.0891337*x**2-.633923*x+.0324473
def img(x,y,s,n=15):
    a=np.arange(n);g=lambda c:.5*(erf((a-c+.5)/(s*2**.5))-erf((a-c-.5)/(s*2**.5)));return np.outer(g(y),g(x))
def cutout(tic, s, ra, dec):
    out = f'{CACHE}{tic}_s{s}.fits'
    if not os.path.exists(out):
        r = requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut', params=dict(ra=ra, dec=dec, y=15, x=15, units='px', sector=s), timeout=600)
        r.raise_for_status(); z = zipfile.ZipFile(io.BytesIO(r.content))
        open(out, 'wb').write(z.read([n for n in z.namelist() if n.endswith('.fits')][0]))
    return fits.open(out)
def gaia(tic, ra, dec):
    out = f'{CACHE}gaia_{tic}.csv'
    if not os.path.exists(out):
        from astroquery.gaia import Gaia
        Gaia.launch_job_async(f"select source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag as g,bp_rp,ruwe from gaiadr3.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{ra},{dec},0.05)) and phot_g_mean_mag<19.5").get_results().write(out)
    return Table.read(out)
def scene(tic,s,ra0,dec0):
    h=cutout(tic,s,ra0,dec0);d=h[1].data;w=WCS(h[2].header)
    t=d['TIME'].astype(float);F=d['FLUX'].astype(float);q=d['QUALITY']
    ok=np.isfinite(t)&np.isfinite(F).all((1,2))&(F.sum((1,2))!=0)&(q==0);t,F=t[ok],F[ok]
    G=gaia(tic,ra0,dec0);yr=(t.mean()+2457000-2457389)/365.25
    c=np.cos(np.radians(dec0));pr=np.array(np.ma.filled(G['pmra'].astype(float),0));pd=np.array(np.ma.filled(G['pmdec'].astype(float),0))
    T=Tm(np.array(G['g'],float),np.array(np.ma.filled(G['bp_rp'].astype(float),np.nan)))
    X,Y=w.all_world2pix(G['ra']+pr*yr/3.6e6/c,G['dec']+pd*yr/3.6e6,0)
    i0=np.argmin(np.hypot((G['ra']-ra0)*c,G['dec']-dec0));R=10**(-.4*(T-T[i0]))
    return t,F,X,Y,R,i0,G
def extract(tic,s,ra0,dec0,rfit=3.5):
    t,F,X,Y,R,i0,G=scene(tic,s,ra0,dec0);yy,xx=np.mgrid[:15,:15]
    bgl=np.median(F,(1,2));lo=bgl<np.percentile(bgl,60);O=np.median(F[lo],0)
    rr=np.hypot(xx-X[i0],yy-Y[i0]);wn=rr<rfit
    k=[j for j in range(len(R)) if R[j]>.01 and -2<X[j]<17 and -2<Y[j]<17]
    def nb(sg,dx,dy,skip=True):return sum((R[j]*img(X[j]+dx,Y[j]+dy,sg) for j in k if not(skip and j==i0)),np.zeros((15,15)))
    f0=lambda p:(p[0]*(img(X[i0]+p[2],Y[i0]+p[3],p[1])+nb(*p[1:4]))+p[4]+p[5]*(xx-7)+p[6]*(yy-7)-O)[wn]/np.sqrt(np.maximum(O[wn],1))
    p=least_squares(f0,[max(O[7,7]-np.median(O),10),.7,0,0,np.percentile(O,20),0,0],bounds=([1,.4,-1,-1,-1e5,-1e4,-1e4],[1e6,1.3,1,1,1e5,1e4,1e4])).x
    A,sg,dx,dy=p[:4];tp=img(X[i0]+dx,Y[i0]+dy,sg);N=nb(sg,dx,dy);full=A*(tp+N)
    gy,gx=np.gradient(full);one=np.ones_like(tp)
    M=np.stack([tp,one,(xx-7)/7,(yy-7)/7,gx,gy],-1)[wn];S=(F-A*N)[:,wn]
    psf=np.linalg.lstsq(M,S.T,rcond=None)[0][0]
    # aperture with same plane background from outer pixels free of stars
    faint=(full<=np.percentile(full[rr>3.5],45))&(rr>3.5);bg=np.median(F[:,faint],1)
    out={'psf':psf/np.median(psf),'psfraw':psf}   # psfraw: electrons per second
    for r in (1.0,1.6,2.3):
        ap=rr<r;tot=F[:,ap].sum(1)-bg*ap.sum();out[f'ap{r}']=(tot-(A*N)[ap].sum());out[f'ap{r}']/=np.median(out[f'ap{r}'])
    return t,out,bg,dict(A=A,sg=sg,dx=dx,dy=dy)
def detrend(t,f,bg,intr,win=.8,clip=4,bgq=.97):
    """running median+mean trend with in-transit points masked; drops scattered light and gap edges"""
    good=np.isfinite(f)&(bg<np.quantile(bg,bgq)*1.0001)&(abs(f-np.median(f))<.3);t,f,intr=t[good],f[good],intr[good]
    seg=np.concatenate([[0],np.cumsum(np.diff(t)>.4)]);o=np.full(len(t),np.nan)
    for s in np.unique(seg):
        m=np.where(seg==s)[0]
        if t[m[-1]]-t[m[0]]<1:continue
        kn=np.arange(t[m[0]],t[m[-1]]+.05,.05);g=m[~intr[m]];v=[]
        for c in kn:
            a,b=np.searchsorted(t[g],[c-win/2,c+win/2]);x=g[a:b]
            if len(x)<8:v.append(np.nan);continue
            y=f[x];md=np.median(y);mad=1.4826*np.median(abs(y-md))+1e-9;u=(y-md)/(5*mad);ww=np.where(abs(u)<1,(1-u*u)**2,0)
            pp=np.polyfit(t[x]-c,y,1,w=np.sqrt(ww)+1e-6);v.append(pp[1])
        v=np.array(v);k=np.isfinite(v)
        if k.sum()>3:o[m]=f[m]/np.interp(t[m],kn[k],v[k])
    sd=1.4826*np.nanmedian(abs(o-1));k=np.isfinite(o)&(abs(o-1)<clip*sd+.0*intr)
    return t[k],o[k],sd
def binn(t,f,n=30/1440):
    b=np.floor(t/n);u,i=np.unique(b,return_inverse=True);c=np.bincount(i);return np.bincount(i,t)/c,np.bincount(i,f)/c,c
