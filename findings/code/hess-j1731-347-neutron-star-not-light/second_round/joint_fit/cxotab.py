# Chandra tables: counts, exposure-corrected area using simple vignetting-free chip mask with dither (star chip + neighbours of ACIS-I)
import numpy as np, glob, sys
from astropy.io import fits
H='work/halo/'
def load(ob):
    f=glob.glob(f'work/cxo/obs/{ob}/repro/*repro_evt2.fits')[0]
    with fits.open(f) as h:
        d=h['EVENTS'].data; hd=h['EVENTS'].header
        o={c:np.array(d[c]) for c in ('x','y','energy','ccd_id','chipx','chipy','time')}; o['exp']=hd['EXPOSURE']; o['hd']=hd
    return o
if __name__=='__main__':
    for ob in ('9139','22423'):
        d=load(ob); 
        s=(d['energy']>2300)&(d['energy']<7000)&(d['ccd_id']<4); t=d['time'][s]; H1,e=np.histogram(t,bins=np.arange(t.min(),t.max(),259.28*2)); print(ob,'rate/518s med',np.median(H1),'max',H1.max(),'n>1.3med',(H1>1.3*np.median(H1)).sum(),'of',len(H1))
        s9=(d['energy']>9500)&(d['energy']<12000); print('  9.5-12 keV counts per ccd',[(c,int((s9&(d['ccd_id']==c)).sum())) for c in np.unique(d['ccd_id'])])
