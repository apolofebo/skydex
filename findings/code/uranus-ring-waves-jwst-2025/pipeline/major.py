import sys,numpy as np,os
sys.path.insert(0,os.path.expanduser('work/code')); from geom import *; from astro2 import CEN
from jplephem.spk import SPK
k=SPK.open(H+'spk/ura182x.bsp')
def mv(n,jd): return np.asarray(k[7,n].compute(jd))[:3]-np.asarray(k[7,799].compute(jd))[:3]
if __name__=='__main__':
    for j in (1,5,10,11,16):
        m=meta('sw',j); o=Obs(m); cam=Cam('sw',m['ROLL_REF']+0.34481904); cl=Cam('lw',m['ROLL_REF']+0.02319705); T=dtimes(m)[[0,9],4]
        for n,nm in ((701,'Ariel'),(702,'Umbriel'),(703,'Titania'),(704,'Oberon'),(705,'Miranda')):
            xi,eta=o.proj(mv(n,o.emit(T))); x,y=cam.sky2pix(xi,eta,*CEN[j]); print(j,nm,'sep %.2f arcsec'%np.hypot(xi[0],eta[0]),'pix start (%.0f,%.0f) end (%.0f,%.0f)'%(x[0],y[0],x[1],y[1]))
