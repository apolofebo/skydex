# ATLAS stamps: PSF fit at the star with Gaia neighbours, zero point from Gaia stars of the same stamp, 4 empty control places; time = BJD_TDB at the star, mid exposure
import numpy as np,glob,csv,json,warnings,sys; warnings.filterwarnings("ignore")
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
from scipy.optimize import minimize_scalar
P=dict(rj=(86.06599,-23.50139),box=(156.48483,-46.63552),hop=(226.00852,-27.82990)); N=sys.argv[1]; RA,DE=P[N]
G=list(csv.DictReader(open("gaia_%s.csv"%N))); F=lambda s: float(s) if s else np.nan
ra,de,gm,col,pr,pd=[np.array([F(g[k]) for g in G]) for k in ("ra","dec","phot_g_mean_mag","bp_rp","pmra","pmdec")]
yr={"rj":3.,"box":3.2,"hop":9.4}[N]; de=de+np.nan_to_num(pd)*yr/3.6e6; ra=ra+np.nan_to_num(pr)*yr/3.6e6/np.cos(np.radians(de)); k=gm<20.3; ra,de,gm,col=ra[k],de[k],gm[k],col[k]
S=lambda a,b: 3600*np.hypot((ra-a)*np.cos(np.radians(DE)),de-b)
iso=np.array([not ((S(ra[i],de[i])<12)&(S(ra[i],de[i])>.1)&(gm<gm[i]+3)).any() for i in range(len(ra))])
ref=np.where(iso&(gm>12)&(gm<17)&np.isfinite(col)&(S(RA,DE)>20))[0]
sites=dict(haleakela="Haleakala",mauna_loa="mlo",sutherland="salt",rio_hurtado="ctio"); loc=dict(atlas_haleakela=(20.7075,-156.2569,3040),atlas_mauna_loa=(19.5362,-155.5763,3397),atlas_sutherland=(-32.378,20.811,1766),atlas_rio_hurtado=(-30.471,-70.765,1609))
V={v["product_id"].split(":")[-1].replace(".fits",""):v for v in json.load(open("atlas_%s.json"%N))["data"]}
def psf(xx,yy,x,y,s): r2=((xx-x)**2+(yy-y)**2)/s**2; return (1+r2/5)**-3.0
c0=SkyCoord(RA,DE,unit="deg"); out=[]; nb=0
for f in sorted(glob.glob("atlas_%s/*.fits"%N)):
    n=f.split("/")[-1][:-5]
    try:
        im,h=fits.getdata(f,header=True); im=im.astype(float); w=WCS(h); ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; x,y=w.all_world2pix(ra,de,0); tx,ty=[float(v) for v in w.all_world2pix(RA,DE,0)]
        med=np.median(im); s=1.4826*np.median(abs(im-med)); g=h.get("GAIN",2.)
        def fit(pos,sg,rad=7):
            x0,y0=pos[0]; b=np.hypot(xx-x0,yy-y0)<rad; A=np.array([psf(xx[b],yy[b],a,c,sg) for a,c in pos]+[np.ones(b.sum()),xx[b]-x0,yy[b]-y0]).T; d=im[b]; W=1/np.sqrt(s**2+np.maximum(d-np.median(d),0)/g); M=A*W[:,None]; X,*_=np.linalg.lstsq(M,d*W,rcond=None); C=np.linalg.inv(M.T @ M); r=(d-A @ X)*W; return X[0],C[0,0]**.5,(r @ r)/(b.sum()-A.shape[1])
        R=[i for i in ref if 9<x[i]<nx-10 and 9<y[i]<ny-10 and im[int(round(y[i])),int(round(x[i]))]<4e4]
        br=sorted(R,key=lambda i:gm[i])[:8]; sg=minimize_scalar(lambda q: np.median([fit([(x[i],y[i])],q)[2] for i in br]),bounds=(.7,4),method="bounded",options=dict(xatol=.02)).x
        fl=V[n]["filter"]; pred=(gm-0.32*col+0.05) if fl=="o" else (gm+0.13*col); z=[]
        for i in R:
            a,e,c2=fit([(x[i],y[i])],sg)
            if a>15*e: z.append(pred[i]+2.5*np.log10(a))
        z=np.array(z); ZP=np.median(z); near=[(x[i],y[i]) for i in np.where(S(RA,DE)<22)[0]]; a,e,c2=fit([(tx,ty)]+near,sg); ct=[fit([(tx+u,ty+v),(tx,ty)]+near,sg) for u,v in ((9,0),(-9,0),(0,9),(0,-9))]
        L=loc[V[n]["source"]]; T=Time(h["MJD-OBS"]+h["EXPTIME"]/172800.,format="mjd",scale="utc",location=EarthLocation.from_geodetic(L[1],L[0],L[2])); bj=(T.tdb+T.light_travel_time(c0,"barycentric",ephemeris="builtin")).jd-2457000
        q=10**(-.4*(ZP-23.9)); out.append([bj,fl,a*q,e*q*max(1,c2**.5),len(z),1.4826*np.median(abs(z-ZP)),c2,sg]+[u[0]*q for u in ct]+[n])
    except Exception as ex: nb+=1; last=repr(ex)
out.sort(key=lambda o:o[0]); print(N,"measured",len(out),"bad",nb,last if nb else "")
with open("atlas_%s_phot.csv"%N,"w") as g:
    print("btjd_star,filter,uJy,err_uJy,nref,zp_scatter,chi2,sigma_px,c1,c2,c3,c4,name",file=g)
    for o in out: print("%.6f,%s,%.1f,%.1f,%d,%.3f,%.2f,%.2f,%.1f,%.1f,%.1f,%.1f,%s"%tuple(o),file=g)
if len(sys.argv)>2:
    for o in out: print("%.5f %s %7.1f +- %5.1f uJy  mag %s  nref %d zpsc %.3f chi2 %.2f ctrl %s %s"%(o[0],o[1],o[2],o[3],"%.2f"%(23.9-2.5*np.log10(o[2])) if o[2]>3*o[3] else ">%.1f"%(23.9-2.5*np.log10(3*o[3])),o[4],o[5],o[6]," ".join("%.0f"%u for u in o[8:12]),o[12][:22]))
