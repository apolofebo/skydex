# wz_tess_photometry.py CUT.fits GAIA.csv RA DEC T0 T1 (quiet reference window, BTJD) PK0 PK1 (window for the position) OUT.npz
# own difference photometry: frame - quiet median - background plane(2nd order) - shift terms; PSF from Gaia stars of the quiet image; time at the star
import numpy as np,sys,csv,warnings; warnings.filterwarnings("ignore")
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation,solar_system_ephemeris
from scipy.special import erf
from scipy.optimize import least_squares
import astropy.units as u
f,g,RA,DE,T0,T1,P0,P1,OUT=sys.argv[1:10]; NF=int(sys.argv[10]) if len(sys.argv)>10 else 25; RA,DE,T0,T1,P0,P1=map(float,(RA,DE,T0,T1,P0,P1))
h=fits.open(f); d=h[1].data; hd=h[1].header
tim=d["TIME"].astype(float); tc=d["TIMECORR"].astype(float); F=d["FLUX"].astype(float); FE=d["FLUX_ERR"].astype(float); Q=d["QUALITY"]; ffi=d["FFI_FILE"] if "FFI_FILE" in d.names else None
w=WCS(h[2].header); ok=np.isfinite(tim)&(tim>0)&np.isfinite(F).all((1,2))&(np.nanmedian(F,(1,2))!=0)
tim,tc,F,FE,Q=tim[ok],tc[ok],F[ok],FE[ok],Q[ok]
# spacecraft time -> at the star
sc=tim-tc; c=SkyCoord(RA,DE,unit="deg"); tt=Time(sc+2457000,format="jd",scale="tdb",location=EarthLocation.from_geocentric(0,0,0,unit="m"))
t=sc+tt.light_travel_time(c,"barycentric",ephemeris="builtin").to_value("day")
cad=np.median(np.diff(t)); n,ny,nx=F.shape; print(f,"n",n,"cad min %.3f"%(cad*1440),"t",t[0],t[-1],"star-chip s %.1f..%.1f"%(((t-tim)*86400).min(),((t-tim)*86400).max()),"Q bits",{int(b):int((Q&b>0).sum()) for b in 2**np.arange(16) if (Q&b>0).any()})
G=list(csv.DictReader(open(g))); fl=lambda s: float(s) if s else np.nan
gr,gd,gm,grp,col,pr,pd=[np.array([fl(x[k]) for x in G]) for k in ("ra","dec","phot_g_mean_mag","phot_rp_mean_mag","bp_rp","pmra","pmdec")]
yr=2000+(np.median(t)+2457000-2451545)/365.25-2016
gd=gd+np.nan_to_num(pd)*yr/3.6e6; gr=gr+np.nan_to_num(pr)*yr/3.6e6/np.cos(np.radians(gd))
tm=np.where(np.isfinite(col),gm-0.00522555*col**3+0.0891337*col**2-0.633923*col+0.0324473,gm-0.43) # Stassun+ 2019
gx,gy=w.all_world2pix(gr,gd,0); tx,ty=[float(v) for v in w.all_world2pix(RA,DE,0)]
yy,xx=np.mgrid[:ny,:nx]; X=(xx-15)/15.;Y=(yy-15)/15.
def psf(x,y,sx,sy,wt,s2):  # two pixel-integrated Gaussians
    def one(a,b): return .25*(erf((xx-x+.5)/a/2**.5)-erf((xx-x-.5)/a/2**.5))*(erf((yy-y+.5)/b/2**.5)-erf((yy-y-.5)/b/2**.5))
    return (1-wt)*one(sx,sy)+wt*one(s2,s2)
q=(t>T0)&(t<T1)&(Q&0b1010111111==0); bgl=np.median(F,(1,2)); q&=bgl<np.percentile(bgl[q],70); ref=np.median(F[q],0); print("quiet frames",q.sum())
use=(tm<17.5)&(gx>-3)&(gx<nx+2)&(gy>-3)&(gy<ny+2); fx=10**(-.4*(tm-20.44)); poly=np.array([np.ones_like(X),X,Y,X*X,X*Y,Y*Y])
bright=np.zeros((ny,nx),bool); 
for i in np.where(use&(tm<9))[0]: bright|=np.hypot(xx-gx[i],yy-gy[i])<4
def model(p,full=False):
    dx,dy,sx,sy,wt,s2=p; M=sum(fx[i]*psf(gx[i]+dx,gy[i]+dy,sx,sy,wt,s2) for i in np.where(use)[0]); A=np.array([M]+list(poly)).reshape(7,-1).T; m=~bright.ravel(); W=1/np.sqrt(50+np.clip(ref.ravel()-ref.min(),0,None)*.05+ (0.03*M.ravel())**2)
    c,*_=np.linalg.lstsq((A*W[:,None])[m],(ref.ravel()*W)[m],rcond=None); r=((ref.ravel()-A @ c)*W)
    return (r,c,A,m) if full else np.arctan(r[m]/3)*3
