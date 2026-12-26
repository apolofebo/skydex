"""Use published calibrated FLC images, producing small native cutouts and effective PSFs."""
from pathlib import Path
import io, hashlib
import numpy as np
import pandas as pd
import argparse
import requests

ROOT=Path(__file__).resolve().parent
MAST='https://s3.amazonaws.com/stpubdata/hst/public/{0}/{1}/{1}_flc.fits'
PSF='https://www.stsci.edu/~jayander/HST1PASS/LIB/PSFs/STDPBFs/WFC3UV/STDPBF_WFC3UV_{}.fits'
BANDS=['F606W','F814W']
FOCI=range(2,9)
# UVIS2 detector positions for five sets of interpolated point-source responses.
LOC={'small':(256,256),'large':(512,512),'full':(2048,1024),'F606W':(512,512),'F814W':(512,512)}

def fetch(url,filehash):
    r=requests.get(url,timeout=120)
    r.raise_for_status()
    assert hashlib.sha256(r.content).hexdigest()==filehash
    return r.content

def eplane(raw,band):
    n=9 if band=='F606W' else 10
    # STDPBFs have a one-block header and IEEE big-endian float samples.
    assert raw.startswith(b'SIMPLE') and raw[2800:2803]==b'END'
    z=np.frombuffer(raw,dtype='>f4',count=n*56*101*101,offset=2880)
    return z.reshape(n,8,7,101,101).astype(float)

def local(s,x,y):
    grid=np.array([0,682,1365,2048,2731,3413,4096])
    i,j=np.searchsorted(grid,[x,y])-1
    a=(x-grid[i])/(grid[i+1]-grid[i])
    b=(y-grid[j])/(grid[j+1]-grid[j])
    p=s[list(FOCI)]
    return ((1-b)*((1-a)*p[:,j,i]+a*p[:,j,i+1])+b*((1-a)*p[:,j+1,i]+a*p[:,j+1,i+1]))

def libraries(path=None):
    s=[]
    for band in BANDS:
        url=PSF.format(band)
        expected=pd.read_csv(ROOT/'library.csv').set_index('band').loc[band,'sha256']
        raw=fetch(url,expected) if path is None else (path/('b'+band+'.fits')).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==expected
        s.append(eplane(raw,band))
    # Retain ±10 pixels of 4x sampled effective profile. Integers are millionths.
    for tag,(x,y) in LOC.items():
        fs=[local(grid,x,y) for grid in s]
        p=fs[BANDS.index(tag)] if tag in BANDS else .55*fs[0]+.45*fs[1]
        out=np.rint(1e6*p[:,10:-10,10:-10]).astype(int)
        np.savetxt(ROOT/('psf_'+tag+'.csv'),out.reshape(-1,81),delimiter=',',fmt='%d')

def crop(row,cache=None):
    if cache is not None:
        h=np.load(cache/(row.id+'.npz'))
        assert h['sha256'].item()==row.sha256
        img=h['im']
    else:
        from astropy.io import fits
        raw=fetch(MAST.format(row.id[:4],row.id),row.sha256)
        with fits.open(io.BytesIO(raw)) as h:
            assert h[0].header['FILTER']==row.filt
            assert h[1].header['CCDCHIP']==2
            img=h[1].data[row.y0-38:row.y0+39,row.x0-38:row.x0+39]
    x,y=row.cx,row.cy
    return (img[y-8:y+9,x-8:x+9].astype(float)-float(np.median(img))).ravel()

def cutouts(cache=None):
    tab=pd.read_csv(ROOT/'frames.csv')
    a=np.stack([crop(r,cache) for r in tab.itertuples()])
    np.savetxt(ROOT/'detector.csv',a,delimiter=',',fmt='%.6f')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--local-images',type=Path)
    parser.add_argument('--local-psfs',type=Path)
    args=parser.parse_args()
    libraries(args.local_psfs)
    cutouts(args.local_images)
