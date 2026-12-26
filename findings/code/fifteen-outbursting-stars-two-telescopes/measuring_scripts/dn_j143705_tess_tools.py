# own TESS reduction: Gaia stars -> image offset, star width, zero point; difference light curve at the ATLAS place; star shape and position in every part of the event; other sectors; empty control places
import numpy as np,csv,glob,sys,warnings; warnings.filterwarnings("ignore")
from astropy.io import fits
from astropy.wcs import WCS
from scipy.special import erf
from scipy.optimize import least_squares
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
TR,TD=219.27222,-41.99580; Fl=lambda s: float(s) if s not in("",None) else np.nan
G=list(csv.DictReader(open("gaia_ref.csv"))); ra0,de0,gm,col,pr,pd=[np.array([Fl(g[k]) for g in G]) for k in ("ra","dec","phot_g_mean_mag","bp_rp","pmra","pmdec")]
c_=np.where(np.isfinite(col),col,1.0); Tm=gm-0.00522555*c_**3+0.0891337*c_**2-0.633923*c_+0.0324473
def g1(n,c,s): u=np.arange(n)[:,None]; return .5*(erf((u+.5-c)/s/2**.5)-erf((u-.5-c)/s/2**.5))
def psfs(ny,nx,x,y,p):  # two round Gaussians, pixel integrated -> (nstar, ny,nx)
    s1,s2,f=p; o=0
    for s,w in((s1,1-f),(s2,f)): o=o+w*np.einsum("ik,jk->kij",g1(ny,y,s),g1(nx,x,s))
    return o
def load(p,yr,binmin=None):
    z=np.load(p); t,f,q=z["t"],z["f"].astype(float),z["q"]; ok=np.isfinite(t)&(t>0)&((q&175)==0)&np.isfinite(f).all((1,2))&(np.abs(f).sum((1,2))>0); t,f=t[ok],f[ok]
    if binmin:
        k=np.floor((t-t[0])*1440/binmin).astype(int); u,v=np.unique(k,return_inverse=True); t=np.array([t[v==i].mean() for i in range(len(u))]); f=np.array([np.median(f[v==i],0) for i in range(len(u))])
    w=WCS(fits.Header.fromstring(str(z["hdr"]))); d=yr-2016; ra=ra0+np.nan_to_num(pr)*d/3.6e6/np.cos(np.radians(de0)); de=de0+np.nan_to_num(pd)*d/3.6e6; x,y=w.all_world2pix(ra,de,0); tx,ty=map(float,w.all_world2pix(TR,TD,0)); return t,f,w,x,y,tx,ty
