"""ground.py: other ground images of NGC 1637_V1 -> scene.fit"""
import glob,sys,json,pickle,re; from scene import *; from concurrent.futures import ProcessPoolExecutor
p=(70.37299472742018,-2.860793115385164); cd=np.cos(np.radians(p[1]))
def coarse(G,A,t,f="gr/N1637_LS_r.fits",rng=60,rot=(0,)):
    """shift of t from cross-correlation with the Legacy r cutout (105 arcsec), optional rotation list; returns A,t,peak"""
    with fits.open(f) as h: L=h[0].data.astype(float); w=WCS(h[0].header).celestial
    s=.4; half=48; g=np.arange(-half,half,s); gx,gy=np.meshgrid(g,g); u,v=w.all_world2pix(p[0]-gx/3600/cd,p[1]+gy/3600,0); R=ndi.map_coordinates(L,[v,u],order=1,cval=0); hp=lambda z:ndi.gaussian_filter(z,1.2)-ndi.gaussian_filter(z,8)
    R=hp(np.nan_to_num(R)); c=np.percentile(R,99.5); R=np.clip(R,-c/3,c); H=half+rng; g2=np.arange(-H,H,s); x2,y2=np.meshgrid(g2,g2); best=None
    for r in rot:
        a=np.radians(r); AA=A@np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); P=AA@np.array([x2.ravel(),y2.ravel()])+t[:,None]; D=ndi.map_coordinates(np.nan_to_num(G,nan=np.nanmedian(G)),[P[1],P[0]],order=1,cval=np.nan).reshape(x2.shape); m=np.isfinite(D); D=np.where(m,D,np.nanmedian(D)); D=hp(D); c=np.percentile(D,99.5); D=np.clip(D,-c/3,c)*ndi.binary_erosion(m,iterations=15)
        cc=fftconvolve(D,R[::-1,::-1],mode="valid"); j=np.unravel_index(cc.argmax(),cc.shape); pk=cc.max()/(1.48*np.median(abs(cc-np.median(cc)))); n=len(g2)-len(g); d=(np.array([j[1],j[0]])-n/2)*s
        if best is None or pk>best[2]: best=(AA,t+AA@d,pk,r,d)
    return best
def clean(o,k=7):
    md=ndi.median_filter(np.nan_to_num(o),5); sg=1.48*np.nanmedian(abs(o-md)); o[o<md-k*sg]=np.nan; return o
def load(fn):
    b=os.path.basename(fn); rot=(0,)
    with fits.open(fn,ignore_missing_simple=True) as h:
        q=h[0].header
        if "EFOSC" in b or "ONTT" in b:
            d=h[0].data.astype("f4"); d[d>62000]=np.nan; ny,nx=d.shape
            fl=re.sub("[#_].*","",str(q.get("HIERARCH ESO INS FILT1 NAME") or q.get("HIERARCH ESO INS FILT2 NAME") or q.get("HIERARCH ESO INS FILT3 NAME") or "?"))
            sc=float(q.get("HIERARCH ESO INS PIXSCALE") or 0) or (.157*2 if "EFOSC" in b else .27 if nx>1500 else .37); ra,de=q["RA"],q["DEC"]; dx,dy=-(p[0]-ra)*3600*cd,(p[1]-de)*3600
            return clean(d),[(np.array([[sx,0],[0,sy]])/sc,np.array([nx/2,ny/2])+np.array([sx*dx,sy*dy])/sc) for sx in(1,-1) for sy in(1,-1)]+[(np.array([[0,sx],[sy,0]])/sc,np.array([nx/2,ny/2])+np.array([sx*dy,sy*dx])/sc) for sx in(1,-1) for sy in(1,-1)],fl,q["DATE-OBS"],q["EXPTIME"]
        if "WFI" in b:
            ra,de=q["RA"],q["DEC"]; sc=.238; X=4300-(p[0]-ra)*3600*cd/sc; Y=4100+(p[1]-de)*3600/sc; best=None
            for x in h[1:]:
                c1,c2=x.header["CRPIX1"],x.header["CRPIX2"]; u,v=X+c1-1,Y+c2-1
                if 0<u<2142 and 0<v<4128: d=x.data; t=np.array([u,v])
            y0=max(0,int(t[1])-700); d=d[y0:int(t[1])+700].astype("f4"); d[d>62000]=np.nan; return clean(d),[(np.eye(2)/sc,t-[0,y0])],q["HIERARCH ESO INS FILT1 NAME"].split("#")[1][0],q["DATE-OBS"],q["EXPTIME"]
        if "PS1full" in b:
            x=h[1]; w=WCS(x.header); t=np.array(w.all_world2pix(*p,0),float); y0,x0=int(t[1])-300,int(t[0])-300; d=x.data[y0:y0+600,x0:x0+600].astype("f8"); bs,bo=x.header.get("BSOFTEN"),x.header.get("BOFFSET")
            if bs: d=bo+bs*2*np.sinh(d/1.0857362)
            f=lambda a,b_:np.array(w.all_world2pix(p[0]-a/3600/cd,p[1]+b_/3600,0),float); return d,[(np.array([(f(10,0)-t)/10,(f(0,10)-t)/10]).T,t-[x0,y0])],b.split("_")[1][0],"stack 2010-2014",x.header.get("EXPTIME") or 0
        if "CFH12K" in b:  # cutout service leaves CRPIX unshifted: try both possible positions in the widest part
            x=max((x for x in h if x.data is not None),key=lambda x:x.data.shape[1]); d=x.data.astype("f4"); d[d==0]=np.nan; W_=d.shape[1]; y=x.header; f0=q.get("FILTER") or y.get("FILTER") or b.split("_")[2]
            C=np.array([[-y["CD1_1"],0],[0,y["CD2_2"]]])*3600; Ai=np.linalg.inv(C); return clean(d),[(Ai*np.array([[sx],[1]]),np.array([t0,352.])) for t0 in(W_-351.,351.) for sx in(1,-1)],{"Ha":"H","TiO":"T","CN":"C"}.get(f0,f0[0]),q.get("DATE-OBS") or y.get("DATE-OBS"),480
        for x in h:
            if x.data is None or x.data.ndim!=2: continue
            w=WCS(x.header).celestial; f=lambda a,b_:np.array(w.all_world2pix(p[0]-a/3600/cd,p[1]+b_/3600,0),float); t=f(0,0)
            if 0<t[0]<x.data.shape[1] and 0<t[1]<x.data.shape[0]:
                d=x.data.astype("f4"); d[~np.isfinite(d)]=np.nan; d[d==0]=np.nan; fl=b.split("_")[2][0]; y=x.header; return d,[(np.array([(f(10,0)-t)/10,(f(0,10)-t)/10]).T,t)],fl,q.get("DATE-OBS") or y.get("DATE-OBS") or "",q.get("EXPTIME") or y.get("EXPTIME") or 0
