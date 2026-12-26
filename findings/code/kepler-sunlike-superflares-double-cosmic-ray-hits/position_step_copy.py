"""Emulation of the published localisation code LOSE v1.0.2 by the authors of Vasilyev et al. (2024), doi:10.5281/zenodo.13951309, CC BY 4.0: same image, same likelihood, same priors, but a grid instead of MCMC.
Position coordinates here: stamp pixels, pixel centres at integers. In LOSE the PRF coordinate is this + 0.5, and 0.5 is subtracted at the end."""
import numpy as np
from numba import njit
from star_image_model import evalprf

def quiet_lose(t, fl, kf, wl=33, nb=2, na=4):
    n=len(t)
    i0=np.linspace(kf-wl,kf-nb,wl-1,dtype=int); i1=np.linspace(kf+na,kf+wl,wl-3,dtype=int)
    idx=np.concatenate([i0,i1]); idx=idx[(idx>=0)&(idx<n)]
    good=np.isfinite(t[idx])&np.isfinite(fl[idx]).any((1,2)); idx=idx[good]
    tt=t-t[kf]
    ny,nx=fl.shape[1:]; Y=fl[idx].reshape(len(idx),-1); ok=np.isfinite(Y).all(0)
    A=np.stack([np.ones(len(idx)),tt[idx],tt[idx]**2,tt[idx]**3],1)
    C=np.linalg.lstsq(A,Y[:,ok],rcond=None)[0]
    q=np.full(ny*nx,np.nan); q[ok]=C[0]
    D=fl[kf]-q.reshape(ny,nx)
    return D

@njit(cache=True)
def fitfb(P, d, ok, fmax, bm, bs, f, b):
    """maximise sum(d ln lam - lam) - (b-bm)^2/2bs^2 over f,b"""
    ny,nx=d.shape
    def val(f,b):
        s=-0.5*(b-bm)**2/bs**2
        for i in range(ny):
            for j in range(nx):
                if ok[i,j]:
                    l=f*P[i,j]+b
                    if l<=0: return -1e30
                    s+=d[i,j]*np.log(l)-l
        return s
    v=val(f,b)
    for it in range(40):
        gf=0.0; gb=-(b-bm)/bs**2; hff=0.0; hbb=1/bs**2; hfb=0.0
        for i in range(ny):
            for j in range(nx):
                if ok[i,j]:
                    p=P[i,j]; l=f*p+b; r=d[i,j]/l
                    gf+=p*(r-1); gb+=r-1; q=r/l; hff+=q*p*p; hbb+=q; hfb+=q*p
        det=hff*hbb-hfb*hfb
        if det<=1e-300: break
        df=(hbb*gf-hfb*gb)/det; db=(hff*gb-hfb*gf)/det
        st=1.0; moved=False
        for k in range(30):
            nf=f+st*df; nb=b+st*db
            if nf>1e-6 and nf<fmax and nb>1e-6:
                w=val(nf,nb)
                if w>v+1e-10: moved=True; break
            st*=0.5
        if not moved: break
        dv=w-v; f=nf; b=nb; v=w
        if dv<1e-6: break
    gg=hff*hbb-hfb*hfb
    return v,f,b,(gg if gg>0 else 1e-30)

@njit(cache=True)
def post(PP, s1, s2, d, ok, xs, ys, x0, prior_col, fmax, bm, bs, f0, b0):
    ny,nx=d.shape
    L=np.full((len(ys),len(xs)),-1e30)
    for a in range(len(ys)):
        f=f0; b=b0
        for c in range(len(xs)):
            P=evalprf(PP,s1,s2,nx,ny,xs[c],ys[a])
            v,f,b,g=fitfb(P,d,ok,fmax,bm,bs,max(f,1e-3),max(b,1e-3))
            L[a,c]=v-0.5*np.log(g)
            if prior_col: L[a,c]-=0.5*(xs[c]+0.5-x0)**2/0.25   # LOSE: centre x0 in WCS pixels, chain in PRF coordinates (+0.5)
    return L

def ellipse(PP,s1,s2,D,x0,y0,prior_col=True,n=45):
    """returns mean, covariance of the flare position for one image; x0,y0 = target position (WCS stamp pixels)"""
    ok=np.isfinite(D); d=np.where(ok,D+abs(np.nanmin(D)),0.0); ny,nx=D.shape
    bm=d[ok].mean(); bs=max(d[ok].std(),1e-6); fmax=2*d[ok].sum()
    lo_x,hi_x,lo_y,hi_y=-0.5,nx-0.5,-0.5,ny-0.5
    for it in range(3):
        xs=np.linspace(lo_x,hi_x,n); ys=np.linspace(lo_y,hi_y,n)
        L=post(PP,s1,s2,d,ok,xs,ys,x0,prior_col,fmax,bm,bs,max(D[ok].sum(),1.0),bm)
        p=np.exp(L-L.max()); p/=p.sum()
        X,Y=np.meshgrid(xs,ys); mx=(p*X).sum(); my=(p*Y).sum()
        vx=(p*(X-mx)**2).sum(); vy=(p*(Y-my)**2).sum(); vxy=(p*(X-mx)*(Y-my)).sum()
        sx=max(np.sqrt(vx),(xs[1]-xs[0])/3); sy=max(np.sqrt(vy),(ys[1]-ys[0])/3)
        nl=(max(-0.5,mx-5*sx),min(nx-0.5,mx+5*sx),max(-0.5,my-5*sy),min(ny-0.5,my+5*sy))
        if it<2 and (nl[1]-nl[0]<0.7*(hi_x-lo_x) or nl[3]-nl[2]<0.7*(hi_y-lo_y)): lo_x,hi_x,lo_y,hi_y=nl
        else: break
    return mx,my,vx,vy,vxy

def mahal(e,x,y):
    mx,my,vx,vy,vxy=e; det=vx*vy-vxy**2; dx=x-mx; dy=y-my
    return (vy*dx*dx-2*vxy*dx*dy+vx*dy*dy)/max(det,1e-12)
