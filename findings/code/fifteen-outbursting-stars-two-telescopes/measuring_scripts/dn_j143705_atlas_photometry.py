# all public ATLAS images: star fit at the event's place and at 4 empty places (same fit), zero point from Gaia stars in the stamp. part k of n
import numpy as np,glob,csv,json,warnings,sys; warnings.filterwarnings("ignore")
from astropy.io import fits
from astropy import log; log.setLevel("ERROR")
from astropy.wcs import WCS
from astropy.time import Time
k0,n0=int(sys.argv[1]),int(sys.argv[2]); G=list(csv.DictReader(open("gaia_ref.csv"))); Fl=lambda s: float(s) if s not in("",None) else np.nan
ra0,de0,gm,col,pr,pd=[np.array([Fl(g[k]) for g in G]) for k in ("ra","dec","phot_g_mean_mag","bp_rp","pmra","pmdec")]; TR,TD=219.27222,-41.99580; cd=np.cos(np.radians(TD))
k=(gm<20.6)&(np.hypot((ra0-TR)*cd,de0-TD)*3600<230); ra0,de0,gm,col,pr,pd=[v[k] for v in(ra0,de0,gm,col,pr,pd)]
off=[(0,0)]; sE,sN=(ra0-TR)*cd*3600,(de0-TD)*3600
rng=np.random.default_rng(5)   # empty places: nearest star brighter than 19 as far as the target's own (12"), none closer than 9"
while len(off)<5:
    e,n=rng.uniform(-110,110,2); d=np.hypot(sE-e,sN-n)
    if d[gm<20.6].min()>9 and 10<d[gm<18.5].min()<20 and all(np.hypot(e-a,n-b)>25 for a,b in off): off.append((e,n))
off=np.array(off)
if k0==0: print("control places E N:",off[1:].round(1).tolist())
V={v["product_id"].split(":")[-1].replace(".fits",""):v for v in json.load(open("atlas/atlas_fixed.json"))["data"]}
iso=np.array([not ((np.hypot(sE-sE[i],sN-sN[i])<13)&(np.hypot(sE-sE[i],sN-sN[i])>.1)&(gm<gm[i]+2.5)).any() for i in range(len(gm))]); ref=np.where(iso&(gm>12.5)&(gm<17.6)&np.isfinite(col))[0]
def psf(xx,yy,x,y,s): return np.exp(-.5*((xx-x)**2+(yy-y)**2)/s**2)/(2*np.pi*s*s)
def fit(im,xx,yy,pos,s,rad,noise,gain):
    x0,y0=pos[0]; X,Y=int(round(x0)),int(round(y0)); r=int(rad)+1; sl=(slice(max(0,Y-r),Y+r+1),slice(max(0,X-r),X+r+1)); a,b_,d=xx[sl],yy[sl],im[sl]; b=np.hypot(a-x0,b_-y0)<rad; A=np.array([psf(a[b],b_[b],x,y,s) for x,y in pos]+[np.ones(b.sum())]).T; d=d[b]; w=1/np.sqrt(noise**2+np.maximum(d-np.median(d),0)/gain)
    C=np.linalg.pinv((A*w[:,None]).T @ (A*w[:,None])); q=C @ (A*w[:,None]).T @ (d*w); z=(d-A @ q)*w; return q[0],C[0,0]**.5,(z @ z)/max(1,b.sum()-A.shape[1])
out=[]; bad=0
for f in sorted(glob.glob("atlas/s08/*.fits"))[k0::n0]:
    n=f.split("/")[-1][:-5]
    try:
        im,h=fits.getdata(f,header=True); im=im.astype(float); w=WCS(h); ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; t=Time(h["MJD-OBS"]+h["EXPTIME"]/172800.,format="mjd"); yr=t.jyear-2016; de=de0+np.nan_to_num(pd)*yr/3.6e6; ra=ra0+np.nan_to_num(pr)*yr/3.6e6/cd
        x,y=w.all_world2pix(ra,de,0); px,py=w.all_world2pix(TR+off[:,0]/3600/cd,TD+off[:,1]/3600,0); med=np.median(im); d=np.diff(im,axis=1); s=1.4826*np.median(abs(d-np.median(d)))/2**.5; gain=h.get("GAIN",2.)
        R=[i for i in ref if 9<x[i]<nx-10 and 9<y[i]<ny-10 and im[int(round(y[i])),int(round(x[i]))]<.7*h.get("SATURATE",5e4)]; br=sorted(R,key=lambda i:gm[i])[:10]; gr=np.arange(.8,3.3,.1); sg=gr[np.argmin([np.median([fit(im,xx,yy,[(x[i],y[i])],q,7,s,gain)[2] for i in br]) for q in gr])]
        b=h["FILTER"]; z=[]
        for i in R:
            a,e,_=fit(im,xx,yy,[(x[i],y[i])],sg,7,s,gain); pred=(gm[i]-0.32*col[i]+0.05) if b=="o" else (gm[i]+0.38*col[i]-.03)
            if a>12*e: z.append(pred+2.5*np.log10(a))
        z=np.array(z); ZP=np.median(z); row=[n,"%.6f"%t.mjd,b,"%.3f"%ZP,"%.2f"%sg,len(z),"%.3f"%(1.4826*np.median(abs(z-ZP)))]
        for j in range(5):
            nb=[(x[i],y[i]) for i in np.where((np.hypot(sE-off[j,0],sN-off[j,1])<26)&(gm<20))[0]]; a,e,c2=fit(im,xx,yy,[(px[j],py[j])]+nb,sg,9,s,gain); sc=10**(-.4*(ZP-25)); row+=["%.2f"%(a*sc),"%.2f"%(e*sc*max(1,c2**.5))]
        out.append(row)
    except Exception as ex: bad+=1; last=repr(ex)
with open(f"out/aphot_{k0}.csv","w") as g: [print(",".join(map(str,r)),file=g) for r in out]
print(k0,"measured",len(out),"bad",bad,last if bad else "")
