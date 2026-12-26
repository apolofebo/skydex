"""Fetch relevant image slices from MAST and the ACE-FTS solar atlas."""
from pathlib import Path
from io import BytesIO
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
import numpy as np,pandas as pd,hashlib,requests,warnings,json
ROOT=Path(__file__).resolve().parent
CACHE=ROOT/'work'
CACHE.mkdir(exist_ok=True)
URL='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/'
SOL='https://databace.scisat.ca/solarspectrum/ace-solar-spectrum.txt'
def part(name,a,b):
    r=requests.get(URL+name,headers={'Range':f'bytes={a}-{b}'},timeout=120)
    r.raise_for_status()
    if r.status_code==200:return r.content[a:b+1]
    assert r.headers.get('Content-Range','').startswith(f'bytes {a}-{b}/')
    return r.content
def sha(b):
    return hashlib.sha256(b).hexdigest()
def data(n,field):
    base=n.split('_nrs1')[0]+'_nrs1'
    kind,suffix,start={'rate':('_rate.fits','.dat',25920),'dq':('_rate.fits','.dq',33589440),
         'wave':('_cal.fits','.wav',117504000),'cal':('_cal.fits','.caldat',31680),
         'caldq':('_cal.fits','.caldq',33595200)}[field]
    path=CACHE/(base+kind+suffix)
    if not path.exists():
        block=part(base+kind,start,start+2048**2*4-1)
        assert len(block)==2048**2*4
        path.write_bytes(block)
    return np.memmap(path,mode='r',dtype='>i4' if field.endswith('dq') else '>f4',shape=(2048,2048))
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
def item(r):
    row=dict(file=r.file)
    fields=['rate','wave','dq']
    if r.visit in [13,16]:fields+=['cal','caldq']
    if r.visit in [4,5,6]:fields=[]
    for k in fields:
        row[k]=sha(data(r.file,k).tobytes())
    im,w,pa=cube(r.file)
    row['cube']=sha(im.astype('>f4').tobytes())
    print('Checked',r.file,flush=True)
    return row
def main():
    df=pd.read_csv(ROOT/'input.csv')
    with ThreadPoolExecutor(2) as ex:result=pd.DataFrame(list(ex.map(item,df.itertuples())))
    sol=CACHE/'ace.txt'
    if not sol.exists():
        r=requests.get(SOL,timeout=120)
        r.raise_for_status()
        sol.write_bytes(r.content)
    assert sha(sol.read_bytes())=='a612786526c01b92e5b4f709627ce03448b89362b1fffc064cf9e9b379f6463f'
    expected=ROOT/'checksums.csv'
    if expected.exists():
        pd.testing.assert_frame_equal(result.fillna(''),pd.read_csv(expected).fillna(''))
    else:result.to_csv(expected,index=False)
if __name__=='__main__':main()
