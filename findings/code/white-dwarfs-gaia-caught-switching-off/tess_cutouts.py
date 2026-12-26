# TESS full-frame light curve of one star from TESScut cut-outs, several sectors in parallel
import sys,os,io,time,zipfile,requests,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor
U='https://mast.stsci.edu/tesscut/api/v0.1/'
def sectors(ra,dec):
    for k in range(4):
        try:return [int(x['sector']) for x in requests.get(U+'sector',params=dict(ra=ra,dec=dec),timeout=40).json()['results']]
        except Exception:time.sleep(2+k*3)
    return []
def cut(ra,dec,sec,n=11):
    for k in range(4):
        try:
            r=requests.get(U+'astrocut',params=dict(ra=ra,dec=dec,y=n,x=n,units='px',sector=sec),timeout=90)
            if r.ok and r.content[:2]==b'PK':break
        except Exception:pass
        time.sleep(3+4*k)
    else:return None
    z=zipfile.ZipFile(io.BytesIO(r.content));h=fits.open(io.BytesIO(z.read(z.namelist()[0])));d=h[1].data;hd=h[1].header
    # the file's barycentric correction is for the CCD centre (up to 50 s wrong): redo it for the target
    from astropy.time import Time;from astropy.coordinates import SkyCoord,EarthLocation;import astropy.units as u
    t=np.array(d['TIME'],float);tc=np.array(d['TIMECORR'],float);gi=np.where(np.isfinite(t)&(t>0))[0][::60]
    lt=Time(t[gi]-tc[gi]+2457000,format='jd',scale='tdb',location=EarthLocation.from_geocentric(0,0,0,u.m)).light_travel_time(SkyCoord(ra,dec,unit='deg')).to_value('d')
    t=t-tc+np.interp(t,t[gi],lt);q=d['QUALITY'];F=d['FLUX'].astype(np.float32)
    from astropy.wcs import WCS
    w=WCS(h[2].header);x,y=w.all_world2pix(ra,dec,0)
    ok=np.isfinite(t)&((q&~0)==0)&np.isfinite(F).all((1,2));t=t[ok];F=F[ok]
    if len(t)<200:return None
    yy,xx=np.mgrid[:n,:n];r2=np.hypot(xx-x,yy-y);w_=np.exp(-r2**2/2/.75**2);w_[r2>1.8]=0
    med=np.median(F,0);bgm=(med<np.percentile(med,40))&(r2>2.2);bg=np.median(F[:,bgm],1)
    # background as a plane through faint pixels would be better near scattered light; the box filter below removes the rest
    lc=((F-bg[:,None,None])*w_).sum((1,2))/(w_**2).sum()   # e/s for a star of unit psf peak weight
    lc=lc*w_.sum()
    dt=np.median(np.diff(t));W=max(3,int(.35/dt)|1);s=pd.Series(lc).rolling(W,center=True,min_periods=W//4).median().values
    y0=lc-s;sd=1.4826*np.median(abs(np.diff(y0)-np.median(np.diff(y0))))/1.414
    loc=pd.Series(abs(np.r_[0,np.diff(y0)])).rolling(W,center=True,min_periods=10).median().values*1.4826/1.414
    g=(loc<2.5*np.nanmedian(loc))&(y0<8*np.maximum(loc,sd))
    return pd.DataFrame(dict(t=t[g]+57000-0.5+0.0-69.184/86400+.5-.5+0.0,f=y0[g],e=np.maximum(loc[g],sd),sec=sec,dt=dt))
def get(s,ra,dec,nmax=6):
    p=f'tcb/{s}.parquet'
    if os.path.exists(p):return pd.read_parquet(p)
    S=sorted(sectors(ra,dec),reverse=True);S=[x for x in S if x>=56][:nmax] or S[:nmax]
    with ThreadPoolExecutor(4) as P:L=[x for x in P.map(lambda q:cut(ra,dec,q),S) if x is not None]
    if not L:return None
    d=pd.concat(L,ignore_index=True);d.to_parquet(p);return d
