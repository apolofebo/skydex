"""Own photometry on ZTF image cutouts: every Gaia and Pan-STARRS star in the frame fitted together, at places moved for proper motion. The white dwarf and its 3.1-arcsec neighbour are both free."""
import numpy as np,pandas as pd,glob,os,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from multiprocessing import Pool
RA,DE=289.941261,-11.040645;cd=np.cos(np.radians(DE))
G=pd.read_csv('gaia.csv');G=G[np.hypot((G.ra-RA)*cd,G.dec-DE)*3600<56].copy();P=pd.read_csv('ps1.csv').replace(-999.,np.nan)
S=[]
for _,s in G.iterrows():
    d=np.hypot((P.raMean-s.ra)*cd,P.decMean-s.dec)*3600;j=d.idxmin();a=P.loc[j] if d[j]<.8 else None;c=(s.bp-s.rp) if np.isfinite(s.bp-s.rp) else 1.2
    m=[a[k] if a is not None and np.isfinite(a[k]) else v for k,v in(('gMeanPSFMag',s.g+.35*c),('rMeanPSFMag',s.g-.1),('iMeanPSFMag',s.g-.3*c))];S.append([s.ra,s.dec,np.nan_to_num(s.pmra),np.nan_to_num(s.pmdec),*m,1])
for _,a in P.iterrows():
    if (np.hypot((G.ra-a.raMean)*cd,G.dec-a.decMean)*3600).min()>1.0 and np.nanmin([a.rMeanPSFMag,a.iMeanPSFMag,99])<21.7:
        r=a.rMeanPSFMag if np.isfinite(a.rMeanPSFMag) else a.iMeanPSFMag+.5;S.append([a.raMean,a.decMean,0,0,a.gMeanPSFMag if np.isfinite(a.gMeanPSFMag) else r+.8,r,a.iMeanPSFMag if np.isfinite(a.iMeanPSFMag) else r-.4,0])
S=np.array(S);D0=np.hypot((S[:,0]-RA)*cd,S[:,1]-DE)*3600;I0=int(D0.argmin());I1=int(np.where((D0>2.5)&(D0<3.6))[0][0])
def one(f):
    try:
        h=fits.open(f)[0];Z=h.data.astype(float);H=h.header;ny,nx=Z.shape;t=float(H['OBSJD'])+float(H['EXPTIME'])/2/86400;yr=(t-2457389)/365.25;b=H['FILTER'][-1];m=S[:,4+'gri'.index(b)]
        X,Y=WCS(H).all_world2pix(S[:,0]+S[:,2]*yr/3.6e6/cd,S[:,1]+S[:,3]*yr/3.6e6,0);yy,xx=np.mgrid[:ny,:nx];g=float(H.get('GAIN',6.2));bg=np.nanpercentile(Z,30);sg=1.4826*np.nanmedian(abs(Z[Z<np.nanmedian(Z)]-np.nanmedian(Z)));V=np.maximum(sg**2+np.maximum(Z-bg,0)/g,1e-6);rel=10**(-.4*(m-19.))
        ok=np.isfinite(Z)&(Z<4e4);near=[j for j in range(len(S)) if -4<X[j]<nx+3 and -4<Y[j]<ny+3];xs,ys=X[near],Y[near];rl=rel[near];n=len(near)
        def psfs(p,x,y):r2=((xx[None]-x[:,None,None]-p[0])**2+(yy[None]-y[:,None,None]-p[1])**2)/p[2]**2;return (1+r2)**-p[3]*(p[3]-1)/np.pi/p[2]**2
        w0=float(H.get('SEEING',2))/2/(2**(1/3)-1)**.5
        def lin(p,full=False):
            Q=psfs(p,xs,ys);B=[Q[a][ok] for a in range(n)]+[np.ones(ok.sum()),(xx/nx-.5)[ok],(yy/ny-.5)[ok]];A=np.stack(B,-1)/V[ok][:,None]**.5;y=Z[ok]/V[ok]**.5
            z0=p[4];pr=np.zeros((n,n+3));py=np.zeros(n)
            for a in range(n):
                F=z0*rl[a];s=F*(.12 if (rl[a]<.5 and near[a] not in(I0,I1)) else 50);pr[a,a]=1/s;py[a]=F/s
            AA=np.r_[A,pr];yy_=np.r_[y,py];M=AA.T@AA;c=np.linalg.solve(M,AA.T@yy_);r=y-A@c;return (c,M,r) if full else np.arcsinh(r/3)*3
        br=[a for a in range(n) if 2<xs[a]<nx-3 and 2<ys[a]<ny-3 and .8<rl[a]<60];z0=float(np.nansum((Z-bg)[ok]))/rl.sum()
        z0=max(z0,1.)
        p=least_squares(lambda q:lin([*q,z0]),[0,0,w0,3.],bounds=([-1.5,-1.5,.5,1.5],[1.5,1.5,8,12]),x_scale=[.1,.1,.2,1],max_nfev=12).x
        c,M,r=lin([*p,z0],True);C=np.linalg.inv(M);e=np.sqrt(np.diag(C)*max(1,np.mean(r**2)));cov=C[near.index(I0),near.index(I1)]/np.sqrt(C[near.index(I0),near.index(I0)]*C[near.index(I1),near.index(I1)])
        cp=[a for a in br if near[a]!=I0]
        return (os.path.basename(f)[:-5],b,int(H['FIELDID']),t,c[near.index(I0)],e[near.index(I0)],c[near.index(I1)],e[near.index(I1)],p[2]*2*(2**(1/p[3])-1)**.5,p[0],p[1],float(H['MAGLIM']) if 'MAGLIM' in H else np.nan,cov,float(np.mean(r**2)),float(H.get('AIRMASS',np.nan))),{near[a]:c[a] for a in cp}
    except Exception as e:return repr(e)[:150]
