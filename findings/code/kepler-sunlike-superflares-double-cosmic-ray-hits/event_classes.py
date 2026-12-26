"""Classify the extra light of each event: star-like on the star, star-like elsewhere, single-pixel hit, or diffuse glow.
Also repeats the decision of the authors' published code (lose_emul)."""
import sys; sys.path.insert(0,'.')
import numpy as np
from numba import njit
import star_image_model as loc
from star_image_model import evalprf, chi2lin, gridfit, refine, prf_at, quiet, world2pix, NS, PRE
import position_step_copy as le

@njit(cache=True)
def single(D, W):
    """best single lit pixel + flat background; returns chi2, i, j, amp"""
    ny,nx=D.shape
    sw=0.0; sd=0.0; sdd=0.0
    for i in range(ny):
        for j in range(nx):
            w=W[i,j]; sw+=w; sd+=w*D[i,j]; sdd+=w*D[i,j]**2
    best=1e30; bi=bj=-1; ba=0.0
    for i in range(ny):
        for j in range(nx):
            w=W[i,j]
            if w<=0: continue
            sw2=sw-w; sd2=sd-w*D[i,j]; s2=sdd-w*D[i,j]**2
            if sw2<=0: continue
            b=sd2/sw2; c=s2-b*sd2; a=D[i,j]-b
            if a>0 and c<best: best=c; bi=i; bj=j; ba=a
    return best,bi,bj,ba

def flat(D,W):
    b=(W*D).sum()/W.sum(); return float((W*(D-b)**2).sum()), float(b)

def quietmask(h, fl, npts):
    k0=PRE
    ok=np.isfinite(h['time'])&(h['q']>=0)&((h['q']&1130799)==0)&np.isfinite(h['p1'])&np.isfinite(h['p2'])&np.isfinite(fl).any((1,2))
    use=ok.copy(); use[k0-2:k0+max(npts,2)+4]=False; use[:k0-29]=False; use[k0+max(npts,2)+31:]=False
    return ok,use

