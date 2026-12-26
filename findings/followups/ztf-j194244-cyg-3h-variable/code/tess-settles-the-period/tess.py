"""TESS full-frame cutouts: light of the target pixel area minus local background, and period search. Each sector: PRF-weighted flux in raw e/s so blending does not matter."""
import numpy as np,tesspix as tp,os,sys
from astropy.wcs import WCS
RA,DE=295.68695,31.77757;SEC=(14,40,41,54,55,74,75,81)
def get(s):
    o=f'tpix{s}.npz'
    if not os.path.exists(o):
        h=tp.cutout('ztfj1942',s,RA,DE);d=h[1].data;w=WCS(h[2].header);t=d['TIME'].astype(float);F=d['FLUX'].astype(float);q=d['QUALITY'];ok=np.isfinite(t)&np.isfinite(F).all((1,2))&(q==0);x,y=w.all_world2pix(RA,DE,0);np.savez_compressed(o,t=t[ok],F=F[ok].astype('f4'),x=x,y=y);os.remove(f'{tp.CACHE}ztfj1942_s{s}.fits')
    z=np.load(o);return z['t'],z['F'],float(z['x']),float(z['y'])
if __name__=='__main__':
    for s in SEC:
        t,F,x,y=get(s);print(s,len(t),round(np.median(np.diff(t))*1440,1),round(x,2),round(y,2),'flux/pix',round(float(np.median(F[:,7,7])),0),flush=True)
