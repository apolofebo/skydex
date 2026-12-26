"""Forced PSF photometry on ZTF science-image cutouts: every Gaia star in the cutout is fitted at once, at its Gaia position.
Downloads public data (IRSA, Gaia DR3) into $ZTF_CACHE (default ./cache) on first use."""
import os,sys,time,warnings,requests,numpy as np;warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from astropy.table import Table
from astropy.time import Time
from scipy.optimize import least_squares
C=os.environ.get('ZTF_CACHE','cache')+'/';os.makedirs(C,exist_ok=True)
# ra, dec (deg), last date before the change, first date after it
STARS={'wdj2057':(314.444125,11.517624,2022.33,2022.41),'wdj0357':(59.404913,33.376015,2022.85,2023.10)}
LIM={'wdj2057':dict(zg=20.4,zr=20.4,zi=19.6),'wdj0357':dict(zg=19.9,zr=19.9,zi=19.3)}
def meta(n):
    o=C+f'meta_{n}.csv';ra,de=STARS[n][:2]
    if not os.path.exists(o):open(o,'w').write(requests.get('https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci',params=dict(POS=f'{ra},{de}',ct='csv'),timeout=500).text)
    T=Table.read(o,format='ascii.csv');T['year']=Time(np.array(T['obsjd'],float),format='jd').decimalyear;return T
def gaia(n):
    o=C+f'gaia_{n}.csv';ra,de=STARS[n][:2]
    if not os.path.exists(o):
        from astroquery.gaia import Gaia
        Gaia.launch_job_async(f"select source_id,ra,dec,pmra,pmdec,phot_g_mean_mag as g,bp_rp from gaiadr3.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{ra},{de},0.045))").get_results().write(o)
    return Table.read(o)
def pick(n,f,nmax=70,seed=1):
    """good exposures before and after the change, from detector quadrants that have both, at most nmax on each side"""
    T=meta(n);a,b=STARS[n][2:];T=T[(T['filtercode']==f)&(T['seeing']<2.8)&(T['maglimit']>LIM[n][f])&(T['infobits']==0)];q=T['field']*1000+T['ccdid']*10+T['qid'];rng=np.random.default_rng(seed);keep=[]
    for u in np.unique(q):
        i=np.where(q==u)[0];pre=i[T['year'][i]<a];post=i[T['year'][i]>b]
        if len(pre)>=4 and len(post)>=4:keep.append((pre,post))
    out=[]
    for s in (0,1):
        i=np.concatenate([k[s] for k in keep]) if keep else np.array([],int)
        if len(i)>nmax:i=rng.choice(i,nmax,replace=False)
        out+=sorted(i)
    return T[out]
