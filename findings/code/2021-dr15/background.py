"""Make the three reference sky stamps. Supply a cache directory to retain the FITS downloads."""
from pathlib import Path
import pandas as pd, numpy as np,sys,os
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
import requests
cache=Path(sys.argv[1]).resolve()
os.chdir(Path(__file__).resolve().parent)
cache.mkdir(exist_ok=True,parents=True)
data=pd.read_csv('images.csv')
stamps={}
for r in data[~data.record].itertuples():
    f=cache/(r.key+'legacy.fits')
    if not f.exists():
        rep=requests.get('https://www.legacysurvey.org/viewer/fits-cutout',params=dict(ra=r.ra0,dec=r.dec0,pixscale=.263,size=100,layer='ls-dr10',bands='grz'),timeout=90)
        rep.raise_for_status()
        f.write_bytes(rep.content)
    with fits.open(f) as h:
        y,x=np.mgrid[35:-36:-1,35:-36:-1]
        uv=[r.ra0,r.dec0]+np.c_[x.ravel(),y.ravel()]*.263/3600/[np.cos(np.deg2rad(r.dec0)),1]
        pix=WCS(h[0].header).celestial.all_world2pix(uv,0)
        for band,a in zip('grz',h[0].data):
            v=map_coordinates(a,pix.T[::-1],order=1,cval=np.nan)
            stamps[r.key+band]=(v-np.nanmedian(v))/(1.4826*np.nanmedian(abs(v-np.nanmedian(v))))
pd.DataFrame(stamps).to_csv('reference.csv',index=False,float_format='%.3f')
