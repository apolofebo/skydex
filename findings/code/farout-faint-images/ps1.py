"""Check for persistent background light with the Pan-STARRS DR1 r-band HiPS map."""
from pathlib import Path
import numpy as np, pandas as pd,requests,os,sys
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter
cache=Path(sys.argv[1]).resolve()
os.chdir(Path(__file__).resolve().parent)
cache.mkdir(exist_ok=True,parents=True)
for r in pd.read_csv('inputs.csv').query('not record').itertuples():
    f=cache/(r.k+'.hips.fits')
    if not f.exists():
        v=requests.get('https://alasky.cds.unistra.fr/hips-image-services/hips2fits',params=dict(hips='CDS/P/PanSTARRS/DR1/r',ra=r.ra0,dec=r.dec0,width=101,height=101,fov=.009,projection='TAN',format='fits'),timeout=75)
        v.raise_for_status()
        f.write_bytes(v.content)
    with fits.open(f) as h:
        a=h[0].data
        y,x=np.mgrid[30:-31:-1,30:-31:-1]
        sky=[r.ra0,r.dec0]+np.c_[x.ravel(),y.ravel()]*.263/3600/[np.cos(np.deg2rad(r.dec0)),1]
        pix=WCS(h[0].header).all_world2pix(sky,0)
        b=map_coordinates(a,pix.T[::-1],order=1).reshape(x.shape)
        np.savetxt(r.k+'-ps1.csv',b,fmt='%.5f',delimiter=',')
        v=gaussian_filter(b,1.6)
        print('PS1 central score',r.k,(v[30,30]-np.median(v))/(1.4826*np.median(abs(v-np.median(v)))))
