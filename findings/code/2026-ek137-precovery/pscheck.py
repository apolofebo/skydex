"""Repeat archival background checks at the final centers in public i-band Pan-STARRS stacks."""
import io,os,requests
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
import numpy as np,pandas as pd
from scipy.ndimage import map_coordinates,gaussian_filter
os.chdir(Path(__file__).resolve().parent)
import warnings
warnings.filterwarnings('ignore',category=Warning)
for r in pd.read_csv('crossps.csv').itertuples():
 p=Path('stack');p.mkdir(exist_ok=True);f=p/r.url.rsplit('/',1)[-1]
 if not f.exists():
  a=requests.get(r.url,timeout=150);a.raise_for_status();f.write_bytes(a.content)
 with fits.open(f) as hd:
  h=hd[1];x,y=WCS(h.header).all_world2pix([r.ra],[r.dec],0)
  x0=max(int(x[0])-110,0);y0=max(int(y[0])-110,0)
  v=h.section[y0:int(y[0])+111,x0:int(x[0])+111].astype(float)
  im=gaussian_filter(v,2,truncate=3)-gaussian_filter(v,7,truncate=3)
  c=np.nanmedian(im);s=1.4826*np.nanmedian(abs(im-c))
  sc=map_coordinates((im-c)/s,[y-y0,x-x0],order=1,cval=np.nan)[0]
  print(r.file,round(sc,3));assert abs(sc-r.score)<.001
