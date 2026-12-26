"""SN 2019fmb: from the public TESS images (TESScut, sector 15, 99 x 99 pixels) to the brightness at any place: sky, drift and blur taken off, star shape from the public SPOC files, place and zero point from Gaia stars.
Input: the TESScut file, prf/ (SPOC star shapes, MAST), gaia.csv (Gaia DR3 stars around the place)"""
import sys,os,csv,warnings; sys.dont_write_bytecode=True
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter
warnings.filterwarnings('ignore')
SN=(186.6822,56.0760); HOST=(186.6833,56.07077)
def load_gaia(epoch):
    r=list(csv.DictReader(open('gaia.csv'))); f=lambda k:np.array([float(x[k]) if x[k] else np.nan for x in r])
    ra,de,pr,pd,G,B,R=map(f,['ra','dec','pmra','pmdec','phot_g_mean_mag','phot_bp_mean_mag','phot_rp_mean_mag']); c=np.where(np.isfinite(B-R),B-R,1.0)
    T=G-.00522555*c**3+.0891337*c**2-.633923*c+.0324473; dt=epoch-2016.0
    return dict(ra=ra+np.nan_to_num(pr)*dt/3.6e6/np.cos(np.radians(de)),dec=de+np.nan_to_num(pd)*dt/3.6e6,G=G,T=T,c=c)
class Cut:
    def __init__(s,f,nbin=1):
        h=fits.open(f,memmap=False); d=h[1].data; s.f=f; s.hdr=h[1].header; s.w=WCS(h[2].header)
        t=np.asarray(d['TIME'],float); q=np.asarray(d['QUALITY']); F=np.array(d['FLUX'],np.float32)
        ok=np.isfinite(t)&(q==0)&(np.nanmax(F.reshape(len(F),-1),axis=1)>50); t,F=t[ok],F[ok]
        if nbin>1:
            grp=np.floor((t-t[0])/(nbin/48.)).astype(int); u=np.unique(grp); F=np.array([np.nanmean(F[grp==k],0) for k in u],np.float32); t=np.array([t[grp==k].mean() for k in u])
        s.t,s.F=t,F; s.ny,s.nx=F.shape[1:]; k,r=int(s.hdr['1CRV5P']),int(s.hdr['2CRV5P']); s.col0,s.row0=k,r; s.xmin,s.xmax=max(0,45-k),min(s.nx-1,2092-k); s.ymax=min(s.ny-1,2048-r); s.valid=np.zeros((s.ny,s.nx),bool); s.valid[max(0,1-r):s.ymax+1,s.xmin:s.xmax+1]=True; x,y=[v[0] for v in s.w.all_world2pix([SN[0]],[SN[1]],0)]; s.prf=PRF(int(s.hdr['CAMERA']),int(s.hdr['CCD']),r+y,k+x); s.yy,s.xx=np.mgrid[:s.ny,:s.nx].astype(float); s.F[:,~s.valid]=np.nan
    def xy(s,ra,de): 
        x,y=s.w.all_world2pix(np.atleast_1d(ra),np.atleast_1d(de),0); return x+getattr(s,'tie',(0,0))[0],y+getattr(s,'tie',(0,0))[1]
from scipy.ndimage import map_coordinates,spline_filter
import glob,re
class PRF:
    """public SPOC PRF (MAST), bilinear between the four nearest places; sampled 9x per pixel, centre 58"""
    def __init__(s,cam,ccd,row,col):
        L={}
        for f in glob.glob(f'prf/tess*-prf-{cam}-{ccd}-row*-col*.fits'): r,k=map(int,re.search(r'row(\d+)-col(\d+)',f).groups()); L[r,k]=f
        R,C=sorted({k[0] for k in L}),sorted({k[1] for k in L}); r,k=np.clip(row,R[0],R[-1]),np.clip(col,C[0],C[-1]); i=min(np.searchsorted(R,r,'right')-1,len(R)-2); j=min(np.searchsorted(C,k,'right')-1,len(C)-2)
        a,b=(r-R[i])/(R[i+1]-R[i]),(k-C[j])/(C[j+1]-C[j]); g=lambda i,j:np.asarray(fits.getdata(L[R[i],C[j]]),float)
        p=(1-a)*(1-b)*g(i,j)+(1-a)*b*g(i,j+1)+a*(1-b)*g(i+1,j)+a*b*g(i+1,j+1); s.k=spline_filter(p/(p.sum()/81.),order=3)
    def img(s,x,y,xx,yy): return map_coordinates(s.k,[58+9*(yy-y),58+9*(xx-x)],order=3,mode='constant',prefilter=False)
