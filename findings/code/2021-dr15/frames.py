"""Optional remeasurement of the 12 individual DECam detectors."""
import os, sys, hashlib, warnings, requests
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from astropy.time import Time
from measure import *
from types import SimpleNamespace
warnings.filterwarnings('ignore',category=FITSFixedWarning)
cache=Path(sys.argv[1]).resolve()
os.chdir(Path(__file__).resolve().parent)
cache.mkdir(parents=True,exist_ok=True)
data=pd.read_csv('images.csv')
new=data[~data.record].reset_index(drop=True)
mid=new.loc[:1,['ra0','dec0']].mean().values
scale=np.array([np.cos(np.deg2rad(mid[1])),1])*3600
def get(r):
    f=cache/(r.key+'.fits')
    if not f.exists():
        rep=requests.get(r.url,timeout=150)
        rep.raise_for_status()
        assert rep.content.startswith(b'SIMPLE')
        f.write_bytes(rep.content)
    with fits.open(f) as h:
        assert h[1].name==r.ext
        a=h[1].data
        assert hashlib.sha256(a.astype('<f4').tobytes()).hexdigest()==r.sha256
        dt=Time(h[0].header['DATE-OBS']).mjd+h[0].header['EXPTIME']/172800
        assert abs(dt-r.mjd)<1.e-8
        return WCS(h[1].header),a
def stamp(a,w,shift,center,size,pix):
    y,x=np.mgrid[size:-size-1:-1,size:-size-1:-1]
    fac=3600*np.array([np.cos(np.deg2rad(center[1])),1])
    pp=w.all_world2pix(center+np.c_[x.ravel(),y.ravel()]*pix/fac,0)+shift
    t=map_coordinates(a,pp.T[::-1],order=1,cval=np.nan).reshape(x.shape)
    return (t-np.nanmedian(t))/(1.4826*np.nanmedian(abs(t-np.nanmedian(t))))
def passed(n,rms,dist,rel,sn,score):
    return n>=5 and rms<.2 and dist*.263<.8 and .60<=rel<=1.45 and sn>5 and score>4
def build():
    rng=np.random.default_rng(790)
    angle=rng.uniform(0,np.pi*2,1023)
    radius=np.sqrt(rng.uniform(5**2,18**2,1023))
    offsets=np.c_[np.cos(angle)*radius,np.sin(angle)*radius]
    table=pd.DataFrame(np.vstack([[0.,0.],offsets]),columns=['east','north'])
    stamps={}
    for r in data.itertuples():
        sky=np.array([r.ra0,r.dec0])
        w,a=get(r)
        x,y=w.all_world2pix([sky],0)[0]
        meta=SimpleNamespace(nm=r.key,mjd=r.mjd,x=x,y=y,fw=r.fw)
        shift,n,rms=calib(w,a,meta)
        scores=sigma_measure(a,w,meta,shift,sky)
        assert n==r.nref and abs(rms-r.rms)<.0001
        ok=np.zeros(len(scores),dtype=int)
        coords=np.array([sky]) + table[['east','north']].values/[3600*np.cos(np.deg2rad(r.dec0)),3600]
        points=w.all_world2pix(coords,0)+shift
        for j in np.flatnonzero((scores>4)|(np.arange(len(scores))==0)):
            cx,cy,dist,rel,pk,sn,sc=cent(a,*points[j],r.fw)
            ok[j]=int(passed(n,rms,dist,rel,sn,scores[j]))
            if j==0:
                rd=w.all_pix2world([[cx-shift[0],cy-shift[1]]],0)[0]
                assert np.max(abs(rd-[r.ra,r.dec]))*3600<.001
                assert abs(sn-r.sn)<.002 and ok[0]==r.used
        print(r.key,'target',ok[0],'shifted',ok[1:].sum(),flush=True)
        table[r.key]=scores
        table[r.key+'_ok']=ok
        stamps[r.key]=stamp(a,w,shift,sky,35,.263).ravel()
        if r.key in set(new.key[:2]):
            field=stamp(a,w,shift,mid,115,.30)
            np.savetxt('field%d.csv'%list(new.key).index(r.key),field,fmt='%.3f',delimiter=',')
    table.to_csv('control_scores.csv',index=False,float_format='%.6f')
    pd.DataFrame(stamps).to_csv('patches.csv',index=False,float_format='%.3f')
if __name__=='__main__':
    build()
