# ATLAS stamps: star-shaped fit at the place, at empty places and on field stars, with Gaia neighbours; zero point from Gaia stars of the same stamp.  atphot.py NAME RA DEC [resume]
import numpy as np,glob,csv,json,warnings,sys,os; warnings.filterwarnings("ignore")
from astropy.io import fits
from astropy import log; log.setLevel("ERROR")
from astropy.wcs import WCS
from astropy.time import Time
from scipy.optimize import minimize_scalar
n0,TR,TD=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); cd=np.cos(np.radians(TD)); F=lambda s: float(s) if s else np.nan
G=list(csv.DictReader(open(f"gaia_{n0}.csv"))); ra0,de0,gm,col,pr,pd=[np.array([F(g[k]) for g in G]) for k in ("ra","dec","phot_g_mean_mag","bp_rp","pmra","pmdec")]; pr,pd=np.nan_to_num(pr),np.nan_to_num(pd)
S=lambda a,b,c,d: 3600*np.hypot((a-c)*cd,b-d)
iso=lambda i,r,dm: not ((S(ra0,de0,ra0[i],de0[i])<r)&(np.arange(len(gm))!=i)&(gm<gm[i]+dm)).any()
dT=S(ra0,de0,TR,TD); ref=[i for i in range(len(gm)) if 12.8<gm[i]<17.2 and np.isfinite(col[i]) and dT[i]>25 and iso(i,13,2.5)]
# field stars for the test, isolated, inside 0.035 deg
test=[]
for lo,hi in ((16.3,16.9),(16.9,17.4),(17.4,17.9),(17.9,18.4),(18.4,18.9),(18.9,19.4)):
    c=sorted([i for i in range(len(gm)) if lo<gm[i]<hi and np.isfinite(col[i]) and 40<dT[i]<150 and iso(i,14,1.2)],key=lambda i:dT[i])[:2]; test+=c
# empty places: 12 around the target, same distance from the nearest bright star when there is one, no Gaia star (G<20.7) within 7 arcsec
b=[i for i in range(len(gm)) if gm[i]<14.5 and dT[i]<40]; emp=[]
cx,cy,r=(ra0[b[0]],de0[b[0]],dT[b[0]]) if b else (TR,TD,20.)
for a in np.arange(0,360,10):
    x,y=cx+r*np.cos(np.radians(a))/3600/cd,cy+r*np.sin(np.radians(a))/3600
    if S(x,y,TR,TD)>11 and S(ra0,de0,x,y).min()>7 and all(S(x,y,*e)>7 for e in emp): emp.append((x,y))
emp=emp[:8]; print("ref",len(ref),"test stars",[round(gm[i],2) for i in test],"empty",len(emp),"bright neighbour",[(round(gm[i],2),round(dT[i],1)) for i in b],flush=True)
def psf(xx,yy,x,y,s): return np.exp(-.5*((xx-x)**2+(yy-y)**2)/s**2)/(2*np.pi*s*s)
def fit(im,x0,y0,nb,s,rad,noise,gain):
    i0,i1=max(0,int(y0-rad-1)),int(y0+rad+3); j0,j1=max(0,int(x0-rad-1)),int(x0+rad+3); sub=im[i0:i1,j0:j1]; yy,xx=np.mgrid[i0:i0+sub.shape[0],j0:j0+sub.shape[1]]; m=(np.hypot(xx-x0,yy-y0)<rad)&np.isfinite(sub)
    A=np.array([psf(xx[m],yy[m],x,y,s) for x,y in [(x0,y0)]+nb]+[np.ones(m.sum()),xx[m]-x0,yy[m]-y0]).T; d=sub[m]; W=1/np.sqrt(noise**2+np.maximum(d-np.median(d),0)/gain); B=A*W[:,None]; X,*_=np.linalg.lstsq(B,d*W,rcond=None); C=np.linalg.pinv(B.T @ B); r=(d-A @ X)*W
    return X[0],C[0,0]**.5,(r @ r)/max(1,m.sum()-A.shape[1])
out=f"{n0}/phot.csv"; done=set()
if os.path.exists(out): done={l.split(",")[0] for l in open(out)}
else: open(out,"w").write("name,mjd_tdb,filter,exp,zp,zpscat,nref,sigma,sky,noise,"+",".join(f"{k}{i},{k}{i}e,{k}{i}c" for k,l in (("t",[0]),("s",test),("e",emp)) for i in range(len(l)))+"\n")
o=open(out,"a"); nb=0; last=""; k=0
for f in sorted(glob.glob(f"{n0}/img/*.fits")):
    nm=os.path.basename(f)[:-5]
    if nm in done: continue
    try:
        im,h=fits.getdata(f,header=True); im=im.astype(float); w=WCS(h); ny,nx=im.shape; t=Time(h["MJD-OBS"]+h.get("EXPTIME",30)/172800.,format="mjd",scale="utc").tdb.mjd; dt=(t-57388.5)/365.25; ra=ra0+pr*dt/3.6e6/cd; de=de0+pd*dt/3.6e6; x,y=w.all_world2pix(ra,de,0)
        med=np.nanmedian(im); s=1.4826*np.nanmedian(abs(im-med)); gain=h.get("GAIN",2.) or 2.; sat=h.get("SATURATE",5e4)
        R=[i for i in ref if 9<x[i]<nx-10 and 9<y[i]<ny-10 and np.isfinite(im[int(y[i])-2:int(y[i])+3,int(x[i])-2:int(x[i])+3]).all() and im[int(round(y[i])),int(round(x[i]))]<.7*sat]
        br=sorted(R,key=lambda i:gm[i])[:9]; sg=minimize_scalar(lambda q:np.median([fit(im,x[i],y[i],[],q,7,s,gain)[2] for i in br]),bounds=(.7,3.5),method="bounded",options=dict(xatol=.03)).x
        b=h["FILTER"]; pred=(gm-0.32*col+0.05) if b=="o" else (gm+0.13*col); z=[]
        for i in R:
            a,e,_=fit(im,x[i],y[i],[],sg,7,s,gain)
            if a>12*e: z.append(pred[i]+2.5*np.log10(a))
        z=np.array(z); zp=np.median(z); u=10**(-.4*(zp-25)); row=[nm,"%.6f"%t,b,"%g"%h.get("EXPTIME",30),"%.3f"%zp,"%.3f"%(1.4826*np.median(abs(z-zp))),len(z),"%.2f"%sg,"%.1f"%med,"%.2f"%s]
        near=lambda X,Y,me=None:[(x[i],y[i]) for i in np.where((np.hypot(x-X,y-Y)<14)&(gm<19.6))[0] if i!=me]
        P=[(TR,TD,None)]+[(ra[i],de[i],i) for i in test]+[(a,b2,None) for a,b2 in emp]
        for a,b2,me in P:
            X,Y=[float(v) for v in w.all_world2pix(a,b2,0)]
            if not(6<X<nx-7 and 6<Y<ny-7): row+=["nan"]*3; continue
            q,e,c=fit(im,X,Y,near(X,Y,me),sg,8,s,gain); row+=["%.2f"%(q*u),"%.2f"%(e*u*max(1,c)**.5),"%.2f"%c]
        o.write(",".join(map(str,row))+"\n"); k+=1
        if k%300==0: o.flush(); print(k,nm,flush=True)
    except Exception as ex: nb+=1; last=nm+" "+repr(ex)
o.close(); print("measured",k,"bad",nb,last,flush=True)