s=least_squares(model,[0,0,.65,.65,.15,1.5],bounds=([-1,-1,.35,.35,0,1.],[1,1,1.2,1.2,.6,3])); p=s.x; r,cc,A,m=model(p,True); print("PSF dx dy sx sy wt s2",np.round(p,3),"scale %.3f"%cc[0],"rms resid sigma %.2f"%np.std(r[m]))
np.set_printoptions(linewidth=200)
# star by star shift scatter (tie error)
sh=[]
for i in np.where(use&(tm<14)&(gx>3)&(gx<nx-4)&(gy>3)&(gy<ny-4))[0]:
    if (((np.hypot(gx-gx[i],gy-gy[i])<3)&(tm<tm[i]+1.5)).sum()>1): continue
    oth=(A @ cc).reshape(ny,nx)-cc[0]*fx[i]*psf(gx[i]+p[0],gy[i]+p[1],*p[2:]); D=ref-oth; b=np.hypot(xx-gx[i],yy-gy[i])<2.6
    ff=lambda z:((D-z[2]*fx[i]*psf(gx[i]+z[0],gy[i]+z[1],*p[2:])-z[3])[b])/(fx[i]*.02+5)
    z=least_squares(ff,[p[0],p[1],1,0]).x; sh.append((gx[i],gy[i],tm[i],z[0]-p[0],z[1]-p[1],z[2]))
sh=np.array(sh); print("tie stars",len(sh)); 
if len(sh)>1: print("tie resid px median x,y %.3f %.3f  mad %.3f %.3f"%(np.median(sh[:,3]),np.median(sh[:,4]),1.4826*np.median(abs(sh[:,3]-np.median(sh[:,3]))),1.4826*np.median(abs(sh[:,4]-np.median(sh[:,4])))),"flux ratio med %.3f"%np.median(sh[:,5]))
# frames: remove reference, shifts, background
gyy,gxx=np.gradient(ref-(A[:,1:] @ cc[1:]).reshape(ny,nx)); star=(A[:,0]*cc[0]).reshape(ny,nx)
B=np.array([gxx,gyy,star]+list(poly)+[X**3,Y**3,X*X*Y,X*Y*Y]).reshape(13,-1).T
ex=(np.hypot(xx-tx-p[0],yy-ty-p[1])<3.6)|bright|(star>np.percentile(star,90)); m=~ex.ravel(); D=(F-ref).reshape(n,-1)
co=np.zeros((n,13)); W0=1/np.sqrt(30+np.clip(ref.ravel()-ref.min(),0,None)*.05)
wt=np.repeat((W0*m)[None],n,0)
P=np.linalg.pinv((B*W0[:,None])[m]); co=((D*W0)[:,m] @ P.T)
for _ in range(2):
    r=(D-co @ B.T)*W0; sg=1.4826*np.median(abs(r[:,m]),1)[:,None]; rr=np.clip(r,-3*sg,3*sg); co=co+(rr[:,m] @ P.T)
R=(D-co @ B.T).reshape(n,ny,nx); rms=1.4826*np.median(abs(R.reshape(n,-1)[:,m]),1)
def phot(x,y,rad=2.3,cube=None):
    C=R if cube is None else cube; b=np.hypot(xx-x,yy-y)<rad+1.2; ps=psf(x,y,*p[2:])[b]; A2=np.array([ps,np.ones(b.sum())]).T; W=1/np.sqrt(ps*0+1); P2=np.linalg.pinv(A2); return C[:,b] @ P2[0]/cc[0]
