# pixel model from quiet frames (constant, drift, background, slopes, time; per orbit), then a star-shaped fit at the target and 8 empty places. two passes: outbursts found in pass 1 are masked in pass 2
import sys,glob,os,numpy as np,warnings; warnings.filterwarnings("ignore")
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time; from astropy.coordinates import SkyCoord,get_body_barycentric; import astropy.units as u; from scipy.special import erf
W="data/"; RA,DE=98.668275,-48.203820; c0=SkyCoord(RA*u.deg,DE*u.deg)
OFF={"tgt":(0,0),"e1":(3.5,0),"e2":(-3.5,0),"e3":(0,3.5),"e4":(0,-3.5),"e5":(-3,-3),"e6":(3,-3),"e7":(3,3),"e8":(-3,3)}
def psf(x0,y0,s,n):
    g=np.arange(n); e=lambda c:0.5*(erf((g+.5-c)/s/2**.5)-erf((g-.5-c)/s/2**.5)); return np.outer(e(y0),e(x0))
def load(s):
    h=fits.open(W+f"cut/s{s:04d}.fits"); d=h[1].data; t=np.array(d["TIME"],float); q=np.array(d["QUALITY"]); f=np.array(d["FLUX"],float); tc=np.array(d["TIMECORR"],float); ok=np.isfinite(t)&(t>0)&(q==0)&np.isfinite(f).all((1,2))&(np.abs(f).sum((1,2))>0)
    return t[ok],tc[ok],f[ok],WCS(h[2].header),h[1].header
def bary(t,tc):
    jd=Time(t-tc+2457000,format="jd",scale="tdb"); p=get_body_barycentric("earth",jd).xyz.to(u.au).value; return t-tc+(p.T @ c0.cartesian.xyz.value)*499.004784/86400
def clean(s,obs=()):
    t,tc,f,w,hd=load(s); n=f.shape[1]; bg=np.median(f.reshape(len(f),-1),1); x0,y0=map(float,w.all_world2pix(RA,DE,0)); o=np.zeros(len(t),bool)
    for a,b in obs: o|=(t>a)&(t<b)
    good=bg<np.median(bg)+4*1.4826*np.median(abs(bg-np.median(bg)))+15; seg=np.zeros(len(t),int)
    for g in np.where(np.diff(t)>0.5)[0]: seg[g+1:]+=1
    R=np.full(f.shape,np.nan); refs=[]; yy,xx=np.mgrid[:n,:n]; far=(np.hypot(xx-x0,yy-y0)>2.6).ravel()
    for k in range(seg.max()+1):
        i=np.where(seg==k)[0]; q=i[good[i]&~o[i]]
        if len(q)<40: continue
        ref=np.median(f[q],0); gy,gx=np.gradient(ref); A=np.c_[gx.ravel(),gy.ravel(),np.ones(n*n),(xx-x0).ravel(),(yy-y0).ravel(),ref.ravel()][far]
        X=np.linalg.lstsq(A,(f[i]-ref).reshape(len(i),-1)[:,far].T,rcond=None)[0]; tt=(t[i]-t[q].mean())/10; B=np.c_[np.ones(len(i)),X[0],X[1],X[2]/50,X[3],X[4],tt]; qi=np.isin(i,q)
        C=np.linalg.lstsq(B[qi],f[q].reshape(len(q),-1),rcond=None)[0]; res=f[q].reshape(len(q),-1)-B[qi] @ C; kk=(np.abs(res)<5*1.4826*np.median(np.abs(res),0)+1e-6).mean(1)>0.95
        C=np.linalg.lstsq(B[qi][kk],f[q].reshape(len(q),-1)[kk],rcond=None)[0]; R[i]=(f[i].reshape(len(i),-1)-B @ C).reshape(-1,n,n); refs.append((k,ref,len(q)))
    return dict(t=bary(t,tc),traw=t,R=R,good=good,o=o,seg=seg,x0=x0,y0=y0,refs=refs,w=w,bg=bg,n=n,hd=hd)
def phot(c,dx=0,dy=0,sg=0.85,rad=2.6):
    n=c["n"]; P=psf(c["x0"]+dx,c["y0"]+dy,sg,n); yy,xx=np.mgrid[:n,:n]; m=(np.hypot(xx-c["x0"]-dx,yy-c["y0"]-dy)<rad).ravel(); A=np.c_[P.ravel(),np.ones(n*n)][m]; ok=np.isfinite(c["R"][:,0,0]); y=np.full(len(c["t"]),np.nan)
    y[ok]=np.linalg.lstsq(A,c["R"][ok].reshape(ok.sum(),-1)[:,m].T,rcond=None)[0][0]; return y
def binned(t,y,g,w=0.25):
    b=np.floor(t/w).astype(int); T=[];Y=[]
    for k in np.unique(b[g]):
        m=(b==k)&g&np.isfinite(y)
        if m.sum()>3: T.append(t[m].mean()); Y.append(np.median(y[m]))
    return np.array(T),np.array(Y)
def humps(T,Y):
    b=np.median(Y); sd=1.4826*np.median(abs(Y-b)); h=np.where(Y-b>max(4*sd,2.5))[0]; out=[]
    if len(h):
        for q in np.split(h,np.where(np.diff(T[h])>0.6)[0]+1):
            if len(q)>=2: j=q[np.argmax(Y[q])]; out.append((T[q[0]],T[q[-1]],T[j],Y[j]-b))
    return b,sd,out
FIX={6:[(1482.55,1488.0)]}
if __name__=="__main__":
    for fn in sorted(glob.glob(W+"cut/s????.fits")):
        s=int(fn[-9:-5])
        try:
            obs=list(FIX.get(s,[])); c=clean(s,obs); T,Y=binned(c["t"],phot(c),c["good"]); b,sd,H=humps(T,Y); new=[(a-.6,e+1.0) for a,e,p,v in H]
            if new and s not in FIX: c=clean(s,new); 
            L={k:phot(c,*v) for k,v in OFF.items()}; np.savez(W+f"out/lc_{s:04d}.npz",t=c["t"],traw=c["traw"],good=c["good"],o=c["o"],seg=c["seg"],bg=c["bg"],**L)
            cad=np.median(np.diff(c["t"]))*1440; T,Y=binned(c["t"],L["tgt"],c["good"]); b,sd,H=humps(T,Y); hd=c["hd"]
            print("S%d cam %s ccd %s cad %.1f min n=%d good=%d t %.1f..%.1f xy %.1f %.1f days %.1f | 6 h bins sd %.2f max %.1f | empty max "%(s,hd.get("CAMERA"),hd.get("CCD"),cad,len(c["t"]),c["good"].sum(),c["t"][0],c["t"][-1],c["x0"],c["y0"],len(T)*.25,sd,Y.max()-b)+" ".join("%.1f"%((lambda q:q.max()-np.median(q))(binned(c["t"],L[k],c["good"])[1])) for k in OFF if k!="tgt"),flush=True)
            for a,e,p,v in H: print("     excess %.2f..%.2f peak %.2f %.1f e/s T=%.2f; same time in empty places: "%(a,e,p,v,20.44-2.5*np.log10(v))+" ".join("%.1f"%np.nanmedian(L[k][(abs(c["t"]-p)<.13)&c["good"]]) for k in OFF if k!="tgt"),flush=True)
        except Exception as ex: print("S%d ERR %r"%(s,ex),flush=True)