def reduce(p,yr,name,tpk=None,binmin=None):
    t,F,w,x,y,tx,ty=load(p,yr,binmin); n,ny,nx=F.shape; Y,X=np.mgrid[:ny,:nx].astype(float)
    b=np.quantile(F.reshape(n,-1),.15,axis=1); e=b-np.quantile(b,.05); q=(e<np.quantile(e,.4)); 
    if tpk: q&=((t<tpk-1.5)|(t>tpk+8))
    ref=np.median(F[q],0); In=(x>-3)&(x<nx+2)&(y>-3)&(y<ny+2)&np.isfinite(Tm)&(Tm<20.5); xs,ys,ts=x[In],y[In],Tm[In]
    # model of the quiet image: all Gaia stars, one offset, one width, one zero point, sloping background
    def mod(p): P=psfs(ny,nx,xs+p[0],ys+p[1],(p[2],p[3],p[4])); return np.einsum("k,kij->ij",10**(-.4*(ts-20.44)),P)
    mk=(X>1)&(X<nx-2)&(Y>1)&(Y<ny-2)
    def res(p):
        M=mod(p)[mk]; A=np.c_[M,np.ones(mk.sum()),X[mk]-nx/2,Y[mk]-ny/2]; W=1/np.sqrt(9+.0025*(ref[mk]-np.median(ref))**2); s,*_=np.linalg.lstsq(A*W[:,None],ref[mk]*W,rcond=None); res.s=s; return np.arctan((A @ s-ref[mk])*W/3)*3
    r=least_squares(res,[0,0,.75,1.6,.15],bounds=([-1.5,-1.5,.45,1.0,0],[1.5,1.5,1.1,3,.6])); pp=r.x; res(pp); fac=res.s[0]; zp=20.44+2.5*np.log10(fac)
    C=np.linalg.pinv(r.jac.T @ r.jac)*2*r.cost/len(r.fun); ox,oy=pp[0],pp[1]; print(f"{name}: n {n} offset {ox:.3f} {oy:.3f} +- {C[0,0]**.5:.3f} {C[1,1]**.5:.3f} px, width {pp[2]:.2f} {pp[3]:.2f} {pp[4]:.2f}, flux zero T {zp:.3f}",flush=True)
    ps=(pp[2],pp[3],pp[4]); D=F-ref; gy,gx=np.gradient(ref); far=(np.hypot(X-tx-ox,Y-ty-oy)>2.5)
    # frame by frame: background plane + image shift from the whole stamp without the target, then the star at the place
    A=np.stack([v[far] for v in (np.ones((ny,nx)),X-nx/2,Y-ny/2,(X-nx/2)**2,(Y-ny/2)**2,(X-nx/2)*(Y-ny/2),gx,gy)],1); keep=abs(D[q][:,far]).max(0)<np.quantile(abs(D[q][:,far]).max(0),.93); full=np.stack([np.ones((ny,nx)),X-nx/2,Y-ny/2,(X-nx/2)**2,(Y-ny/2)**2,(X-nx/2)*(Y-ny/2),gx,gy],-1)
    S,*_=np.linalg.lstsq(A[keep],D[:,far][:,keep].T,rcond=None); Rz=D-np.einsum("ijk,kn->nij",full,S)
    Rz-=np.median(Rz[q],0)
    def amp(x0,y0,R=3.2,free=False):
        m=np.hypot(X-x0,Y-y0)<R; P=psfs(ny,nx,np.array([x0]),np.array([y0]),ps)[0]; B=np.stack([P[m],np.ones(m.sum()),gx[m],gy[m]],1); s,*_=np.linalg.lstsq(B,Rz[:,m].T,rcond=None); a=s[0]; return a-np.median(a[q])
    a=amp(tx+ox,ty+oy); rng=np.random.default_rng(1); ctrl=[]
    while len(ctrl)<8:
        cx,cy=rng.uniform(4,nx-5),rng.uniform(4,ny-5)
        if np.hypot(cx-tx,cy-ty)<4.5 or ref[int(cy+.5),int(cx+.5)]>ref[int(ty+oy+.5),int(tx+ox+.5)]*1.15+5: continue
        ctrl.append((cx,cy))
    ca=np.array([amp(*c) for c in ctrl]); return dict(t=t,a=a,e=e,q=q,ca=ca,Rz=Rz,ref=ref,tx=tx+ox,ty=ty+oy,ps=ps,w=w,ox=ox,oy=oy,zp=zp,X=X,Y=Y,S=S)
