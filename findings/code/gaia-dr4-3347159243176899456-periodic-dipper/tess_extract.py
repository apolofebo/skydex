import numpy as np,glob,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle as LS
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
fl=sorted(glob.glob('tess/b*/*.fits'));F,A=plt.subplots(len(fl),2,figsize=(15,2.3*len(fl)),width_ratios=[5,1]);res={}
for k,p in enumerate(fl):
    h=fits.open(p);d=h[1].data;t=d['TIME'];c=d['FLUX'].astype(float);q=(d['QUALITY']==0)&np.isfinite(t)&(np.nansum(c,(1,2))>0);t=t[q];c=c[q]
    w=WCS(h[2].header);x,y=w.all_world2pix([[87.8958987,15.0501274]],0)[0];nx,ny=w.all_world2pix([[87.8958987+0,15.0501274]],0)[0]
    b=int(max(1,round((1/24)/np.median(np.diff(t)))));n=len(t)//b*b;t=t[:n].reshape(-1,b).mean(1);c=c[:n].reshape(-1,b,11,11).mean(1)
    med=np.median(c,0);faint=med<np.percentile(med,20);bg=np.median(c[:,faint],1);c=c-bg[:,None,None]
    ok=bg<np.percentile(bg,85);t=t[ok];c=c[ok]
    yy,xx=np.mgrid[:11,:11];ap=np.hypot(xx-x,yy-y)<1.3;f=c[:,ap].sum(1)
    # remove slow systematics: median filter 6 d in time
    base=np.array([np.median(f[abs(t-u)<3]) for u in t]);r=f-base
    fr=np.linspace(.12,3,20000);ls=LS(t,r);pw=ls.power(fr);P=1/fr[pw.argmax()]
    D=c-np.array([[np.median(c[:,j,i]) for i in range(11)] for j in range(11)]);am=np.zeros((11,11))
    s=np.array([np.ones_like(t),np.sin(2*np.pi*t/1.5929),np.cos(2*np.pi*t/1.5929)]).T
    co=np.linalg.lstsq(s,c.reshape(len(t),-1)-np.median(c,0).ravel(),rcond=None)[0];am=np.hypot(co[1],co[2]).reshape(11,11)
    m=np.clip(am-np.median(am),0,None);z=np.hypot(xx-x,yy-y)<2.6;cx=(m*xx*z).sum()/(m*z).sum();cy=(m*yy*z).sum()/(m*z).sum()
    print(p.split('/')[-1][:11],len(t),'best P %.3f (%.2f)'%(P,pw.max()),'power@1.593 %.2f @2.667 %.2f'%(LS(t,r).power(1/1.593),LS(t,r).power(1/2.667)),'p2p e/s %.1f aper flux %.0f'%(np.percentile(r,98)-np.percentile(r,2),np.median(f)),'signal centroid offset px %.2f %.2f'%(cx-x,cy-y))
    A[k,0].plot(t,r,'.',ms=3);A[k,0].set_title(p.split('/')[-1][:11],fontsize=8);A[k,1].imshow(am,origin='lower');A[k,1].plot(x,y,'r+')
    np.savetxt(f'tess/lc_{p.split("/")[-1][6:10]}.txt',np.c_[t,r])
F.tight_layout();F.savefig('tess/all.png',dpi=70)
