"""Step 1. Read the DESI DR1 AGN/Galaxy Classification catalogue (agnqso_desi.fits, v1.0) and keep good galaxy and quasar spectra.

Download first (8.7 GB) from https://data.desi.lbl.gov/public/dr1/vac/dr1/agnqso/v1.0/
into the working directory. Writes d0.npy to d11.npy. The other steps read these files from the same directory.
"""
import numpy as np
from astropy.io import fits
FILE='agnqso_desi.fits'
with fits.open(FILE,memmap=True) as h:
    N=h[1].header['NAXIS2'];b=h[1].fileinfo()['datLoc'];e2=h[2].fileinfo()['hdrLoc'];d2=h[2].fileinfo()['datLoc'];h1=h[1].fileinfo()['hdrLoc']
M=np.memmap(FILE,np.uint8,'r')
def rd(off,n): return np.array(M[off:off+n])
def dt(hb):
    names=[];forms=[]
    for k in range(0,len(hb),80):
        c=hb[k:k+80].decode('latin1')
        if c.startswith('TTYPE'): names.append(c.split("'")[1].strip())
        if c.startswith('TFORM'): forms.append(c.split("'")[1].strip())
    m={'K':'>i8','D':'>f8','E':'>f4','J':'>i4','I':'>i2','L':'S1'}
    return np.dtype([(n,('S'+f[:-1]) if f.endswith('A') else m[f[-1]]) for n,f in zip(names,forms)])
A=dt(rd(h1,b-h1).tobytes()); B=dt(rd(e2,d2-e2).tobytes())
from multiprocessing import Pool
ka=['TARGETID','SURVEY','PROGRAM','HEALPIX','Z','ZERR','ZWARN','SPECTYPE','AGN_MASKBITS','OPT_UV_TYPE','TARGET_RA','TARGET_DEC','COADD_EXPTIME','LS_ID','DESI_TARGET']
def job(j):
    n0=j*1500000; n1=min(N,n0+1500000)
    if n0>=n1: return None
    a=rd(b+n0*A.itemsize,(n1-n0)*A.itemsize).view(A); c=rd(d2+n0*B.itemsize,(n1-n0)*B.itemsize).view(B)
    ok=(a['COADD_FIBERSTATUS']==0)&(a['ZCAT_PRIMARY']==b'T')&((a['ZWARN']==0)|(a['ZWARN']==4))&(a['Z']>0.003)&(a['SPECTYPE']!=b'STAR')
    bad=(a['TARGETID'][:1000]!=c['TARGETID'][:1000]).sum()
    dta=[(k,A[k].newbyteorder('=')) for k in ka]+[(k,B[k].newbyteorder('=')) for k in B.names[3:]]
    o=np.empty(ok.sum(),dtype=dta)
    for k in ka:o[k]=a[k][ok]
    for k in B.names[3:]:o[k]=c[k][ok]
    np.save(f'd{j}.npy',o); return len(o),int(bad)
if __name__=='__main__':
    with Pool(4) as p: print(p.map(job,range(12)))
