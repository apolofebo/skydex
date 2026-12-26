"""Fetch the same 3.18–3.44 micron SCI planes as the previous sky diagnostic."""
from pathlib import Path
from io import BytesIO
from astropy.io import fits
import numpy as np,pandas as pd,hashlib,requests,warnings,os
ROOT=Path(__file__).resolve().parent
CACHE=Path(os.getenv('CUBE_CACHE',ROOT/'work'))
CACHE.mkdir(exist_ok=True)
URL='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/'
def part(name,a,b):
    r=requests.get(URL+name,headers={'Range':f'bytes={a}-{b}'},timeout=120)
    r.raise_for_status()
    if r.status_code==200:return r.content[a:b+1]
    assert r.headers.get('Content-Range','').startswith(f'bytes {a}-{b}/')
    return r.content
def cube(n):
    p=CACHE/(n+'.npz')
    if not p.exists():
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            h=fits.open(BytesIO(part(n,0,70000)))
            s=h[1].header
            assert s['EXTNAME']=='SCI' and s['BUNIT']=='MJy/sr'
            assert np.isclose(s['CDELT1']*3600,.1) and np.isclose(s['CDELT2']*3600,.1) and s['PC1_1']==-1 and s['PC2_2']==1
            x,y,z=(s['NAXIS'+str(i)] for i in [1,2,3])
            w=s['CRVAL3']+(np.arange(z)+1-s['CRPIX3'])*s['CDELT3']
            ii=np.flatnonzero((w>=3.18)&(w<=3.44))
            start=h[1].fileinfo()['datLoc']+ii[0]*x*y*4
            buf=part(n,start,start+len(ii)*x*y*4-1)
            im=np.frombuffer(buf,dtype='>f4').reshape(len(ii),y,x).astype('<f4')
            np.savez(p,im=im,w=w[ii],pa=s['PA_APER'])
    with np.load(p) as f:return f['im'],f['w'],float(f['pa'])

def load(row):
    im,w,pa=cube(row.file)
    assert hashlib.sha256(im.astype('>f4').tobytes()).hexdigest()==row.cube
    return im.astype(float),w,pa
