# ATLAS stamps: forced PSF photometry at the place, field stars of the same frame as PSF, zero point and tie; empty places for the error
import numpy as np,pandas as pd,glob,sys,warnings,json; warnings.filterwarnings("ignore")
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
V="data/"
RA,DE=300.95788,-71.61337
g=pd.read_csv(V+"gaia.csv"); x=g.phot_bp_mean_mag-g.phot_rp_mean_mag; G=g.phot_g_mean_mag
r_=G-(-.09837+.08592*x+.1907*x**2-.1701*x**3+.02263*x**4); i_=G-(-.293+.6404*x-.09609*x**2-.002104*x**3); g_=G-(.2199-.6365*x-.1548*x**2+.0064*x**3)
g["o"]=.55*r_+.45*i_; g["c"]=.49*g_+.51*r_; dt=10.4; g["r1"]=g.ra+g.pmra.fillna(0)*dt/3.6e6/np.cos(np.radians(g.dec)); g["d1"]=g.dec+g.pmdec.fillna(0)*dt/3.6e6
R=8; yy,xx=np.mgrid[-R:R+1,-R:R+1]; rr=np.hypot(xx,yy)
rng=np.random.default_rng(3)
emp=None
def cut(im,x,y):
    a,b=int(round(x)),int(round(y)); return im[b-R:b+R+1,a-R:a+R+1],x-a,y-b
def one(fn):
    im,h=fits.getdata(fn,header=True); im=im.astype(float); w=WCS(h); ny,nx=im.shape; bnd=h["FILTER"].strip()
    sky=np.median(im[im>0]); im=im-sky; nz=1.4826*np.median(np.abs(im-np.median(im)))
    X,Y=w.all_world2pix(g.r1.values,g.d1.values,0); m=g[bnd].values
    inn=(X>R+3)&(X<nx-R-4)&(Y>R+3)&(Y<ny-R-4)
    near=lambda k,rad,dm:((np.hypot(X-X[k],Y-Y[k])<rad)&(G.values<G.values[k]+dm)).sum()-1
    cal=[k for k in np.where(inn&(m>13.2)&(m<16.6)&(np.abs(x.values-.9)<.6))[0] if near(k,8,3)==0]
    dx=[];dy=[];sh=[];fl=[];kk=[]
    for k in cal:
        s,fx,fy=cut(im,X[k],Y[k]); s=s-np.median(s[rr>6.5])
        if s.max()>.8*(h.get("SATURATE",50000)): continue
        q=np.maximum(s,0)*(rr<4); f=q.sum(); 
        if f<20*nz: continue
        cx,cy=(xx*q).sum()/f,(yy*q).sum()/f; dx.append(cx-fx);dy.append(cy-fy); sh.append((s,cx,cy)); kk.append(k)
    if len(kk)<6: return None
    ox,oy=np.median(dx),np.median(dy); P=[]
    for s,cx,cy in sh:
        z=map_coordinates(s,[yy+R+cy,xx+R+cx],order=3,mode="nearest"); P.append(z/z[rr<5].sum())
    P=np.median(P,0); P[rr>7]=0; P-=0; P/=P.sum()
    def ff(x0,y0):
        s,fx,fy=cut(im,x0,y0); p=map_coordinates(P,[yy+R-fy,xx+R-fx],order=3,mode="constant"); u=rr<4.5; A=np.c_[p[u],np.ones(u.sum())]; v=nz**2+np.maximum(0,0); c=np.linalg.lstsq(A,s[u],rcond=None)[0]; return c[0],s[u]-A @ c,c[0]*p[u].max()
    fs=np.array([ff(X[k]+ox,Y[k]+oy)[0] for k in kk]); zz=m[kk]+2.5*np.log10(np.maximum(fs,1e-3)); zp=np.median(zz); zs=1.4826*np.median(np.abs(zz-zp))
    tx,ty=map(float,w.all_world2pix(RA,DE,0)); 
    if not(R+2<tx<nx-R-3 and R+2<ty<ny-R-3): return None
    f,res,pk=ff(tx+ox,ty+oy)
    # empties around the place: no Gaia star G<20 within 5 px
    E=[]; tr=0
    while len(E)<40 and tr<4000:
        tr+=1; a,b=rng.uniform(-70,70,2)
        if np.hypot(a,b)<7: continue
        if (np.hypot(X-tx-a,Y-ty-b)[G.values<20.3]<5).any(): continue
        try: E.append(ff(tx+a,ty+b)[0])
        except Exception: pass
    E=np.array(E); e=1.4826*np.median(np.abs(E-np.median(E))); 
    # free centroid if bright
    s,fx,fy=cut(im,tx+ox,ty+oy); q=s-np.median(s[rr>6.5]); q=np.maximum(q,0)*(rr<3); c=((xx*q).sum()/q.sum()-fx,(yy*q).sum()/q.sum()-fy) if q.sum()>0 else (9,9)
    k=10**(-.4*(zp-23.9))  # to uJy
    return dict(f=fn.split("/")[-1],mjd=h["MJD-OBS"]+h["EXPTIME"]/2/86400,band=bnd,zp=zp,zps=zs,ncal=len(kk),fwhm=h.get("FWHM"),sky=sky,uJy=f*k,e=np.hypot(e,np.sqrt(max(f,0)/h.get("GAIN",1.9)))*k,emed=np.median(E)*k,chi=res.std()/nz,dx=c[0],dy=c[1],maglim=h.get("MAG5SIG",np.nan),ox=ox,oy=oy)
if __name__=="__main__":
    lo,hi=float(sys.argv[1]),float(sys.argv[2]); O=[]; bad=0
    for fn in sorted(glob.glob(V+"atlas/*.fits"),key=lambda s:s.split("/")[-1][3:]):
        if not lo<=int(fn.split("/")[-1][3:8])<=hi: continue
        try: r=one(fn)
        except Exception as ex: r=None; print(fn[-22:],repr(ex)[:100])
        if r: O.append(r)
        else: bad+=1
    d=pd.DataFrame(O).sort_values("mjd"); d.to_csv(V+f"out/atlas_{sys.argv[1]}.csv",index=False,float_format="%.5f"); print(len(d),"measured; bad",bad)
    d["S"]=d.uJy/d.e; d["n"]=np.floor(d.mjd-.2)   # nights
    print("control sd of S before 61180:",d[d.mjd<61180].S.std(),"median",d[d.mjd<61180].S.median(),"max",d[d.mjd<61180].S.max(),"n",(d.mjd<61180).sum())
    dd=d[(d.zps<.12)&(d.e<200)]
    for (n,b),q in dd.groupby(["n","band"]):
        if n<float(sys.argv[3]): continue
        wt=1/q.e**2; f=(q.uJy*wt).sum()/wt.sum(); e=max(1/np.sqrt(wt.sum()),0); s=f/e
        print("%.3f %s n=%d f=%7.1f +- %5.1f uJy  S=%5.1f  %s  chi %.1f  dxy %.2f %.2f zps %.3f"%(q.mjd.mean(),b,len(q),f,e,s,("mag %.2f+-%.2f"%(23.9-2.5*np.log10(f),1.086/s)) if s>3 else ">%.1f"%(23.9-2.5*np.log10(max(f,0)+3*e)),q.chi.mean(),q.dx.median(),q.dy.median(),q.zps.mean()))