def fit_tie(c,R,g,tlo=9.0,thi=14.3,rad=4,iso=.05):
    """tie (header -> Gaia) and zero point from isolated stars in the reference image R"""
    x,y=c.w.all_world2pix(g['ra'],g['dec'],0); ins=(x>rad+1)&(x<c.xmax-rad-2)&(x>c.xmin+rad+1)&(y>rad+1)&(y<c.ny-rad-2); st=[]; hx,hy=[v[0] for v in c.w.all_world2pix([HOST[0]],[HOST[1]],0)]
    for i in np.where(ins&(g['T']>tlo)&(g['T']<thi))[0]:
        near=np.hypot(x-x[i],y-y[i])<5.5; near[i]=False
        if np.sum(10**(-.4*g['T'][near]))<iso*10**(-.4*g['T'][i]) and np.hypot(x[i]-hx,y[i]-hy)>6: st.append(i)
    rows=[]
    for i in st:
        b=(slice(int(round(y[i]))-rad,int(round(y[i]))+rad+1),slice(int(round(x[i]))-rad,int(round(x[i]))+rad+1)); D=R[b].ravel()
        def res(q,full=False):
            A=np.column_stack([c.prf.img(x[i]+q[0],y[i]+q[1],c.xx[b],c.yy[b]).ravel(),np.ones(D.size)]); s=np.linalg.lstsq(A,D,rcond=None)[0]; r=D-A@s; return (s[0],np.sqrt(np.mean(r**2))/s[0]) if full else r/np.sqrt(np.abs(D)+30)
        o=least_squares(res,[0,0],loss='soft_l1',bounds=(-1.5,1.5)); f,e=res(o.x,True); rows.append((x[i],y[i],o.x[0],o.x[1],f,e,g['T'][i],g['T'][i]+2.5*np.log10(max(f,1e-3)),g['c'][i]))
    r=np.array(rows); ok=(r[:,5]<.02)&(np.abs(r[:,7]-np.median(r[:,7]))<.15); c.tie=(float(np.median(r[ok,2])),float(np.median(r[ok,3]))); return r,dict(n=len(r),ok=int(ok.sum()),tie=c.tie,tie_sc=(float(np.std(r[ok,2])),float(np.std(r[ok,3]))),zp=float(np.median(r[ok,7])),zpsc=float(np.std(r[ok,7])))
def poly(xx,yy,n):
    u,v=(xx-xx.mean())/xx.max(),(yy-yy.mean())/yy.max(); return np.stack([u**i*v**j for i in range(n+1) for j in range(n+1-i)],-1)
