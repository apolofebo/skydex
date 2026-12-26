"""Extract the unoccupied sky at each prediction from an alternate DECam exposure."""
from frames import *
from astropy.io import fits
targets=[]
for i,j in enumerate([1,0,1]):
    r=new.iloc[j].copy()
    ref=new.iloc[i]
    if i==2:
        r.key+='_at2'
        r.url=r.url.rsplit(',',1)[0]+',5'
        r.ext='S26'
        r.sha256='8e846417cc863e0fb790111ae8bb45dd7420992ad33c91f8e15ea6a5547fd491'
    w,a=get(r)
    f=cache/(r.key+'.fits')
    fw=fits.getheader(f,1)['FWHM']
    sky=np.array([ref.ra0,ref.dec0])
    x,y=w.all_world2pix([sky],0)[0]
    meta=SimpleNamespace(nm=ref.key,mjd=r.mjd,x=x,y=y,fw=fw)
    shift,n,rms=calib(w,a,meta)
    print(i,r.key,r.ext,n,rms,fw)
    p=stamp(a,w,shift,sky,35,.263)
    targets.append(dict(key=ref.key,source=r.key,url=r.url,nref=n,rms=rms,fw=fw,sha256=r.sha256))
    if i==0: stamps={}
    stamps[ref.key]=p.ravel()
pd.DataFrame(targets).to_csv('templates.csv',index=False)
pd.DataFrame(stamps).to_csv('empty.csv',index=False,float_format='%.3f')
