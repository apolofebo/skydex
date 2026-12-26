from pathlib import Path
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
import warnings
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
ga=pd.read_csv('gaia-control.csv')
tgt=1863548552693642496
ra0=309.0341143338267
dec0=32.720900238180874
coords=np.c_[(ga.ra-ra0)*3600*np.cos(np.radians(dec0)),(ga.dec-dec0)*3600]
ga['distance']=np.linalg.norm(coords,axis=1)
cat=ga[(ga.distance<=5)|(ga.phot_g_mean_mag.between(15.5,18.4)&(ga.ruwe<1.4)&ga.bp_rp.between(.5,3.7))].copy()
cat=cat.sort_values('distance').reset_index(drop=True)
near=cKDTree(coords).query(coords[cat.source_id.map(dict(zip(ga.source_id,ga.index)))],k=5)
good=((ga.phot_g_mean_mag.to_numpy()[near[1][:,1:]]-cat.phot_g_mean_mag.values[:,None]>4)|(near[0][:,1:]>5)).all(axis=1)
cat=cat[good|(cat.distance<=5)].copy().reset_index(drop=True)
def run(f):
 h=fits.getheader(f)
 w=WCS(h)
 data=fits.getdata(f)
 ym=2011.63 if f.name.startswith('UK') else Time(h['DATE-OBS']).jyear
 ra=cat.ra+(ym-2017.5)*cat.pmra.fillna(0)/3600000/np.cos(np.radians(dec0))
 dec=cat.dec+(ym-2017.5)*cat.pmdec.fillna(0)/3600000
 xy=w.all_world2pix(np.c_[ra,dec],0)
 x,y=np.rint(xy).astype(int).T
 scale=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
 n=int(np.round(5/scale))
 valid=(x>=n)&(x<data.shape[1]-n)&(y>=n)&(y<data.shape[0]-n)
 ii=np.flatnonzero(valid)
 stamps=np.stack([data[y[j]-n:y[j]+n+1,x[j]-n:x[j]+n+1] for j in ii])
 key=f.name.split('.')[0]
 dxy=(xy[1:3]-xy[:1])
 print(key, 'N',len(ii), 'scale',scale,'shape',stamps.shape,'tgt peak',stamps[0].max(),'median',np.median(stamps[0]),flush=True)
 np.savez(f'{key}.npz',key=key,stamps=stamps,ii=ii,xy=xy[ii],dxy=dxy,scale=scale,ym=ym,rot=w.pixel_scale_matrix*3600)
if __name__=='__main__':
 print(cat.head(3))
 cat.to_csv('stars.csv',index=False)
 for f in sorted(Path('.').glob('frame-*.bz2'))+sorted(Path('.').glob('UK?.fits')):run(f)
