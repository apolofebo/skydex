"""Own photometry on the ZTF image cutouts: all PS1 stars in the frame fitted together, brightness relative to the comparison stars."""
import numpy as np,pandas as pd,glob,os,requests,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
from scipy.optimize import least_squares
from multiprocessing import Pool
RA,DE=295.497285,32.673007
if not os.path.exists('ps1.tsv'):open('ps1.tsv','w').write(requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/349/ps1&-c=295.49731%2b32.673&-c.rs=45&-out=RAJ2000,DEJ2000,gmag,rmag,Nd&-out.max=2000',timeout=90).text)
R=[]
for l in open('ps1.tsv'):
    q=l.rstrip('\n').split('\t')
    try:R.append([float(q[0]),float(q[1]),float(q[2]) if q[2].strip() else np.nan,float(q[3]) if q[3].strip() else np.nan,int(q[4])])
    except (ValueError,IndexError):pass
R=np.array(R);R=R[(R[:,4]>=10)&(np.nanmin(R[:,2:4],1)<21.3)];R[:,2]=np.where(np.isfinite(R[:,2]),R[:,2],R[:,3]+1);R[:,3]=np.where(np.isfinite(R[:,3]),R[:,3],R[:,2]-1);I0=int(np.argmin(np.hypot((R[:,0]-RA)*np.cos(np.radians(DE)),R[:,1]-DE)))
def one(f):
    try:
        h=fits.open(f)[0];Z=h.data.astype(float);H=h.header;ny,nx=Z.shape;m=R[:,2 if 'g' in H['FILTER'].lower().replace('ztf_','') else 3];X,Y=WCS(H).all_world2pix(R[:,0],R[:,1],0);yy,xx=np.mgrid[:ny,:nx];g=float(H.get('GAIN',6.2));bg=np.median(Z);sg=1.4826*np.median(abs(Z-bg));V=np.maximum(sg**2+np.maximum(Z-bg,0)/g,1e-6);rel=10**(-.4*(m-m[I0]))
        ok=np.isfinite(Z)&(Z<4e4)&(np.hypot(xx-nx/2,yy-ny/2)<28);near=[j for j in range(len(R)) if -4<X[j]<nx+4 and -4<Y[j]<ny+4]
        def psf(x,y,w,b):r2=((xx-x)**2+(yy-y)**2)/w**2;return (1+r2)**-b*(b-1)/np.pi/w**2
        def scene(p):return p[0]*sum(rel[j]*psf(X[j]+p[1],Y[j]+p[2],p[3],p[4]) for j in near)+p[5]
        w0=float(H.get('SEEING',2))/1.01/2/(2**(1/3)-1)**.5
        p=least_squares(lambda p:((scene(p)-Z)/V**.5)[ok],[Z[int(round(Y[I0])),int(round(X[I0]))]*6+1,0,0,w0,3,bg],bounds=([0,-1.5,-1.5,.5,1.6,-1e5],[1e7,1.5,1.5,8,12,1e6]),loss='soft_l1',x_scale=[1000,.1,.1,.2,1,10],max_nfev=40).x
        A=np.stack([psf(X[j]+p[1],Y[j]+p[2],p[3],p[4])[ok] for j in near]+[np.ones(ok.sum()),(xx/nx-.5)[ok],(yy/ny-.5)[ok]],-1)/V[ok][:,None]**.5;y=(Z[ok])/V[ok]**.5
        # faint neighbours are held near their PS1 brightness
        n=len(near);pr=np.zeros((n,A.shape[1]));py=np.zeros(n)
        for a,j in enumerate(near):
            F=p[0]*rel[j];s=.15*F if (j!=I0 and rel[j]<.6) else 1e9;pr[a,a]=1/s;py[a]=F/s
        A=np.r_[A,pr];y=np.r_[y,py];C=np.linalg.inv(A.T@A);c=C@(A.T@y);i=near.index(I0);cp=[a for a,j in enumerate(near) if j!=I0 and .35<rel[j]<40 and np.hypot(X[j]-nx/2,Y[j]-ny/2)<26 and min(np.hypot(X[j]-X[k],Y[j]-Y[k]) for k in near if k!=j and rel[k]>.3*rel[j])>3]
        t=float(H['OBSJD'])+float(H['EXPTIME'])/2/86400;hjd=(Time(t,format='jd',scale='utc').tdb+Time(t,format='jd',scale='utc').light_travel_time(SkyCoord(RA,DE,unit='deg'),location=EarthLocation.of_site('palomar') if 0 else EarthLocation(lon=-116.863,lat=33.356,height=1712))).jd
        return (os.path.basename(f)[:-5],H['FILTER'][-1],int(H['FIELDID']),hjd,c[i],C[i,i]**.5,p[3]*2*(2**(1/p[4])-1)**.5,p[1],p[2],bg,sg,p[4],*[x for a in range(n) for x in ([c[a]] if a in cp else [])][:0]),{near[a]:c[a] for a in cp}
    except Exception as e:return repr(e)[:150]
if __name__=='__main__':
    L=sorted(glob.glob('cut/*.fits'));print(len(L),'stars',len(R),'target mags',R[I0])
    with Pool(12) as p:Q=p.map(one,L,chunksize=8)
    bad=[q for q in Q if isinstance(q,str)];print('failed',len(bad),bad[:2]);Q=[q for q in Q if not isinstance(q,str)];d=pd.DataFrame([q[0] for q in Q],columns='pid band field bjd flux err fwhm dx dy bg sg beta'.split());K=sorted({k for q in Q for k in q[1]});F=np.array([[q[1].get(k,np.nan) for k in K] for q in Q])
    out=[]
    for (b,fi),q in d.groupby(['band','field']):
        i=q.index.values
        if len(i)<20:continue
        G=F[i];use=np.isfinite(G).mean(0)>.9;G=np.log(np.where(G[:,use]>0,G[:,use],np.nan));z=np.zeros(len(i))
        for _ in range(8):
            r=G-z[:,None];r=r-np.nanmedian(r,0);s=1.4826*np.nanmedian(abs(r),0);W=1/(s**2+.004**2);z=z+np.nansum(r*W,1)/np.nansum(W*np.isfinite(r),1)
        q=q.assign(rel=q.flux/np.exp(z),rerr=q.err/np.exp(z));m=np.median(q.rel);q['rel']/=m;q['rerr']/=m;q['zp']=z;print(b,fi,len(q),'comparison stars',use.sum(),'their scatter',np.round(np.sort(s)[:6],3),'target scatter',(1.4826*np.median(abs(q.rel-1))).round(3),'err',q.rerr.median().round(3));out.append(q)
    pd.concat(out).to_csv('phot.csv',index=False,float_format='%.6f')
