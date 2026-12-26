"""AT 2022czy: Swift UVOT, filter uvm2, 5 and 12 arcsec circles, corrected by three stars in the same images. The visits from 30 November 2023 to 14 March 2024 were taken with unsteady pointing: their images are smeared and are not used. Put the public images (sw*um2_sk.img.gz) into the folder swift/."""
import glob,os,numpy as np,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter,maximum_filter
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
RA,DE=185.50471,16.99556;cd=np.cos(np.radians(DE))
f0='swift/sw00015071023um2_sk.img.gz'
h=fits.open(f0);d=h[1].data.astype(float);w=WCS(h[1].header);g=gaussian_filter(d,2);m=np.median(g[g>0]);s=1.4826*np.median(abs(g[g>0]-m))
y,x=np.where((g==maximum_filter(g,15))&(g>m+15*s));r,dd=w.all_pix2world(x,y,0);sep=np.hypot((r-RA)*cd,dd-DE)*3600
C=[(a,b) for a,b,q in zip(r,dd,sep) if 15<q<420]
F=sorted(glob.glob('swift/*um2_sk.img.gz'))
def ph(D,W,sc,ra,de,rad):
    x,y=W.all_world2pix(ra,de,0);H=int(45/sc);x0,y0=int(x),int(y);S=D[y0-H:y0+H+1,x0-H:x0+H+1];
    if S.shape!=(2*H+1,2*H+1):return np.nan,np.nan
    Y,X=np.ogrid[:2*H+1,:2*H+1];R=np.hypot(X-(x-x0+H),Y-(y-y0+H))*sc;an=(R>22)&(R<42);v=S[an];b=v[v<=np.percentile(v,97)].mean();a=R<rad
    return S[a].sum()-b*a.sum(),b*a.sum()
fig,ax=plt.subplots(3,5,figsize=(15,9));ax=ax.ravel();q=0;tab={}
for f in F:
    o=os.path.basename(f)[2:13];h=fits.open(f);T=0;im=None;res={}
    for e in h[1:]:
        if e.data is None:continue
        D=e.data.astype(float);W=WCS(e.header);sc=abs(e.header['CDELT2'])*3600;ex=e.header['EXPOSURE'];T+=ex
        for i,p in enumerate([(RA,DE)]+C):
            for rad in (5,12):
                n,b=ph(D,W,sc,*p,rad);t=res.setdefault((i,rad),[0,0]);t[0]+=n;t[1]+=b
        x,y=W.all_world2pix(RA,DE,0);x,y=int(x),int(y);c=D[y-90:y+91,x-90:x+91]
        if c.shape==(181,181):im=c if im is None else im+c
    tab[o]=(T,{k:v[0]/T for k,v in res.items()},{k:np.sqrt(max(v[0]+v[1],1))/T for k,v in res.items()})
    if T>850 and q<15 and im is not None:ax[q].imshow(gaussian_filter(im,1),origin='lower',cmap='gray_r',vmin=0,vmax=np.percentile(im,99.7));ax[q].plot(90,90,'ro',mfc='none',ms=14);ax[q].set_title(o+' T=%d'%T);q+=1
plt.tight_layout();plt.savefig('um2.png',dpi=55)
good=['00015071008','00015071023','00015071025','00015071027'];ref={(i,r):np.median([tab[o][1][(i,r)] for o in good]) for i in range(1,len(C)+1) for r in (5,12)}
use=[i for i in range(1,len(C)+1) if ref[(i,5)]>.12]
print('controls',len(use))
for o,(T,R,E) in tab.items():
    s=[];
    for r in (5,12):
        k=np.array([R[(i,r)]/ref[(i,r)] for i in use]);k=k[np.isfinite(k)];c=np.median(k) if len(k) else np.nan;a=R[(0,r)]/c;e=np.hypot(E[(0,r)]/c,a*(1.25*np.std(k)/np.sqrt(max(len(k),1))/c if c>0 else 0))
        s.append('r=%d: ctrl %.2f (n%d) raw %.4f corr %.4f+-%.4f AB %.2f'%(r,c,len(k),R[(0,r)],a,e,18.54-2.5*np.log10(a) if a>0 else np.nan))
    print(o,'T=%4d'%T,' | '.join(s))
