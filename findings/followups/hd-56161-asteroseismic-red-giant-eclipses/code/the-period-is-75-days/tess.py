"""TESS light curves of HD 56161 from full-frame cutouts (star is saturated, so wide apertures) for all sectors."""
import numpy as np,requests,zipfile,io,os
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
RA,DE=108.65245,-30.654676
def get(k):
    f=f's{k}.npz'
    if not os.path.exists(f):
        r=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=RA,dec=DE,y=31,x=31,units='px',sector=k),timeout=500);z=zipfile.ZipFile(io.BytesIO(r.content));d=fits.open(io.BytesIO(z.read(z.namelist()[0])))[1].data
        np.savez(f,t=d['TIME'],F=d['FLUX'].astype('f4'),q=d['QUALITY'])
    a=np.load(f);return a['t'],a['F'],a['q']
def lc(k,R=6):
    t,F,q=get(k);g=np.isfinite(t)&(q==0)&(np.nansum(F,(1,2))>0);t,F=t[g],F[g];m=np.nanmedian(F,0);y,x=np.indices(m.shape);r=np.hypot(x-15,y-15)
    ap=(r<R)|((abs(x-15)<=1.5)&(m>5*np.median(m)));fa=(m<np.percentile(m,25))&(r>8);b=np.median(F[:,fa],1);f=F[:,ap].sum(1)-b*ap.sum();return t,f/np.median(f),b
S=(7,33,34,61,87,88,108,109,110,111)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as p:list(p.map(get,S))
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    fig,ax=plt.subplots(5,2,figsize=(16,16))
    for a,k in zip(ax.flat,S):
        t,f,b=lc(k);a.plot(t,f,'k.',ms=2);a.set_ylim(.93,1.03);a.set_title(f'S{k} {t[0]:.1f} {t[-1]:.1f}')
    plt.tight_layout();plt.savefig('look.png',dpi=60)
