import numpy as np,glob,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy.wcs import WCS
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
S=[2,29,69,96,106,107];F,A=plt.subplots(6,2,figsize=(16,16),width_ratios=[5,1])
for k,s in enumerate(S):
    h=fits.open(glob.glob(f'ux/t/{s}/*.fits')[0]);d=h[1].data;t=d['TIME'];c=d['FLUX'].astype(float);q=(d['QUALITY']==0)&np.isfinite(t)&(np.nansum(c,(1,2))>0);t=t[q];c=c[q]
    x,y=WCS(h[2].header).all_world2pix([[.642944,-30.429217]],0)[0];nb=WCS(h[2].header).all_world2pix([[.650636,-30.430863]],0)[0]
    b=int(max(1,round((1/24)/np.median(np.diff(t)))));n=len(t)//b*b;t=t[:n].reshape(-1,b).mean(1);c=c[:n].reshape(-1,b,11,11).mean(1)
    med=np.median(c,0);fa=med<np.percentile(med,25);bg=np.median(c[:,fa],1);c=c-bg[:,None,None];ok=bg<np.percentile(bg,90);t=t[ok];c=c[ok]
    yy,xx=np.mgrid[:11,:11];f=c[:,np.hypot(yy-y,xx-x)<1.6].sum(1);am=np.percentile(c,97,0)-np.percentile(c,3,0)
    m=np.clip(am-np.median(am),0,None)*(np.hypot(xx-x,yy-y)<2.6);print(s,len(t),'flux %.0f range %.0f max drop %.2f'%(np.median(f),np.ptp(f),1-f.min()/np.percentile(f,97)),'star(%.1f,%.1f) neigh(%.1f,%.1f) var-centroid(%.1f,%.1f)'%(x,y,*nb,(m*xx).sum()/m.sum(),(m*yy).sum()/m.sum()))
    A[k,0].plot(t,f/np.percentile(f,97),'.',ms=3);A[k,0].set_title(f'S{s}');A[k,1].imshow(am,origin='lower');A[k,1].plot(x,y,'r+');A[k,1].plot(*nb,'wx');np.savetxt(f'ux/lc{s}.txt',np.c_[t,f])
F.tight_layout();F.savefig('ux/tess.png',dpi=60)