if __name__=="__main__":
    d=reduce("cuts/ev_s0011.npz",2019.33,"S11",1603.9); t,a,q,Rz,zp=d["t"],d["a"],d["q"],d["Rz"],d["zp"]; noise=1.4826*np.median(abs(np.diff(a[q])))/2**.5
    print("30-min noise %.2f e/s; controls max of 3h mean:"%noise,[round(np.convolve(c,np.ones(6)/6,"valid")[(d['e']<60)[:len(c)-5]].max(),1) for c in d["ca"]])
    print("time bins (0.25 d): BTJD flux err T sky")
    for u in np.arange(1599.5,1624,.25):
        m=(t>=u)&(t<u+.25)
        if m.sum()>3 and (1602<u<1612 or a[m].mean()>3): f=a[m].mean(); er=noise/m.sum()**.5; print("%.2f %6.2f %.2f  T %s sky %.0f"%(t[m].mean(),f,er,"%.2f+-%.2f"%(zp-2.5*np.log10(f),1.0857*er/f) if f>2*er else "-",np.median(d["e"][m])))
    m=abs(t-1605.996)<.25; f=a[m].mean(); print("at the ATLAS time +-0.25 d: %.2f +- %.2f, T %.2f +- %.2f"%(f,noise/m.sum()**.5,zp-2.5*np.log10(f),1.0857*noise/m.sum()**.5/f))
    # position and shape per part of the event
    sl=[(1603.25,1603.6),(1603.6,1604.1),(1604.1,1604.6),(1604.6,1605.2),(1605.2,1606),(1606,1607),(1607,1608.5)]; fig,ax=plt.subplots(2,7,figsize=(18,5.5)); X,Y=d["X"],d["Y"]; ny,nx=X.shape
    bl=[]; 
    off=(t>1614.5)&(d["e"]<60)
    for k,(u,v) in enumerate(sl):
        m=(t>=u)&(t<v); I=Rz[m].mean(0); n=m.sum(); ix=np.where(off)[0]; B=np.array([Rz[ix[j:j+n]].mean(0) for j in range(0,len(ix)-n,n)]); sg=np.maximum(1.4826*np.median(abs(B-np.median(B,0)),0),.05); sg=np.sqrt(sg**2+(.02*I.max())**2)
        R=(abs(X-d["tx"])<3.2)&(abs(Y-d["ty"])<3.2)
        def rs(p): return ((p[2]*psfs(ny,nx,np.array([p[0]]),np.array([p[1]]),d["ps"])[0]+p[3]-I)/sg)[R]
        r=least_squares(rs,[d["tx"],d["ty"],max(I.max()*3,1),0]); C=np.linalg.pinv(r.jac.T @ r.jac); ra,de=d["w"].all_pix2world(r.x[0]-d["ox"],r.x[1]-d["oy"],0); c2=2*r.cost; dof=R.sum()-4
        one=[]; yy,xx=np.where(R)
        for a_,b_ in zip(yy,xx): z=np.zeros((ny,nx)); z[a_,b_]=1; A=np.c_[(z/sg)[R],(1/sg)[R]]; s,*_=np.linalg.lstsq(A,(I/sg)[R],rcond=None); one.append((((I/sg)[R]-A @ s)**2).sum())
        none=(((I-np.average(I[R],weights=1/sg[R]**2))/sg)[R]**2).sum(); dE=(ra-TR)*np.cos(np.radians(TD))*3600; dN=(de-TD)*3600
        print("part %.2f-%.2f: flux %.2f, chi2 star %.0f/%d, one pixel %.0f, nothing %.0f; place %.5f %.5f, from ATLAS E %.1f N %.1f +- %.1f %.1f arcsec"%(u,v,r.x[2],c2,dof,min(one),none,ra,de,dE,dN,21*C[0,0]**.5,21*C[1,1]**.5))
        ax[0,k].imshow(I,origin="lower",cmap="RdBu_r",vmin=-4,vmax=4); ax[0,k].plot(d["tx"],d["ty"],"x",c="lime"); ax[0,k].set_title("%.2f-%.2f"%(u,v),fontsize=9)
    for a_ in ax[1]: a_.remove()
    g=fig.add_axes([.04,.06,.94,.42]); g.plot(t,a,"k.",ms=3); g.plot(t,d["ca"].T-15,".",ms=1); g.set_ylim(-25,20); g2=g.twinx(); g2.plot(t,d["e"],"g",lw=.6); g2.set_ylim(0,3000); fig.savefig("fig/tess_s11.png",dpi=70)
    np.savez("out/s11.npz",**{k:d[k] for k in("t","a","e","q","ca","ref","Rz","S")},zp=zp)
    fig,ax=plt.subplots(4,1,figsize=(16,12))
    for A,(s,yr) in zip(ax,((38,2021.35),(65,2023.4),(102,2026.25),(103,2026.33))):
        try: o=reduce(f"cuts/sk_s{s:04d}.npz",yr,f"S{s}",None,30)
        except Exception as ex: print(s,"failed",repr(ex)); continue
        t,a,e=o["t"],o["a"],o["e"]; ok=e<100; nz=1.4826*np.median(abs(np.diff(a[ok])))/2**.5; k=12; 
        sm=np.array([np.median(a[(abs(t-u)<.25)&ok]) if ((abs(t-u)<.25)&ok).sum()>6 else np.nan for u in t]); i=np.nanargmax(sm); cs=[]
        for c in o["ca"]: z=np.array([np.median(c[(abs(t-u)<.25)&ok]) if ((abs(t-u)<.25)&ok).sum()>6 else np.nan for u in t[::6]]); cs.append((np.nanmax(z),np.nanmin(z)))
        print(f"S{s}: BTJD {t[0]:.1f}-{t[-1]:.1f}, good time {ok.sum()/48:.1f} d, noise {nz:.2f}, highest 0.5-d median {sm[i]:.1f} at {t[i]:.2f}, lowest {np.nanmin(sm):.1f}; controls high {[round(v[0],1) for v in cs]}")
        A.plot(t[ok],a[ok],"k.",ms=2); A.plot(t[~ok],a[~ok],".",c="#ccc",ms=2); [A.plot(t[ok],c[ok]-20-10*j,".",ms=1) for j,c in enumerate(o["ca"][:3])]; A.set_ylim(-50,25); A.axhline(12,c="r",lw=.5); A.set_title(f"S{s}"); np.savez(f"out/s{s:04d}.npz",t=t,a=a,e=e,ca=o["ca"])
    fig.tight_layout(); fig.savefig("fig/tess_other.png",dpi=60)