def get(n,r):
    d=str(r['filefracday']);nm=f"ztf_{d}_{r['field']:06d}_{r['filtercode']}_c{r['ccdid']:02d}_o_q{r['qid']}_sciimg.fits";o=C+n+'_'+nm;ra,de=STARS[n][:2]
    if not os.path.exists(o):
        for k in range(5):
            time.sleep(5*k)
            try:
                x=requests.get(f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{d[:4]}/{d[4:8]}/{d[8:]}/{nm}',params=dict(center=f'{ra},{de}',size='200arcsec',gzip='false'),timeout=120)
                if x.ok and x.content[:6]==b'SIMPLE':open(o,'wb').write(x.content);break
            except Exception:pass
    return o if os.path.exists(o) else None
def moff(xx,yy,x,y,p):
    a,b,q,th=p;c,s=np.cos(th),np.sin(th);u=(xx-x)*c+(yy-y)*s;v=-(xx-x)*s+(yy-y)*c;return (b-1)/(np.pi*a*a*q)*(1+(u*u+v*v/q**2)/a**2)**-b
def fit(path,G,i0,year,extra=None):
    """fluxes of all stars; for the target also flux*offset (arcsec, east and north)"""
    h=fits.open(path)[0];I=h.data.astype(float);w=WCS(h.header);ny,nx=I.shape
    c=np.cos(np.radians(G['dec'][i0]));dt=year-2016.;pr=np.nan_to_num(np.ma.filled(G['pmra'].astype(float),0));pd=np.nan_to_num(np.ma.filled(G['pmdec'].astype(float),0))
    X,Y=w.all_world2pix(np.array(G['ra'])+pr*dt/3.6e6/c,np.array(G['dec'])+pd*dt/3.6e6,0);g=np.array(G['g'],float);bad=~np.isfinite(I);bk=np.nanmedian(I);sg=1.4826*np.nanmedian(abs(I-bk));gain=float(h.header.get('GAIN',6.2));yy,xx=np.mgrid[:ny,:nx];I=np.where(bad,bk,I)
    ins=(X>-3)&(X<nx+2)&(Y>-3)&(Y<ny+2);sat=1/3.*float(h.header.get('SATURATE',5e4))
    # PSF and offset from bright unsaturated isolated stars
    d=np.hypot(X[:,None]-X,Y[:,None]-Y);np.fill_diagonal(d,99);iso=np.array([not np.any((d[i]<9)&(g<g[i]+2)) for i in range(len(g))]);k=[i for i in np.argsort(g) if iso[i] and 9<X[i]<nx-10 and 9<Y[i]<ny-10 and I[int(round(Y[i])),int(round(X[i]))]<sat][:12]
    if len(k)<5:return None
    st=[(slice(int(round(Y[i]))-7,int(round(Y[i]))+8),slice(int(round(X[i]))-7,int(round(X[i]))+8)) for i in k]
    def res(p):
        o=[]
        for i,s in zip(k,st):
            m=moff(xx[s],yy[s],X[i]+p[4],Y[i]+p[5],p[:4]);A=np.stack([m.ravel(),np.ones(m.size)],1);z=I[s].ravel();e=np.sqrt(sg**2+np.maximum(z-bk,0)/gain+(.02*np.maximum(z-bk,0))**2);q=np.linalg.lstsq(A/e[:,None],z/e,rcond=None)[0];o.append((z-A@q)/e)
        return np.clip(np.concatenate(o),-8,8)
    s0=float(h.header.get('SEEING',2.2));p=least_squares(res,[s0*1.2,3,.95,.3,0,0],bounds=([.8,1.5,.5,-3.2,-2,-2],[8,9,1.3,3.2,2,2]),x_scale=[1,1,.1,1,.2,.2]).x
    # all stars within 30 px of the target plus comparison stars, each with its own neighbours
    def solve(i,R=11,shift=False,loc=None):
        x0,y0=(X[i]+p[4],Y[i]+p[5]) if loc is None else loc;a,b=int(round(x0)),int(round(y0))
        if a<R or b<R or a>=nx-R or b>=ny-R:return None
        s=(slice(b-R,b+R+1),slice(a-R,a+R+1))
        if bad[s].any():return None
        J=[j for j in range(len(g)) if j!=i and ins[j] and np.hypot(X[j]-x0,Y[j]-y0)<R+7 and g[j]<21.3];M=[moff(xx[s],yy[s],x0,y0,p[:4])];e_=.1
        if shift:M+=[(moff(xx[s],yy[s],x0+e_,y0,p[:4])-moff(xx[s],yy[s],x0-e_,y0,p[:4]))/(2*e_),(moff(xx[s],yy[s],x0,y0+e_,p[:4])-moff(xx[s],yy[s],x0,y0-e_,p[:4]))/(2*e_)]
        M+=[moff(xx[s],yy[s],X[j]+p[4],Y[j]+p[5],p[:4]) for j in J]+[np.ones(xx[s].shape),(xx[s]-a)/R,(yy[s]-b)/R];A=np.stack([m.ravel() for m in M],1);z=I[s].ravel();e=np.sqrt(sg**2+np.maximum(z-bk,0)/gain+(.02*np.maximum(z-bk,0))**2)
        q=np.linalg.lstsq(A/e[:,None],z/e,rcond=None)[0];cv=np.linalg.pinv((A/e[:,None]).T@(A/e[:,None]));return q,np.sqrt(np.diag(cv)),((z-A@q)/e).std()
    F=np.full(len(g),np.nan);E=F.copy();FX=np.full(len(g),np.nan);FY=FX.copy();cd=w.pixel_scale_matrix*3600
    for i in range(len(g)):
        if not ins[i] or g[i]>20.6 or g[i]<14.5 or (I[max(0,int(Y[i])-1):int(Y[i])+3,max(0,int(X[i])-1):int(X[i])+3]>sat).any():continue
        r=solve(i)
        if r:F[i],E[i]=r[0][0],r[1][0]
        r=solve(i,shift=True)
        if r:v=cd@r[0][1:3];FX[i],FY[i]=v   # flux times offset, arcsec, (east, north)
    return dict(F=F,E=E,FX=FX,FY=FY,psf=p,sky=sg)