if __name__=='__main__':
    L=sorted(glob.glob('cut/*.fits'));print(len(L),'stars',len(S),'target',S[I0],'neighbour',S[I1])
    with Pool(8) as p:Q=p.map(one,L,chunksize=8)
    bad=[q for q in Q if isinstance(q,str)];print('failed',len(bad),bad[:2]);Q=[q for q in Q if not isinstance(q,str)];d=pd.DataFrame([q[0] for q in Q],columns='pid band field jd wd ewd nb enb fwhm dx dy lim cov chi air'.split());K=sorted({k for q in Q for k in q[1]}-{I1});F=np.array([[q[1].get(k,np.nan) for k in K] for q in Q]);NB=np.array([q[1].get(I1,np.nan) for q in Q])
    out=[]
    for (b,fi),q in d.groupby(['band','field']):
        i=q.index.values
        if len(i)<8:continue
        A=F[i];use=np.isfinite(A).mean(0)>.85;A=np.log(np.where(A[:,use]>0,A[:,use],np.nan));z=np.zeros(len(i));z=np.nanmedian(A-np.nanmedian(A,0),1)
        for _ in range(10):
            r=A-z[:,None];r=r-np.nanmedian(r,0);s=1.4826*np.nanmedian(abs(r),0);W=1/(s**2+.005**2)*np.isfinite(r);z=z+np.nansum(np.nan_to_num(r)*W,1)/W.sum(1)
        zz=np.median(A-z[:,None],0);ref=np.median([v for v in [np.nanmedian(np.nanmedian(A-z[:,None],0)+.4*np.log(10)*S[np.array(K)[use],4+'gri'.index(b)])]])
        q=q.copy()
        for n in('wd','ewd','nb','enb'):q[n]=q[n]/np.exp(z+ref)*1e9
        q['zp']=z;print(b,fi,len(q),'comparison',use.sum(),'scatter',np.round(np.sort(s)[:8],3),'WD mag',-2.5*np.log10(np.median(q.wd)/1e9),'nb',-2.5*np.log10(np.median(q.nb)/1e9),'nb scatter',(1.4826*np.median(abs(q.nb/q.nb.median()-1))).round(3),'err',(q.enb/q.nb).median().round(3));out.append(q)
    o=pd.concat(out);o['jd']=o.jd.map('{:.6f}'.format);o.to_csv('phot.csv',index=False,float_format='%.6g')
