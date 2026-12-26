# forced aperture photometry of the target and all point sources on the DECam chips, ensemble zero point with a plane per frame. out: out/decam_lc.npz
import glob,os,warnings,csv,sys; warnings.filterwarnings("ignore"); import numpy as np
from astropy.io import fits; from astropy.wcs import WCS; from scipy import ndimage as nd; from scipy.spatial import cKDTree
W="data/"; RA,DE=98.668406,-48.203677; NB=(98.668172,-48.206089); cd=np.cos(np.radians(DE)); FAC=float(sys.argv[1]) if len(sys.argv)>1 else 0.8
def load(f):
    h=fits.open(f); d=h[1].data.astype(np.float32); return h[0].header,h[1].header,d,WCS(h[1].header)
def photo(d,x,y,r,ri,ro):
    out=np.full((len(x),4),np.nan); n=int(ro+2)
    for k,(a,b) in enumerate(zip(x,y)):
        i,j=int(round(a)),int(round(b))
        if not(n<i<d.shape[1]-n-1 and n<j<d.shape[0]-n-1): continue
        s=d[j-n:j+n+1,i-n:i+n+1]; yy,xx=np.mgrid[-n:n+1,-n:n+1]; R=np.hypot(xx-(a-i),yy-(b-j)); v=s[(R>ri)&(R<ro)]; v=v[np.isfinite(v)]
        for _ in range(4): m,sd=np.median(v),1.4826*np.median(abs(v-np.median(v))); v=v[abs(v-m)<2.5*sd]
        w=np.clip(r+.5-R,0,1); A=w.sum(); F=np.nansum((s-m)*w); out[k]=F,np.sqrt(sd**2*A*(1+A/len(v))+max(F,0)/GAIN),np.nanmax(s[R<4]),m
    return out
def cen(d,x,y,n=6):
    X=[];
    for a,b in zip(x,y):
        i,j=int(round(a)),int(round(b)); 
        if not(12<i<d.shape[1]-13 and 12<j<d.shape[0]-13): X.append((np.nan,np.nan)); continue
        s=d[j-n:j+n+1,i-n:i+n+1]; yy,xx=np.mgrid[-n:n+1,-n:n+1]; w=np.clip(s-np.median(d[j-12:j+13,i-12:i+13]),0,None)*(np.hypot(xx,yy)<=n); X.append((i+(w*xx).sum()/w.sum(),j+(w*yy).sum()/w.sum()))
    return np.array(X)
def fwhm(d,x,y):
    v=[]
    for a,b in zip(x,y):
        i,j=int(round(a)),int(round(b))
        if not(16<i<d.shape[1]-17 and 16<j<d.shape[0]-17): continue
        s=d[j-15:j+16,i-15:i+16]; yy,xx=np.mgrid[-15:16,-15:16]; R=np.hypot(xx-(a-i),yy-(b-j)); s=s-np.median(s[R>12]); pk=np.median(s[R<1.0]); q=np.argsort(R.ravel()); r,p=R.ravel()[q],s.ravel()[q]; k=[np.median(p[(r>=t-.5)&(r<t+.5)]) for t in np.arange(1,12)]; k=np.array(k); 
        if pk<=0 or (k>pk/2).all(): continue
        z=np.argmax(k<pk/2); v.append(2*np.interp(pk/2,[k[z],k[z-1] if z else pk],[z+1,z if z else .3]))
    return np.median(v)
G=np.array([(float(r["ra"]),float(r["dec"]),float(r["phot_g_mean_mag"])) for r in csv.DictReader(open(W+"code/gaia.csv")) if r["phot_g_mean_mag"]]); GS=G[(G[:,2]>16.5)&(G[:,2]<19.5)]
# reference list: detections on three i frames with S9
def detect(f):
    h0,h1,d,w=load(f); s=d-nd.median_filter(d[::8,::8],31).repeat(8,0).repeat(8,1)[:d.shape[0],:d.shape[1]] if d.shape[0]%8==0 else d-np.median(d); s=np.nan_to_num(s); g=nd.gaussian_filter(s,1.7); sd=1.4826*np.median(abs(g-np.median(g))); m=(g==nd.maximum_filter(g,9))&(g>7*sd); y,x=np.where(m); c=cen(np.nan_to_num(d),x,y,4); ok=np.isfinite(c[:,0]); ra,de=w.all_pix2world(c[ok,0],c[ok,1],0); return np.c_[ra,de]
