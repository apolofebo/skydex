"""Download 15x15-pixel TESS cutouts (TESScut) of the six stars, every sector."""
import numpy as np,requests,zipfile,io,os,pandas as pd
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
def one(a):
    tic,ra,de,k=a;f=f'{tic}/s{k}.npz'
    if os.path.exists(f):return
    for _ in range(4):
        try:
            r=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=ra,dec=de,y=15,x=15,units='px',sector=k),timeout=500);z=zipfile.ZipFile(io.BytesIO(r.content));h=fits.open(io.BytesIO(z.read(z.namelist()[0])));d=h[1].data
            np.savez(f,t=d['TIME'],c=d['TIMECORR'],F=d['FLUX'].astype('f4'),q=d['QUALITY'],cam=[h[0].header['CAMERA'],h[0].header['CCD']]);print(tic,k,len(d),flush=True);return
        except Exception as e:print(tic,k,repr(e)[:100],flush=True)
if __name__=='__main__':
    J=[]
    for d in('three-triples','three-more-triples'):
        for r in pd.read_csv(d+'/catalog.csv').itertuples():
            os.makedirs(str(r.tic),exist_ok=True);s=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/sector',params=dict(ra=r.ra_deg,dec=r.dec_deg),timeout=100).json()['results'];J+=[(r.tic,r.ra_deg,r.dec_deg,int(x['sector'])) for x in s]
    with ThreadPoolExecutor(6) as p:list(p.map(one,J))
