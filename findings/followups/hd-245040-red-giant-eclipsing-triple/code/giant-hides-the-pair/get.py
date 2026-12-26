"""Download 15x15-pixel TESS cutouts (TESScut) of HD 245040."""
import numpy as np,requests,zipfile,io,os,sys
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
def one(k):
    f=f's{k}.npz'
    if os.path.exists(f):return
    for _ in range(2):
        try:
            r=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=83.6345,dec=11.6927,y=15,x=15,units='px',sector=k),timeout=300);z=zipfile.ZipFile(io.BytesIO(r.content));h=fits.open(io.BytesIO(z.read(z.namelist()[0])));d=h[1].data
            np.savez(f,t=d['TIME'],c=d['TIMECORR'],F=d['FLUX'].astype('f4'),q=d['QUALITY']);print(k,len(d),flush=True);return
        except Exception as e:print(k,repr(e)[:100],flush=True)
with ThreadPoolExecutor(5) as p:list(p.map(one,map(int,sys.argv[1:])))
