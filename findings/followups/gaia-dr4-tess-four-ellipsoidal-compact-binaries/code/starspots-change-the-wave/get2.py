"""Sector 23, 2-minute SPOC light curve (raw SAP flux) of TIC 390726303, averaged to 6 minutes, saved in place of the 30-minute photometry (kept as s23_ffi.npz)."""
import numpy as np,shutil,os,io,requests
from astropy.io import fits
from astroquery.mast import Observations as Ob
o=Ob.query_criteria(coordinates='200.193655 7.024279',radius='5 arcsec',obs_collection='TESS',dataproduct_type='timeseries',sequence_number=23)
p=Ob.get_product_list(o);u=[str(a) for a in p['dataURI'] if str(a).endswith('_lc.fits') and 'fast' not in str(a)];print(u)
h=fits.open(io.BytesIO(requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':u[0]},timeout=300).content));d=h[1].data;print({k:h[1].header.get(k) for k in('CROWDSAP','FLFRCSAP','EXPOSURE')})
k=(d['QUALITY']&0b1011111111)==0;k&=np.isfinite(d['SAP_FLUX'])&np.isfinite(d['TIME']);t,f,b=d['TIME'][k],d['SAP_FLUX'][k],d['SAP_BKG'][k]
if not os.path.exists('s23_ffi.npz'):shutil.move('s23.npz','s23_ffi.npz')
n=np.floor(t/(6/1440));_,i=np.unique(n,return_inverse=True);c=np.bincount(i);m=lambda x:(np.bincount(i,x)/c)[c>=2]
f=m(f.astype(float));f/=np.median(f);np.savez('s23.npz',t=m(t),bg=m(b.astype(float)),psf=f,ap1_6=f,ap2_3=f);print(len(f))