# position of the outburst light
pk=(t>P0)&(t<P1)&(Q&0b1010111111==0); im=np.median(R[pk],0); b=np.hypot(xx-tx-p[0],yy-ty-p[1])<4
def pos(im,b=b):
    fz=lambda z:(im-z[2]*psf(z[0],z[1],*p[2:])-z[3])[b]; a=least_squares(fz,[tx+p[0],ty+p[1],im[b].sum(),0],x_scale=[.1,.1,100,1]).x; return a
a=pos(im); boot=[]; ii=np.where(pk)[0]; blk=np.array_split(ii,12)
for bb in blk: boot.append(pos(np.median(R[bb],0))[:2])
boot=np.array(boot); rr,dd=w.all_pix2world(a[0]-p[0],a[1]-p[1],0); e=boot.std(0)/12**.5
res=np.sqrt(((im-a[2]*psf(a[0],a[1],*p[2:])-a[3])[np.hypot(xx-a[0],yy-a[1])<2.5]**2).sum()/((im[np.hypot(xx-a[0],yy-a[1])<2.5])**2).sum())
print("POSITION ra %.5f dec %.5f  offset from TNS dE %.2f dN %.2f arcsec; frame scatter err px %.3f %.3f; flux %.1f mag %.2f; rel resid %.3f"%(rr,dd,(rr-RA)*3600*np.cos(np.radians(DE)),(dd-DE)*3600,e[0],e[1],a[2]/cc[0],20.44-2.5*np.log10(a[2]/cc[0]),res))
fT=phot(tx+p[0],ty+p[1]); fA=(R[:, np.hypot(xx-tx-p[0],yy-ty-p[1])<1.8].sum(1))/cc[0]
# controls: field stars (own flux restored) and empty places
fs=[];fi=[]
for i in np.where(use&(tm>7.5)&(tm<16)&(gx>3)&(gx<nx-4)&(gy>3)&(gy<ny-4)&(np.hypot(gx-tx,gy-ty)>5))[0][np.argsort(tm[np.where(use&(tm>7.5)&(tm<16)&(gx>3)&(gx<nx-4)&(gy>3)&(gy<ny-4)&(np.hypot(gx-tx,gy-ty)>5))[0]])]:
    if all(np.hypot(gx[i]-gx[k],gy[i]-gy[k])>3 for k in fi) and len(fi)<NF: fi.append(i); fs.append(phot(gx[i]+p[0],gy[i]+p[1]))
ep=[];ec=[]
rng=np.random.default_rng(1)
for k in range(6000):
    x,y=rng.uniform(3.5,nx-4.5,2)
    if np.hypot(x-tx,y-ty)<5.5 or star[int(round(y)),int(round(x))]>np.percentile(star,75) or any(np.hypot(x-e[0],y-e[1])<2.2 for e in ep): continue
    ep.append((x,y)); ec.append(phot(x,y))
    if len(ep)>=40: break
print("field stars",len(fi),"empty",len(ep)); fT=fT-np.median(fT[q]); 
x0=int(round(tx+p[0]));y0=int(round(ty+p[1])); ap=[R[:,np.hypot(xx-tx-p[0],yy-ty-p[1])<r].sum(1)/cc[0] for r in (1.1,1.8,2.6)]
np.savez(OUT,cut=R[:,y0-7:y0+8,x0-7:x0+8].astype('f4'),cutx=x0-7,cuty=y0-7,ap=np.array(ap),txy=np.array([tx+p[0],ty+p[1]]),t=t,tchip=tim,tc=tc,q=Q,f=fT,fa=fA-np.median(fA[q]),rms=rms,bg=bgl,co=co,fs=np.array(fs),fmag=tm[fi],fid=np.array(fi),ep=np.array(ep),ec=np.array(ec),im=im,ref=ref,p=p,scale=cc[0],pos=np.array([rr,dd,*e]),cad=cad,quiet=q)
g=(Q&0b1010111111==0); print("quiet scatter per frame %.2f e/s"%(1.4826*np.median(abs(fT[q]-np.median(fT[q])))))
for a0 in np.arange(np.floor(t[0]),t[-1],.5):
    k=g&(t>=a0)&(t<a0+.5)
    if k.sum()>3: print("%.2f n %d flux %.1f +- %.2f  ap %.1f  emp %.2f  bg %.0f"%(a0+.25,k.sum(),np.median(fT[k]),1.4826*np.median(abs(fT[k]-np.median(fT[k])))/k.sum()**.5,np.median(fA[k]-np.median(fA[q])),np.median(np.array(ec)[:,k]),np.median(bgl[k])))
