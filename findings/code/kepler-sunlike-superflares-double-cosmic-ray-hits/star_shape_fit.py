"""Does the extra light of an event look like the star itself?  Works on raw pixels (Kepler's own cosmic-ray cleaning undone).
For every event the same star gets fake flares (its own image, same brightness, same two readings long) planted at other times of the
same quarter, on real pixels with real noise and real stray hits; the event is then judged against those."""
import sys; sys.path.insert(0,'.')
import numpy as np
import star_image_model as loc
from star_image_model import evalprf, chi2lin, refine, prf_at, quiet, world2pix, NS, PRE
from event_classes import quietmask, flat, single

FS=0.08   # the star's image is known to about 8% per pixel (measured on planted and on sure flares)
def twofit(PT, D2, W):
    c=0.0; am=[]
    for j in range(2):
        a,s,_=chi2lin(PT,D2[j],W)
        if s>0 and FS>0:
            w2=np.where(W>0,1/(1/np.where(W>0,W,1)+(FS*s*PT)**2),0.); a,s,_=chi2lin(PT,D2[j],w2); b_,_b=flat(D2[j],w2)
        else: b_,_b=flat(D2[j],W)
        c+=a if s>0 else b_; am.append(s)
    return c,am
def onepix(D2,W):
    c=0.0
    for j in range(2):
        b_,_=flat(D2[j],W); c+=min(single(D2[j],W)[0],b_)
    return c

def setup(h, mask, fl, npts):
    ok,use=quietmask(h,fl,npts)
    if use.sum()<20 or use[:PRE].sum()<7 or use[PRE:].sum()<7: return None
    Q=np.nanmedian(fl[use],0); ny,nx=Q.shape
    t=np.where(np.isfinite(h['time']),h['time'],0.); p1=np.nan_to_num(h['p1']).astype(float); p2=np.nan_to_num(h['p2']).astype(float)
    return ok,use,Q,t,p1,p2

def diff(fl, raw, ok, use, t, p1, p2, kp):
    at=np.array([kp,kp+1]); u=use.copy(); u[max(kp-1,0):kp+3]=False
    pred,S=quiet(t,fl,p1,p2,u,at)
    D2=raw[at]-pred; g=np.isfinite(D2).all(0)&np.isfinite(S)&(S>0.05)
    W=np.where(g,1/np.where(g,S,1)**2,0.)
    return np.where(g,D2,0.),W,g

def run(h, mask, fl, cr, pair, npts, star, ninj=12, rng=None, extra=None):
    """extra: (2,ny,nx) raw light to add at the event cadences (placebo)."""
    fl=fl.astype(float); raw=fl+np.nan_to_num(cr); kp=int(pair-h['cad0']+PRE)
    s=setup(h,mask,fl,npts)
    if s is None or kp+1>=NS: return None
    ok,use,Q,t,p1,p2=s
    if not(ok[kp] and ok[kp+1]): return None
    if extra is not None: raw=raw.copy(); raw[kp:kp+2]+=extra
    ny,nx=Q.shape; ap=(mask&2)>0
    P,s1,s2=prf_at(int(h['channel']),h['col0']+nx/2,h['row0']+ny/2)
    gx,gy,Mt=world2pix(h,star[0],star[1]); gx,gy=float(gx[0]),float(gy[0]); Q0=np.nan_to_num(Q)
    WQ=np.where(np.isfinite(Q),1/np.maximum(Q0,20.),0); _,qx,qy,_,_,_=refine(P,s1,s2,Q0,WQ,gx,gy)
    if np.hypot(qx-gx,qy-gy)>0.75: qx,qy=gx,gy
    PT=evalprf(P,s1,s2,nx,ny,qx,qy)
    T=np.clip(Q0-np.percentile(Q[np.isfinite(Q)],10),0,None); T=T/T[ap].sum()
    D2,W,g=diff(fl,raw,ok,use,t,p1,p2,kp)
    if g.sum()<8 or (g&ap).sum()<1: return None
    amp=[float(D2[j][ap&g].sum()) for j in range(2)]
    cP,aP=twofit(PT,D2,W); cO,aO=twofit(T,D2,W); c1=onepix(D2,W)
    o=dict(cP=cP,cO=cO,c1=c1,aP0=aP[0],aP1=aP[1],amp0=amp[0],amp1=amp[1],ndof=2*int(g.sum())-4,npix=int(g.sum()),nap=int(ap.sum()),qx=qx,qy=qy,
           snr0=float(amp[0]/np.sqrt((1/np.where(W>0,W,np.inf))[ap].sum()+1e-9)),snr1=float(amp[1]/np.sqrt((1/np.where(W>0,W,np.inf))[ap].sum()+1e-9)))
    # planted flares: same star, same brightness, other times
    c=[k for k in range(6,NS-2) if ok[k] and ok[k+1] and use[k] and use[k+1] and not (kp-4<=k<=kp+max(npts,2)+4)]
    rng=rng or np.random.default_rng(int(h['kic'])%100000+int(pair)); rng.shuffle(c); I=[]
    A=np.maximum(np.array(amp),1.0)[:,None,None]*T
    for k in c[:ninj]:
        r2=raw.copy(); r2[k:k+2]+=A
        d2,w2,g2=diff(fl,r2,ok,use,t,p1,p2,k)
        if g2.sum()<8: continue
        cp,_=twofit(PT,d2,w2); co,_=twofit(T,d2,w2); I.append((cp,co,onepix(d2,w2)))
    o['inj']=[float(x) for q in I for x in q]; o['ninj']=len(I)
    return o
