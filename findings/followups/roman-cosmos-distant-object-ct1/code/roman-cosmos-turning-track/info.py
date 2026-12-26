from fetch import *
import pyarrow.parquet as pq
import pandas as pd, numpy as np
from scipy.spatial import cKDTree
from astropy.time import Time
cols='label x_psf y_psf ra dec ra_psf dec_psf psf_flux psf_flux_err psf_flags psf_gof is_extended det_significance fwhm kron_abmag'.split()
def record(f):
 p=pq.ParquetFile(f);m=p.metadata.metadata
 mid=(pd.Timestamp(m[b'roman.meta.exposure.start_time'].decode()).value/1e9+float(m[b'roman.meta.exposure.effective_exposure_time'])/2)/86400+40587
 keys=f.name.split('_')
 a=p.read(columns=cols).to_pandas()
 a['file']=f.name;a['mjd']=mid;a['band']=keys[-2];a['det']=keys[-3];a['dither']=int(keys[1]);a['visit']=int(keys[0][7]);a['field']=int(keys[0][-1]) if a.band.iloc[0]=='f062' else 3-int(keys[0][-1])
 a['x']=(a.ra-150)*3597.3;a['y']=(a.dec-2.2)*3600
 a['px']=(a.ra_psf-150)*3597.3;a['py']=(a.dec_psf-2.2)*3600
 a['ab']=31.4-2.5*np.log10(np.maximum(.0001,a.psf_flux))
 return a
if __name__=='__main__':
 for k in sorted(Path('data').glob('r0104901001*wfi01*')):
  a=record(k)
  if not (a.field==1).any():continue
  a=a[(~a.is_extended)&(a.psf_flags==0)&(a.det_significance>=10)]
  if a.dither.iloc[0]==1 and a.band.iloc[0]=='f062':orig=a
  z=cKDTree(orig[['x','y']]).query(a[['x','y']]); t=z[0]<.3
  am=a.loc[t].reset_index(drop=True);bm=orig.iloc[z[1][t]].reset_index(drop=True)
  d=am[['px','py','x','y']]-bm[['px','py','x','y']]
  print(k.name[-26:],round((am.mjd.iloc[0]-bm.mjd.iloc[0])*1440,2),len(am),d.quantile(.5).round(3).values,(d-d.median()).abs().quantile(.8).round(3).values,am.fwhm.median())
