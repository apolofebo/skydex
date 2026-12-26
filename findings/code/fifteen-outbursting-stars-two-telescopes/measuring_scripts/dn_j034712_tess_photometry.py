# pixel model from QUIET frames only (constant + drift x + drift y + background + time, per orbit), then PSF fit; centres tied to Gaia stars
import sys
import numpy as np,csv; from dn_j034712_tess_tools import *; from scipy.optimize import minimize,nnls
OUTB={1:[(1344.7,1349.2)],39:[(2380.5,2388.2)],95:[(3884.3,3892.3)]}
G=[(float(r["ra"]),float(r["dec"]),float(r["phot_rp_mean_mag"] or r["phot_g_mean_mag"])) for r in csv.DictReader(open(W+"code/gaia.csv"))]
def clean(s,obs=None):
    t,tc,f,w,hd=load(s); n=f.shape[1]; bg=np.median(f.reshape(len(f),-1),1); x0,y0=map(float,w.all_world2pix(RA,DE,0))
    o=np.zeros(len(t),bool)
    for a,b in (obs if obs is not None else OUTB.get(s,[])): o|=(t>a)&(t<b)
    good=bg<np.median(bg)+4*1.4826*np.median(abs(bg-np.median(bg)))+15
    gaps=np.where(np.diff(t)>0.5)[0]; seg=np.zeros(len(t),int)
    for g in gaps: seg[g+1:]+=1
    R=np.full(f.shape,np.nan); refs=[]
    yy,xx=np.mgrid[:n,:n]; far=(np.hypot(xx-x0,yy-y0)>3.2).ravel()
    for k in range(seg.max()+1):
        i=np.where(seg==k)[0]; q=i[good[i]&~o[i]]
        if len(q)<50: continue
        ref=np.median(f[q],0); gy,gx=np.gradient(ref)
        A=np.c_[gx.ravel(),gy.ravel(),np.ones(n*n),(xx-x0).ravel(),(yy-y0).ravel(),ref.ravel()][far]
        X,*_=np.linalg.lstsq(A,(f[i]-ref).reshape(len(i),-1)[:,far].T,rcond=None); dx,dy=X[0],X[1]
        tt=(t[i]-t[q].mean())/10; B=np.c_[np.ones(len(i)),dx,dy,X[2]/50,X[3],X[4],tt]; qi=np.isin(i,q)
        C,*_=np.linalg.lstsq(B[qi],f[q].reshape(len(q),-1),rcond=None)
        res=f[q].reshape(len(q),-1)-B[qi] @ C; keep=np.abs(res)<5*1.4826*np.median(np.abs(res),0)+1e-6; kk=keep.mean(1)>0.95
        C,*_=np.linalg.lstsq(B[qi][kk],f[q].reshape(len(q),-1)[kk],rcond=None)
        R[i]=(f[i].reshape(len(i),-1)-B @ C).reshape(-1,n,n); refs.append((k,ref,len(q)))
    return dict(t=bary(t,tc),traw=t,R=R,good=good,o=o,seg=seg,x0=x0,y0=y0,refs=refs,w=w,bg=bg,n=n)
def phot(c,dx=0,dy=0,sg=0.85,rad=2.6):
    n=c["n"]; P=psf(c["x0"]+dx,c["y0"]+dy,sg,n); yy,xx=np.mgrid[:n,:n]; m=(np.hypot(xx-c["x0"]-dx,yy-c["y0"]-dy)<rad).ravel()
    A=np.c_[P.ravel(),np.ones(n*n)][m]; ok=np.isfinite(c["R"][:,0,0]); y=np.full(len(c["t"]),np.nan)
    y[ok]=np.linalg.lstsq(A,c["R"][ok].reshape(ok.sum(),-1)[:,m].T,rcond=None)[0][0]; return y