def classify(h, mask, fl, er, cr, pair, npts, sign=1, star=None, neigh=None, inject=None, emul=True):
    """inject: None or function(Q)-> (2,ny,nx) extra light added at two quiet cadences instead of the real event"""
    k0=PRE; kp=int(pair-h['cad0']+PRE); fl=fl.astype(float)
    ok,use=quietmask(h,fl,npts)
    if use.sum()<20 or use[:k0].sum()<7 or use[k0:].sum()<7: return None
    if inject is not None:
        # quiet pair of cadences well before the event
        c=[k for k in range(12,k0-6) if ok[k] and ok[k+1] and use[k] and use[k+1]]
        if not c: return None
        kp=c[len(c)//2]; use=use.copy(); use[kp-1:kp+3]=False
        fl=fl.copy()
    if kp+1>=NS or not (ok[kp] and ok[kp+1]): return None
    Q=np.nanmedian(fl[use],0)
    if inject is not None:
        fl[kp:kp+2]+=inject(Q,mask)
    at=np.array([kp,kp+1]); t=np.where(np.isfinite(h['time']),h['time'],0.)
    p1=np.nan_to_num(h['p1']).astype(float); p2=np.nan_to_num(h['p2']).astype(float)
    pred,S=quiet(t,fl,p1,p2,use,at)
    D2=sign*(fl[at]-pred); g=np.isfinite(D2).all(0)&np.isfinite(S)&(S>0.05)
    if g.sum()<8: return None
    W=np.where(g,1/np.where(g,S,1)**2,0.); D2=np.where(g,D2,0.)
    ny,nx=g.shape
    P,s1,s2=prf_at(int(h['channel']),h['col0']+nx/2,h['row0']+ny/2)
    gx,gy,Mt=world2pix(h,star[0],star[1]); gx,gy=float(gx[0]),float(gy[0])
    WQ=np.where(np.isfinite(Q),1/np.maximum(np.nan_to_num(Q),20.),0); Q0=np.nan_to_num(Q)
    _,qx,qy,_,_,_=refine(P,s1,s2,Q0,WQ,gx,gy)
    if np.hypot(qx-gx,qy-gy)>0.75: qx,qy=gx,gy      # blended star: keep the catalogue position
    ap=(mask&2)>0
    o=dict(id=int(h['id']),kic=int(h['kic']),quarter=int(h['quarter']),channel=int(h['channel']),nx=nx,ny=ny,npix=int(g.sum()),nap=int(ap.sum()),gx=gx,gy=gy,qx=qx,qy=qy,qmask=int(h['q'][kp]|h['q'][kp+1]))
    PT=evalprf(P,s1,s2,nx,ny,qx,qy)
    cT=cC=cB=0.0
    for j in range(2):
        a,am,_=chi2lin(PT,D2[j],W); b_,_b=flat(D2[j],W); c_,i_,j_,ac=single(D2[j],W)
        cT+=a if am>0 else b_; cB+=b_; cC+=min(c_,b_)
        o[f'aT{j}']=am; o[f'cT{j}']=a; o[f'cB{j}']=b_; o[f'cC{j}']=c_; o[f'pi{j}']=i_; o[f'pj{j}']=j_; o[f'aC{j}']=ac; o[f'bg{j}']=_b
    Ds=D2.sum(0); Ws=W/2
    c0,x0,y0=gridfit(P,s1,s2,Ds,Ws,-0.5,nx-0.5,-0.5,ny-0.5,0.25)
    cs,x,y,cxx,cyy,cxy=refine(P,s1,s2,Ds,Ws,x0,y0)
    PF=evalprf(P,s1,s2,nx,ny,x,y); cF=0.0
    for j in range(2):
        a,am,_=chi2lin(PF,D2[j],W); b_,_b=flat(D2[j],W); cF+=a if am>0 else b_
    cTs,aTs,_=chi2lin(PT,Ds,Ws); cBs,_=flat(Ds,Ws); cCs,is_,js_,_=single(Ds,Ws)
    e=Mt@np.array([x-qx,y-qy]); det=cxx*cyy-cxy**2
    o.update(cT=cT,cC=cC,cB=cB,cF=cF,ndof=2*int(g.sum())-4,x=x,y=y,cxx=cxx,cyy=cyy,cxy=cxy,dE=float(e[0]),dN=float(e[1]),cTs=cTs,cFs=cs,cBs=cBs,cCs=cCs,aTs=aTs,
             frac_ap=float(np.where(ap,PT,0).sum()),pmax=float(PT.max()),inap0=bool(ap[o['pi0'],o['pj0']]),inap1=bool(ap[o['pi1'],o['pj1']]),
             qflux=float(np.nansum(np.where(ap,Q,0))))
    o['cr0']=float(np.nansum(np.where(ap,cr[kp],0))); o['cr1']=float(np.nansum(np.where(ap,cr[kp+1],0))); 
    o['crp0']=float(np.nan_to_num(cr[kp][o['pi0'],o['pj0']])); o['crp1']=float(np.nan_to_num(cr[kp+1][o['pi1'],o['pj1']]))
    # neighbours in Gaia DR4: chi2 of star-like light at each
    if neigh is not None and len(neigh):
        nxp,nyp,_=world2pix(h,neigh[:,0],neigh[:,1]); nxp=nxp+(qx-gx); nyp=nyp+(qy-gy)
        best=1e30; bi=-1
        for i,(a,b) in enumerate(zip(nxp,nyp)):
            if a<-1 or b<-1 or a>nx or b>ny: continue
            c,am,_=chi2lin(evalprf(P,s1,s2,nx,ny,float(a),float(b)),Ds,Ws)
            if am>0 and c<best: best=c; bi=i
        o['cNs']=best; o['nbest']=bi
    if emul:
        try:
            E=[]
            for j in range(2):
                D=sign*le.quiet_lose(t,fl,kp+j) if sign>0 else -le.quiet_lose(t,fl,kp+j)
                E.append(le.ellipse(P,s1,s2,D,gx,gy))
            m=[le.mahal(q,gx,gy) for q in E]; o['m0'],o['m1']=m
            for j,q in enumerate(E):                       # semi-axes of the 99.9% ellipse
                tr=(q[2]+q[3])/2; dd=np.sqrt(max(((q[2]-q[3])/2)**2+q[4]**2,0)); o[f'ag{j}']=float(np.sqrt(13.8155)*(np.sqrt(max(tr+dd,0))+np.sqrt(max(tr-dd,0))))
            o['area0']=float(np.pi*13.8155*np.sqrt(max(E[0][2]*E[0][3]-E[0][4]**2,0))); o['area1']=float(np.pi*13.8155*np.sqrt(max(E[1][2]*E[1][3]-E[1][4]**2,0)))
            nin=0
            if neigh is not None and len(neigh):
                nx0,ny0,_=world2pix(h,neigh[:,0],neigh[:,1])
                nin=int(sum((le.mahal(E[0],a,b)<13.8155)&(le.mahal(E[1],a,b)<13.8155) for a,b in zip(nx0,ny0)))
            o['nin']=nin; o['lose_ok']=bool(m[0]<13.8155 and m[1]<13.8155 and nin==0); o['lose_t']=bool(m[0]<13.8155 and m[1]<13.8155)
        except Exception as ex:
            o['m0']=o['m1']=np.nan; o['ag0']=o['ag1']=np.nan; o['nin']=-1; o['lose_ok']=False; o['lose_t']=False
    return o