SM=dict(B="B",g="g",V="V",R="R",r="R",I="I",i="I",z="I",x="R",H="R",T="I",C="I",y="I")
def one(a):
    fn,S,bd=a
    try:
        L=load(fn)
        if L is None: return dict(fn=fn,err="not covered")
        o,TT,f,dt,ex=L; c=max((coarse(o,A,t,rng=25 if "WFI" not in fn else 80) for A,t in TT),key=lambda r:r[2]); best=None; s="R" if f not in SM else SM[f]
        for fw in(.7,1.1,1.6):
            r=fit(o,(c[0],c[1]),S[s],fw,bad=bd,nrand=60,search=4)
            if best is None or r["nresid"]<best["nresid"]: best=r
        import copy; cal=[]
        for (x,y,F) in S["cal"].get(s,S["cal"]["V"]):
            S2=copy.copy(S[s]); S2.z=S[s].z.copy(); i,j=int(round((y+S2.h)/.05)),int(round((x+S2.h)/.05)); k=slice(i-6,i+7),slice(j-6,j+7); yy,xx=np.mgrid[-6:7,-6:7]; m=np.hypot(yy,xx)<=4.5; st=S2.z[k]; bgd=np.median(st[~m]); tr=(st[m]-bgd).sum(); st[m]=bgd
            try: cal.append(fit(o,(best["A"],best["t"]),S2,max(.5,best["fwhm"]),bad=bd,nrand=2,star=(x,y),search=1)["f"]/tr)
            except Exception: pass
        return dict(fn=fn,filt=f,date=dt,exp=ex,cal=cal,pc=c[2],off=c[4],**best)
    except Exception as e:
        import traceback; return dict(fn=fn,err=repr(e)+traceback.format_exc()[-300:])
if __name__=="__main__":
    S=pickle.load(open("scN1637.pkl","rb")); f=lambda ra,de:(-(ra-.00016-p[0])*3600*cd,(de-.00019-p[1])*3600); bd=[(*f(70.36271,-2.86272),5.),(*f(70.3703,-2.8654),2.5),(21.3,9.6,10.)]
    F=[x for g in sys.argv[2:] for x in sorted(glob.glob(g))]
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(one,[(x,S,bd) for x in F]))
    pickle.dump(R,open(f"gr_{sys.argv[1]}.pkl","wb"))
    for r in R:
        if "err" in r: print(r["fn"][3:40],r["err"][:300]); continue
        print(r["fn"][3:30],r["date"][:16],r["filt"],int(r["exp"]),f"pc {r['pc']:.0f} fwhm {r['fwhm']:.2f} pk {r['peak']:.0f} reg {r['reg']:.2f} f {r['f']:.3f} ± {r['e']:.3f}",mag(r["f"],r["e"]),"cal",round(float(np.median(r["cal"])),2),"+-",round(float(np.std(r["cal"])),2),flush=True)
