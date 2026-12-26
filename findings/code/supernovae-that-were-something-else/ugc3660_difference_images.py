# Difference photometry of the nucleus of UGC 3660 on ZTF / PTF cutouts, kernel-matched, tied to Gaia stars.
# usage: ugc3660_difference_images.py SURVEY(ztf|ptf) FILTER OUT.csv
import sys,glob,os,numpy as np,pandas as pd,warnings
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.signal import fftconvolve
from scipy.optimize import least_squares
warnings.simplefilter('ignore')
sv,fl,out=sys.argv[1:4]; ra0,de0=106.645066,63.848915; N=301; c0=N//2
gw=WCS(naxis=2); gw.wcs.ctype=['RA---TAN','DEC--TAN']; gw.wcs.crval=[ra0,de0]; gw.wcs.crpix=[c0+1,c0+1]; gw.wcs.cdelt=[-1.012/3600,1.012/3600]
yy,xx=np.mgrid[:N,:N]; RA,DE=gw.all_pix2world(xx,yy,0)
g=pd.read_csv('gaia_dr3.csv'); g=g[(g.phot_g_mean_mag<19.8)&(g.astrometric_excess_noise.fillna(9)<2)&(np.hypot((g.ra-ra0)*np.cos(np.radians(de0)),g.dec-de0)*3600>20)]
rr=np.hypot(xx-c0,yy-c0)
def g2(p,x,y): return p[2]*np.exp(-.5*((x-p[0])**2+(y-p[1])**2)/p[3]**2)+p[4]
def cen(im,x,y,r=4):
    a,b=int(round(x)),int(round(y)); s=np.s_[max(0,b-r):b+r+1,max(0,a-r):a+r+1]; X,Y,Z=xx[s],yy[s],im[s]
    if Z.size<40 or not np.isfinite(Z).all(): return None
    q=least_squares(lambda p:(g2(p,X,Y)-Z).ravel(),[x,y,Z.max()-np.median(Z),1.1,np.median(Z)],bounds=([x-3,y-3,0,.5,-np.inf],[x+3,y+3,np.inf,4,np.inf])); return q.x
def load(f):
    h=fits.open(f); hd=h[0].header; im=h[0].data.astype(float); w=WCS(hd); m=im[np.isfinite(im)]
    x,y=w.all_world2pix(RA,DE,0); mjd=g.assign()  # Gaia epoch 2016, motions of these faint stars < 0.05"/yr ignored
    def rs(dx,dy): return map_coordinates(im,[y+dy,x+dx],order=3,cval=np.nan,mode='constant')
    I=rs(0,0); sat=hd.get('SATURATE',5e4)*.9
    dx=[];dy=[];sg=[]
    gx,gy=gw.all_world2pix(g.ra.values,g.dec.values,0)
    for a,b,mg in zip(gx,gy,g.phot_g_mean_mag):
        if mg>18.7 or not(8<a<N-9 and 8<b<N-9): continue
        q=cen(I,a,b)
        if q is not None and q[2]>0 and np.nanmax(I[int(b)-2:int(b)+3,int(a)-2:int(a)+3])<sat: dx.append(q[0]-a); dy.append(q[1]-b); sg.append(q[3])
    if len(dx)<4: return None
    dx,dy=np.array(dx),np.array(dy); ox,oy=np.median(dx),np.median(dy); e=1.4826*np.median(np.hypot(dx-ox,dy-oy))/np.sqrt(len(dx))
    # shift the grid by the measured star offset so that the image is on Gaia's frame
    X,Y=xx+ox,yy+oy; r2,d2=gw.all_pix2world(X,Y,0); x,y=w.all_world2pix(r2,d2,0); I=map_coordinates(im,[y,x],order=3,cval=np.nan,mode='constant')
    sky=np.nanmedian(I[rr>75]) if np.isfinite(I[rr>75]).sum()>500 else np.nanpercentile(I,20); I=I-sky; 
    mj=hd.get('OBSMJD'); zp=hd.get('MAGZP') if sv=='ztf' else hd.get('IMAGEZPT'); 
    return dict(f=os.path.basename(f),I=I,mjd=mj,zp=zp,fw=2.355*np.median(sg),eg=e,ns=len(dx),sky=sky,gain=hd.get('GAIN',6.),sat=sat,ox=ox,oy=oy)
L=[]
pat='img/ztf/*_%s_*sciimg.fits'%fl if sv=='ztf' else 'img/ptf/PTF_*.fits'
for f in sorted(glob.glob(pat)):
    try: d=load(f)
    except Exception as ex: print('skip',os.path.basename(f),repr(ex)[:80]); continue
    if d is None or not np.isfinite(d['I'][c0-7:c0+8,c0-7:c0+8]).all(): print('skip',os.path.basename(f),'stars' if d is None else 'edge'); continue
    if sv=='ptf' and d['zp'] is None: d['zp']=np.nan
    L.append(d)
