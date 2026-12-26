"""Which mistake makes the QLP clock wrong? Rebuild the light-travel correction with candidate mistakes and compare with what QLP applied."""
import sys,numpy as np
from astropy.time import Time;from astropy.coordinates import get_body_barycentric_posvel
from cmp import pair
C=299792.458;eps=np.radians(23.4392911)
def E(t):
    p,v=get_body_barycentric_posvel('earth',Time(2457000+t,format='jd',scale='tdb'));return p.xyz.to_value('km').T,v.xyz.to_value('km/s').T
def n(ra,de):a,d=np.radians([ra,de]);return np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)])
toecl=np.array([[1,0,0],[0,np.cos(eps),np.sin(eps)],[0,-np.sin(eps),np.cos(eps)]])
def models(t,ra,de):
    p,v=E(t);k=n(ra,de);return {'right':p@k/C,'none':0*t,'ecliptic file':(p@toecl.T)@k/C,'reversed sign':-p@k/C,'velocity':v@k/C,'one year late':E(t-365.25)[0]@k/C,'half year':E(t-182.6)[0]@k/C}
if __name__=='__main__':
    ra,de=287.828128,42.457324
    for s in(14,40,80,81):
        c,q,t,k,o=pair(158631654,s);i=np.linspace(0,len(t)-1,6).astype(int);t0=t[i]-k[i]/86400;a=(q[i]-t0)*86400
        print('S',s,'applied by QLP',a.round(1))
        for m,x in models(t0,ra,de).items():print('   %-14s'%m,x.round(1),'left',(a-x).round(1))
