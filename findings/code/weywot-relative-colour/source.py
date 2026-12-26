"""Hubble WFPC2/PC1 image samples and local empirical point spread functions."""
from pathlib import Path
import io,hashlib,argparse
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
PSF='https://www.stsci.edu/~jayander/HST1PASS/LIB/PSFs/STDPSFs/WFPC2/STDPSF_WFPC2_{}.fits'
HST='https://s3.amazonaws.com/stpubdata/hst/public/ua20/{0}/{0}_c0m.fits'
def raw(url,path,checksum):
    if path is None:
        import requests
        r=requests.get(url,timeout=120)
        r.raise_for_status()
        data=r.content
    else:
        data=path.read_bytes()
    assert hashlib.sha256(data).hexdigest()==checksum
    return data
def extract(local):
    from astropy.io import fits
    from astropy.wcs import WCS
    t=pd.read_csv(ROOT/'frames.csv')
    out=[]
    for r in t.itertuples():
        file=local/'raw'/(r.id+'_c0m.fits') if local else None
        buf=raw(HST.format(r.id),file,r.sha)
        with fits.open(io.BytesIO(buf)) as h:
            assert h[0].header['FILTNAM1']==r.band
            assert h[0].header['ATODGAIN']==7.
            assert h[1].header['DETECTOR']==1
            assert h[0].header['PROPOSID']==11169
            assert h[0].header['EXPTIME']==r.sec
            assert abs(.5*(h[0].header['EXPSTART']+h[0].header['EXPEND'])-r.mjd)<1.e-7
            w=WCS(h[1].header,h,naxis=2)
            q=w.all_pix2world([[r.x,r.y],[r.x+1,r.y],[r.x,r.y+1]],0)
            cd=(q[1:]-q[0]).T*3600
            cd[0]*=np.cos(np.radians(q[0,1]))
            np.testing.assert_allclose(cd.ravel(),[r.xx,r.xy,r.yx,r.yy],atol=1.e-6)
            out.append(h[1].data[r.y-19:r.y+20,r.x-19:r.x+20].ravel())
    np.savetxt(ROOT/'pixels.csv',out,delimiter=',',fmt='%.7g')
    p=[]
    for r in pd.read_csv(ROOT/'library.csv').itertuples():
        file=local/(r.band+'.fits') if local else None
        data=raw(PSF.format(r.band),file,r.sha)
        assert data[2800:2803]==b'END'
        # PC1 is the lower left of the virtual detector mosaic.
        a=np.frombuffer(data,dtype='>f4',offset=2880,count=36*101**2).reshape(6,6,101,101).astype(float)
        x,y=(280-50)/375,(263-50)/375
        z=(1-x)*(1-y)*a[0,0]+x*(1-y)*a[0,1]+(1-x)*y*a[1,0]+x*y*a[1,1]
        p.append(z)
    np.savetxt(ROOT/'psfs.csv',np.vstack(p),delimiter=',',fmt='%.7g')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--cache',type=Path)
    extract(parser.parse_args().cache)