def tie(ref,w,n):
    # shift between WCS and Gaia: reference image = sum of PSFs at the Gaia places + one shift + flat sky
    ra=np.array([g[0] for g in G]); de=np.array([g[1] for g in G]); m=np.array([g[2] for g in G]); x,y=w.all_world2pix(ra,de,0); k=(x>-2)&(x<n+1)&(y>-2)&(y<n+1)&(m<19); x,y,m=x[k],y[k],m[k]
    def f(p,full=False):
        A=np.c_[np.array([psf(a+p[0],b+p[1],abs(p[2]),n).ravel() for a,b in zip(x,y)]).T,np.ones(n*n)]; W_=1/np.sqrt(np.abs(ref.ravel())+0.03*np.abs(ref.ravel()-np.median(ref))**1.0*10+20); X,r=nnls(A*W_[:,None],ref.ravel()*W_); return r**2
    best=min((minimize(f,(a,b,0.85),method="Nelder-Mead",options=dict(xatol=1e-3)) for a in (-.1,.1) for b in (-.1,.1)),key=lambda o:o.fun); return best.x,len(x)
if __name__=="__main__":
    ON={1:(1345.4,1347.2),39:(2381.2,2385.6),95:(3885.2,3888.8)}
    OFF={"tgt":(0,0),"e1":(3,0),"e2":(-3,0),"e3":(0,3),"e4":(0,-3),"e5":(-2.5,-2.5),"e6":(2.5,-2.5)}
    for s in (1,12,13,27,28,39,65,66,67,68,93,94,95):
        c=clean(s); L={k:phot(c,*v) for k,v in OFF.items()}
        np.savez(W+f"out/lc2_{s:04d}.npz",t=c["t"],good=c["good"],o=c["o"],seg=c["seg"],bg=c["bg"],**L)
        q=c["good"]&~c["o"]; b=np.floor(c["t"]/.25); Y=np.array([np.nanmean(L["tgt"][q&(b==k)]) for k in np.unique(b[q]) if (q&(b==k)).sum()>3]); print("S%d quiet 6 h bins sd %.2f, highest %.2f lowest %.2f n=%d (%.1f d)"%(s,np.nanstd(Y),np.nanmax(Y),np.nanmin(Y),len(Y),len(Y)/4),flush=True)
        if s in ON:
            t=c["t"]; a=(t>ON[s][0])&(t<ON[s][1])&c["good"]&np.isfinite(L["tgt"]); im=np.median(c["R"][a],0); n=c["n"]; yy,xx=np.mgrid[:n,:n]
            def cen(im,sg=0.85,rad=2.6):
                m=(np.hypot(xx-c["x0"],yy-c["y0"])<rad).ravel()
                def fn(p):
                    A=np.c_[psf(p[0],p[1],sg,n).ravel(),np.ones(n*n)][m]; X=np.linalg.lstsq(A,im.ravel()[m],rcond=None)[0]; return ((im.ravel()[m]-A @ X)**2).sum()
                return minimize(fn,(c["x0"],c["y0"]),method="Nelder-Mead",options=dict(xatol=1e-3)).x
            p=cen(im); sh=[tie(rf,c["w"],n) for k,rf,_ in c["refs"]]; ks=int(np.median(c["seg"][a])); k=[r[0] for r in c["refs"]].index(ks); d=sh[k][0]
            bl=np.unique(np.floor(t[a]*2)); rng=np.random.default_rng(2); idx=np.where(a)[0]; hb=np.floor(t[idx]*4); ub=np.unique(hb)
            B=np.array([cen(np.median(c["R"][np.concatenate([idx[hb==h] for h in rng.choice(ub,len(ub))])],0)) for _ in range(40)])
            for lab,q0 in (("WCS",p),("Gaia-tied",p-d[:2])):
                ra,de=c["w"].all_pix2world(*q0,0); print("   S%d %s centre %.5f %.5f  from counterpart E %.2f N %.2f arcsec, bootstrap err %.2f %.2f arcsec"%(s,lab,ra,de,(ra-RA)*np.cos(np.radians(DE))*3600,(de-DE)*3600,*(21*B.std(0))))
            print("   tie shifts px per orbit:",[np.round(x[0],3).tolist() for x in sh],"stars",sh[0][1])
            np.save(W+f"out/d2_{s:04d}.npy",im)