def reduce(c,ref,hole=(),drift=True,colfix=True,npoly=4,sat=30000):
    """D(t) = I - R; sky polynomial + column medians + shift/blur templates (global, each varying linearly over the field), fitted outside 'hole' places"""
    F=c.F; R=np.nanmedian(F[ref]-np.nanpercentile(F[ref].reshape(ref.sum(),-1),20,axis=1)[:,None,None],0)
    src=R-np.nanpercentile(R,20); near=np.zeros(R.shape,bool)
    for (x,y) in hole: near|=np.hypot(c.xx-x,c.yy-y)<4.0
    P=poly(c.xx,c.yy,npoly).reshape(-1,(npoly+1)*(npoly+2)//2)
    Ry,Rx=np.gradient(src); L=np.gradient(np.gradient(src,axis=0),axis=0)+np.gradient(np.gradient(src,axis=1),axis=1)
    u,v=(c.xx-c.nx/2)/c.nx,(c.yy-c.ny/2)/c.ny; T=np.stack([Rx,Ry,L]+[Rx*u,Rx*v,Ry*u,Ry*v],-1).reshape(R.size,-1)
    bright=(src>np.nanpercentile(src,80)); use_sky=np.isfinite(src)&~bright&~near; use_all=np.isfinite(src)&np.isfinite(np.stack([Rx,Ry,L])).all(0)&~near&(src<sat)
    A=np.hstack([P,T]) if drift else P; sig=np.sqrt(np.maximum(src,0)*.02**2*np.maximum(src,0)+25+np.maximum(src,0)*.5).ravel()   # de-weight bright stars (gradient templates are only good to some %)
    D=(F-R[None]).reshape(len(F),-1).astype(float); g=use_all.ravel()&np.isfinite(D).all(0); W=1/sig[g]; Q=np.linalg.pinv(A[g]*W[:,None]); co=(D[:,g]*W)@Q.T; 
    r=D[:,g]-co@A[g].T; s=1.4826*np.median(np.abs(r*W),axis=1); 
    for it in range(2):                                                                      # clip outlying pixels (variable stars): same mask for all frames
        bad=np.sqrt(np.mean((r*W/np.maximum(s,1e-6)[:,None])**2,0))>4; W2=W*~bad; Q=np.linalg.pinv(A[g]*W2[:,None]); co=(D[:,g]*W2)@Q.T; r=D[:,g]-co@A[g].T; s=1.4826*np.median(np.abs(r*W),axis=1)
    E=(D-co @ np.nan_to_num(A).T).reshape(F.shape); 
    if colfix:
        M=np.where((use_sky)[None],E,np.nan); cm=np.nanmedian(M,axis=1); cm=np.where(np.isfinite(cm),cm,0); E=E-cm[:,None,:]; rm=np.nanmedian(np.where(use_sky[None],E,np.nan),axis=2); E=E-np.where(np.isfinite(rm),rm,0)[:,:,None]
    c.D,c.R,c.src,c.co=E,R,src,co[:,P.shape[1]:] if drift else None; c.sky=np.nanpercentile(F.reshape(len(F),-1),20,axis=1); return E
def flux(c,x,y,cube=None,rad=3,plane=True,ap=False):
    cube=c.D if cube is None else cube; X,Y=int(round(x)),int(round(y))
    if X-rad<0 or Y-rad<0 or X+rad>=c.nx or Y+rad>=c.ny: return None
    b=(slice(Y-rad,Y+rad+1),slice(X-rad,X+rad+1)); xx,yy=c.xx[b],c.yy[b]; m=c.prf.img(x,y,xx,yy); 
    if ap:
        w=(np.hypot(xx-x,yy-y)<1.6); ring=(np.hypot(xx-x,yy-y)>2.5); d=cube[(slice(None),)+b]; return (d[:,w].sum(1)-np.median(d[:,ring],axis=1)*w.sum())/m[w].sum()
    A=np.column_stack([m.ravel(),np.ones(m.size)]+([(xx-x).ravel(),(yy-y).ravel()] if plane else [])); return cube[(slice(None),)+b].reshape(len(cube),-1)@np.linalg.pinv(A)[0]
def dbin(t,f,w=.5,t0=None):
    k=np.floor((t-(t0 if t0 is not None else np.floor(t[0])))/w); u=np.unique(k); return np.array([t[k==i].mean() for i in u]),np.array([np.median(f[k==i]) for i in u]),np.array([1.2533*np.std(f[k==i])/np.sqrt((k==i).sum()) for i in u]),np.array([(k==i).sum() for i in u])
