"""Green/red amplitude ratio for a hot star that pulsates: temperature change only, model atmospheres, g and r bands."""
import numpy as np,requests,os
from astropy.io import fits
W=np.arange(3200.,11000.,5.);sv='https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/ck04models/ckp00/ckp00_%d.fits'
def sp(T):
    p=f'ck/p00_{T}.fits'
    if not os.path.exists(p):open(p,'wb').write(requests.get(sv%T,timeout=120).content)
    h=fits.open(p)[1].data;return np.interp(W,h['WAVELENGTH'],h['g50'])
def m(F,a,b):k=(W>a)&(W<b);return -2.5*np.log10((F*W)[k].sum())
for T in(25000,28000,32000):
    a,b=sp(T-1000),sp(T+1000);g,r=[m(a,*x)-m(b,*x) for x in((4090,5520),(5600,7310))];R=2.17*.0  ;print(T,'temperature only g/r %.3f'%(g/r),'mag per 1000 K',round(r/2,4))