fl=sorted(glob.glob(W+"decam/*.fits.fz")); ref=[f for f in fl if "1349897" in f or "1349889" in f or "1349901" in f] or [f for f in fl if "/i_13498" in f][:3]; cat=np.zeros((0,2))
for f in ref:
    c=detect(f); 
    if len(cat): t=cKDTree(cat*[cd,1]); q,_=t.query(c*[cd,1]); c=c[q>1.2/3600]
    cat=np.r_[cat,c]
near=(abs((cat[:,0]-RA)*cd)<.11)&(abs(cat[:,1]-DE)<.07); cat=cat[near]; t=cKDTree(cat*[cd,1]); q,_=t.query(cat*[cd,1],k=2); iso=q[:,1]*3600; keep=np.hypot((cat[:,0]-RA)*cd,cat[:,1]-DE)*3600>1.5; keep&=np.hypot((cat[:,0]-NB[0])*cd,cat[:,1]-NB[1])*3600>1.5; cat=np.r_[[[RA,DE],list(NB)],cat[keep]]; iso=np.r_[99,99,iso[keep]]; print("list",len(cat),flush=True)
rows=[]; F=[];E=[];C=[];XY=[]
for f in fl:
    h0,h1,d,w=load(f); GAIN=float(h1.get("GAINA",h0.get("GAINA",4))); chip=f.split("_")[-1][:-8]; assert h1["EXTNAME"].strip()==chip,(f,h1["EXTNAME"])
    x,y=w.all_world2pix(GS[:,0],GS[:,1],0); ok=(x>20)&(x<d.shape[1]-20)&(y>20)&(y<d.shape[0]-20); c=cen(d,x[ok],y[ok]); off=np.nanmedian(c-np.c_[x[ok],y[ok]],0); fw=fwhm(d,c[:,0],c[:,1]); X,Y=w.all_world2pix(cat[:,0],cat[:,1],0); X=X+off[0];Y=Y+off[1]; r=FAC*fw; p=photo(d,X,Y,r,max(4.5*r,14) if 0 else 16,26); p2=photo(d,X,Y,1.7*fw,16,26)
    T=float(h0["EXPTIME"]); fil=os.path.basename(f)[0]; mj=float(h0["MJD-OBS"])+T/2/86400; rows.append((fil,int(os.path.basename(f).split("_")[1]),mj,T,fw*.2626,float(h0.get("AIRMASS",0) or 0),X[0],Y[0],off[0],off[1])); F.append(p[:,0]/T);E.append(p[:,1]/T);C.append(np.c_[p2[:,0]/p[:,0],p[:,2]]);XY.append(np.c_[X,Y])
    print("%s %d mid MJD %.5f exp %.0f seeing %.2f as airmass %.2f star at %.0f %.0f (margin %.0f px) wcs shift %.2f %.2f px flux %.2f +- %.2f snr %.0f peak %.0f bg %.0f gaia stars %d"%(*rows[-1][:6],X[0],Y[0],min(X[0],Y[0],d.shape[1]-X[0],d.shape[0]-Y[0]),*off,F[-1][0],E[-1][0],F[-1][0]/E[-1][0],p[0,2],p[0,3],ok.sum()),flush=True)
np.savez(W+"out/decam_%.1f.npz"%FAC,rows=np.array(rows,dtype=object),F=np.array(F),E=np.array(E),C=np.array(C),cat=cat,iso=iso,allow_pickle=True)
