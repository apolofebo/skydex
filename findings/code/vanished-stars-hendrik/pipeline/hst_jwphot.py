"""jwphot.py name ra,dec(ref-frame) refvetname-hst-file : register JWST cutouts to HST ref image, photometry + stamps"""
import sys,glob; from vlib import *; from scipy.spatial import cKDTree
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
nm=sys.argv[1]; p=tuple(map(float,sys.argv[2].split(","))); refs=sys.argv[3:]
W=12/3600; cd=np.cos(np.radians(p[1]))
def peaks(d,w,ps,fw):
    b=ndi.median_filter(d,int(1.2/ps)|1); z=np.nan_to_num(d-b); g=ndi.gaussian_filter(z,fw/2.35); s=1.48*np.median(abs(g[g!=0])); y,x=np.nonzero((g==ndi.maximum_filter(g,3))&(g>5*s)); o=np.argsort(-g[y,x])
    ra,de=w.all_pix2world(x[o],y[o],0); return np.c_[(ra-p[0])*cd*3600,(de-p[1])*3600],g[y,x][o]
I=Img(fetch(refs[0]),(np.array([-W,W,-W,W])/cd+p[0],np.array([-W,-W,W,W])+p[1])); I.prep(); A,_=peaks(I.d,I.wcs,I.scale,.12/I.scale); print("ref",len(A))
fw={"f150w":.05,"f200w":.066,"f277w":.09,"f300m":.1,"f360m":.12,"f444w":.145,"f770w":.27,"f1000w":.33,"f2100w":.67,"f335m":.11}
off0=None; st=[]
def key(f): return int(re.search(r"f(\d+)",f).group(1))
import re
T=cKDTree(A[:250])
for f in sorted(glob.glob(f"jw/{nm}_*.fits"),key=key):
    h=fits.open(f)[0]; d=h.data; w=WCS(h.header); ps=np.sqrt(h.header["PIXAR_A2"]); fl=re.search(r"f\d+[wmn]",f).group(0); B,g=peaks(d,w,ps,fw[fl]/ps); C=B[:400]
    dd=np.concatenate([A[:250][j]-C[n] for n,j in enumerate(T.query_ball_point(C,2.5)) if j]+[np.zeros((0,2))]); H,ex,ey=np.histogram2d(dd[:,0],dd[:,1],bins=100,range=[[-2.5,2.5]]*2); H=ndi.gaussian_filter(H,1); a=np.unravel_index(H.argmax(),H.shape); z=(H.max()-H.mean())/H.std(); o=np.array([ex[a[0]]+.025,ey[a[1]]+.025]); q,j=T.query(C+o,distance_upper_bound=.1); m=np.isfinite(q); n=m.sum()
    if n>5: o=np.median(A[:250][j[m]]-C[m],0)
    if z<8 and off0 is not None: o=off0; n=-1
    elif off0 is None: off0=o
    x,y=[float(v) for v in w.all_world2pix(p[0]-o[0]/3600/cd,p[1]-o[1]/3600,0)]
    r=max(.08,fw[fl]*.75)/ps; yy,xx=np.indices(d.shape)
    def ph(x,y):
        R=np.hypot(xx-x,yy-y); an=d[(R>2*r)&(R<4*r)]; an=an[np.isfinite(an)]; b=np.median(an); c=np.clip(r+.5-R,0,1); return np.nansum((d-b)*c),(c**2).sum()**.5*1.48*np.median(abs(an-b))
    F,_=ph(x,y); rng=np.random.default_rng(1); E=np.array([ph(x+dx,y+dy)[0] for dx,dy in rng.uniform(-1.5/ps,1.5/ps,(150,2)) if np.hypot(dx,dy)>2*r]); e=1.48*np.median(abs(E-np.median(E)))
    jy=h.header["PIXAR_SR"]*1e6*1.6 # aperture corr ~1.6
    P=B+o; k=np.argsort(np.hypot(*P.T))[:3]
    print(f"{fl:6s} {h.header.get('DATE-OBS')} reg n={n} z={z:.0f} off={o.round(3)} F={F*jy*1e6:.3f} uJy ±{e*jy*1e6:.3f} S/N {F/e:.1f} mAB={-2.5*np.log10(max(F,e)*jy/3631):.2f} nearest:",[(round(float(np.hypot(*P[i])),3),P[i].round(2).tolist(),round(float(-2.5*np.log10(max(ph(*w.all_world2pix((P[i][0]-o[0])/3600/cd+p[0],(P[i][1]-o[1])/3600+p[1],0))[0],1e-9)*jy/3631)),2)) for i in k])
    n_=60; gy,gx=np.mgrid[-n_:n_+1,-n_:n_+1]*(2./n_); u,v=w.all_world2pix(p[0]+(-gx-o[0])/3600/cd,p[1]+(gy-o[1])/3600,0); st.append((fl+" "+str(h.header.get('DATE-OBS')),ndi.map_coordinates(np.nan_to_num(d),[v,u],order=1)))
fig,ax=plt.subplots(2,(len(st)+2)//2,figsize=(3*((len(st)+2)//2),6.4)); ax=ax.ravel()
n_=60; gy,gx=np.mgrid[-n_:n_+1,-n_:n_+1]*(2./n_); u,v=I.wcs.all_world2pix(p[0]-gx/3600/cd,p[1]+gy/3600,0); st.insert(0,("HST ref",ndi.map_coordinates(np.nan_to_num(I.d),[v,u],order=1)))
for a in ax: a.axis("off")
for a,(t,s) in zip(ax,st): lo,hi=np.percentile(s,[5,99.5]); a.imshow(np.arcsinh((s-lo)/(hi-lo)*3),origin="lower",cmap="gray",extent=[2,-2,-2,2],vmin=0,vmax=1.9); a.plot([0,0],[.25,.6],"r",lw=1); a.plot([.25,.6],[0,0],"r",lw=1); a.set_title(t,fontsize=9)
plt.tight_layout(); plt.savefig(f"jw_{nm}.png",dpi=70)