print(sv,fl,len(L),'frames; median FWHM',np.median([d['fw'] for d in L]).round(2),'px')
# reference: quiet season (ZTF: MJD 59780-60300, Gaia and WISE low); PTF: lowest season chosen on the command line by REFRANGE
a,b=[float(v) for v in os.environ.get('REFRANGE','59780,60300').split(',')]
C=[d for d in L if a<d['mjd']<b and np.isfinite(d['I'][c0-110:c0+111,c0-110:c0+111]).all()]; C=sorted(C,key=lambda d:d['fw'])[:max(4,min(12,len(C)//2))]; print('reference frames',len(C),[round(d['mjd'],1) for d in C],'FWHM',[round(d['fw'],2) for d in C])
def gx(s,i,j):
    k=np.arange(-9,10); X,Y=np.meshgrid(k,k); return np.exp(-.5*(X**2+Y**2)/s**2)*X**i*Y**j
base=[gx(s,i,j) for s,n in ((.7,4),(1.4,3),(2.8,2)) for i in range(n+1) for j in range(n+1-i)]
base=[b/np.abs(b).sum() for b in base]
gpx,gpy=gw.all_world2pix(g.ra.values,g.dec.values,0)
use=np.zeros((N,N),bool)
for a_,b_ in zip(gpx,gpy): use|=np.hypot(xx-a_,yy-b_)<8
use|=(rr>9)&(rr<45); use&=(rr>9)&(xx>12)&(xx<N-13)&(yy>12)&(yy<N-13)
def match(R,I,sat,sky,gain):
    P=[fftconvolve(R,b,mode='same') for b in base]; M=np.stack([p[use] for p in P]+[np.ones(use.sum()),(xx[use]-c0)/N,(yy[use]-c0)/N],-1)
    t=I[use]; wt=1/np.sqrt(np.clip(I[use]+sky,1,None)/gain+100); ok=np.isfinite(t)&(t+sky<sat)&np.isfinite(M).all(1)
    for _ in range(3):
        co=np.linalg.lstsq(M[ok]*wt[ok,None],t[ok]*wt[ok],rcond=None)[0]; r=(t-M@co)*wt; s=1.4826*np.nanmedian(abs(r[ok])); ok&=abs(r)<5*s
    mod=sum(c*p for c,p in zip(co,P))+co[-3]+co[-2]*(xx-c0)/N+co[-1]*(yy-c0)/N
    return I-mod,co,s
# reference on the scale of zero point 25 ; coadd
def scale(d): return 10**(-.4*((d['zp'] if np.isfinite(d['zp']) else 25)-25))
RF=os.environ.get('REFFILE'); R=np.load(RF)['R'] if RF else np.median([np.nan_to_num(d['I'])*scale(d) for d in C],0); print('reference from',RF or 'own frames')
# star PSF of a frame
def psfim(I0):
    S=[]; I=np.nan_to_num(I0)
    for a_,b_,m in zip(gpx,gpy,g.phot_g_mean_mag):
        if 14.5<m<18.4 and 14<a_<N-15 and 14<b_<N-15 and np.isfinite(I0[int(b_)-11:int(b_)+12,int(a_)-11:int(a_)+12]).all():
            k=np.arange(-9,10); X,Y=np.meshgrid(k,k); s=map_coordinates(I,[Y+b_,X+a_],order=3); s=s-np.median(s[np.hypot(X,Y)>7]); f=s[np.hypot(X,Y)<6].sum()
            if f>0: S.append(s/f)
    return np.median(S,0) if len(S)>2 else None
rows=[]
ang=np.arange(8)*np.pi/4
for d in L:
    D,co,s=match(R,d['I'],d['sat'],d['sky'],d['gain']); P=psfim(d['I'])
    if P is None: continue
    Dn=D.copy(); D=np.nan_to_num(D)
    P=P/P[np.hypot(*np.meshgrid(np.arange(-9,10),np.arange(-9,10)))<6].sum()
    k=np.arange(-9,10); X,Y=np.meshgrid(k,k); fm=np.hypot(X,Y)<4.5
    def flux(px,py):
        t=map_coordinates(D,[Y+py,X+px],order=3); A=np.stack([P[fm],np.ones(fm.sum())],-1); return np.linalg.lstsq(A,t[fm],rcond=None)[0][0]
    f0=flux(c0,c0); ctl=[flux(c0+q*np.cos(t),c0+q*np.sin(t)) for q in (12,17) for t in ang]
    st=[flux(a_,b_)/ (10**(.4*(d['zp']-m))) for a_,b_,m in zip(gpx,gpy,g.phot_g_mean_mag) if m<17.5 and 14<a_<N-15 and 14<b_<N-15 and np.isfinite(Dn[int(b_)-9:int(b_)+10,int(a_)-9:int(a_)+10]).all()]
    ks=1/scale(d); kf=sum(c*b.sum() for c,b in zip(co,base))
    # free position of the difference source
    p=(np.nan,)*5
    if abs(f0)>5*np.std(ctl):
        z=np.sign(f0)*D; q=cen(z,c0,c0,4); p=q if q is not None else p
    rows.append(dict(file=d['f'],mjd=d['mjd'],zp=d['zp'],fwhm=d['fw'],kernel_flux=kf/ks,flux25=f0*scale(d),err25=np.std(ctl)*scale(d),star_res=1.4826*np.median(np.abs(st)) if st else np.nan,
       dE=-(p[0]-c0)*1.012,dN=(p[1]-c0)*1.012,wid=2.355*p[3],eg=d['eg']*1.012,nstar=d['ns'],peak=d['I'][c0,c0]+d['sky'],sat=d['sat'],
       nuc5=d['I'][rr<5].sum()*scale(d)))
r=pd.DataFrame(rows).sort_values('mjd'); r.to_csv(out,index=False); np.savez_compressed(out.replace('.csv','_ref.npz'),R=R)
print(r[['mjd','fwhm','kernel_flux','flux25','err25','dE','dN','wid','eg','peak']].iloc[::max(1,len(r)//25)].round(3).to_string())
