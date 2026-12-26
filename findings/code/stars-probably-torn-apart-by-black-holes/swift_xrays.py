"""AT 2022czy: counts in each Swift XRT visit. Put the public event files (sw*xpc*_cl.evt.gz, HEASARC or the UK Swift archive) into the folder swift/."""
import glob,os,numpy as np,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy.wcs import WCS
from astropy.coordinates import SkyCoord;import astropy.units as u
RA,DE=185.50471,16.99556
c0=SkyCoord(RA,DE,unit='deg')
print('XRT PC, 30" circle, bkg 100-250", 0.3-1, 1-2, 2-10 keV; offaxis arcmin')
allc=[];out=[]
for f in sorted(glob.glob('swift/*xpc*.evt.gz')):
    h=fits.open(f);x=h['EVENTS'];hd=x.header;e=x.data
    i=[k for k in range(1,60) if hd.get(f'TTYPE{k}')=='X'][0]
    w=WCS(naxis=2);w.wcs.crpix=[hd[f'TCRPX{i}'],hd[f'TCRPX{i+1}']];w.wcs.crval=[hd[f'TCRVL{i}'],hd[f'TCRVL{i+1}']];w.wcs.cdelt=[hd[f'TCDLT{i}'],hd[f'TCDLT{i+1}']];w.wcs.ctype=['RA---TAN','DEC--TAN']
    ra,de=w.all_pix2world(e['X'],e['Y'],1);s=SkyCoord(ra,de,unit='deg').separation(c0).arcsec
    pi=e['PI'];T=hd['EXPOSURE'];o=os.path.basename(f)[2:13];mj=51910.00074+(hd['TSTART']+hd['TSTOP'])/2/86400
    off=SkyCoord(hd['RA_PNT'],hd['DEC_PNT'],unit='deg').separation(c0).arcmin
    k=30**2/(250**2-100**2);r=[]
    for lo,hi in ((30,100),(100,200),(200,1000)):
        z=(pi>=lo)&(pi<hi);r+= [int((z&(s<30)).sum()),(z&(s>100)&(s<250)).sum()*k]
    n=r[0]+r[2];b=r[1]+r[3];nb=int(((pi>=30)&(pi<200)&(s>100)&(s<600)).sum())
    out.append((o,mj,T,n,b));print(o,'%.2f T=%4d n=%3d b=%.2f rate=%.2f+-%.2f c/ks | <1keV %d 1-2keV %d 2-10keV %d(b%.1f) off=%.1f field=%d'%(mj,T,n,b,1e3*(n-b)/T,1e3*np.sqrt(n+.75)/T,r[0],r[2],r[4],r[5],off,nb))
o=np.array([(a[1],a[2],a[3],a[4]) for a in out])
for nm,z in (('2022',o[:,0]<59800),('mid23-Mar24',(o[:,0]>60000)&(o[:,0]<60440)),('Dec23-Mar24',(o[:,0]>60270)&(o[:,0]<60440)),('MayJul24',(o[:,0]>60440)&(o[:,0]<60530)),('after May24',o[:,0]>60440)):
    T,n,b=o[z,1].sum(),o[z,2].sum(),o[z,3].sum();print(nm,'visits',z.sum(),'T',T,'n',n,'b',round(b,1),'rate %.2f+-%.2f'%(1e3*(n-b)/T,1e3*np.sqrt(n+1)/T))
