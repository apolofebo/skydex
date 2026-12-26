"""Likelihood of a gravity boost for one wide pair, by brute-force integration over Kepler orbits.
Frame: x along the projected separation (A->B), y perpendicular on the sky, z towards the observer.
Velocities are in units of v_c = sqrt(G M / s), with s the projected separation; Gamma = log10 sqrt(G/G_N)."""
import numpy as np, numba as nb
GAM=np.round(np.arange(-1,1.0001,0.02),3)
VC=29.7847   # km/s for 1 Msun at 1 au
K=4.740470463
def orbits(n,rng,alpha=1.0,slope=0.0,emax=0.999,fm=0.021):
    """Unit-GM orbits seen at random time and orientation. dN/dlog a ~ a^slope. Returns ux,uy,uz,z/s and weights."""
    e=rng.random(n)**(1/(1+alpha)); e=np.minimum(e,emax)
    M=rng.random(n)*2*np.pi; E=M+e*np.sin(M)
    for _ in range(60):
        dE=(E-e*np.sin(E)-M)/(1-e*np.cos(E)); E-=np.clip(dE,-1,1)
        if np.abs(dE).max()<1e-10: break
    r=1-e*np.cos(E); q=np.sqrt(1-e*e)
    X=np.cos(E)-e; Y=q*np.sin(E); VX=-np.sin(E)/r; VY=q*np.cos(E)/r   # a=1, GM=1
    w=rng.random(n)*2*np.pi; ci=rng.random(n)*2-1; si=np.sqrt(1-ci*ci); c,s=np.cos(w),np.sin(w)
    x=c*X-s*Y; y=s*X+c*Y; vx=c*VX-s*VY; vy=s*VX+c*VY
    yp=y*ci; z=y*si; vyp=vy*ci; vz=vy*si
    sp=np.hypot(x,yp); f=np.sqrt(sp)                       # v/sqrt(GM/s)
    ux=(vx*x+vyp*yp)/sp*f; uy=(-vx*yp+vyp*x)/sp*f; uz=vz*f
    wt=sp**(-slope)                                        # a = s/sp at fixed s
    wt=wt/wt.mean(); m=10**(0.5*fm*rng.standard_normal(n))
    return (ux*m).astype(np.float32),(uy*m).astype(np.float32),(uz*m).astype(np.float32),(z/sp).astype(np.float32),wt.astype(np.float32)
@nb.njit(parallel=True,fastmath=True,cache=True)
def _like(ux,uy,uz,zs,wt,o,s,mode,scale):
    """o: obs (npair,4) x,y,z(vel units vc), zsep/s ; s: sigmas. mode bits 1 sky,2 los,4 depth"""
    P=o.shape[0]; G=scale.shape[0]; N=ux.shape[0]; out=np.zeros((P,G))
    sky=mode&1; los=mode&2; dep=mode&4
    for p in nb.prange(P*G):
        i=p//G; g=p%G; k=scale[g]; a=0.0
        ox,oy,oz,od=o[i,0],o[i,1],o[i,2],o[i,3]; sx,sy,sz,sd=1/s[i,0],1/s[i,1],1/s[i,2],1/s[i,3]
        nrm=1.0
        if sky: nrm*=sx*sy/6.283185307
        if los: nrm*=sz/2.506628275
        if dep: nrm*=sd/2.506628275
        # the orbit set is symmetric under v->-v and y->-y, z->-z; use both velocity signs and both mirror images
        for j in range(N):
            for m in range(4):
                sg=1.0 if m<2 else -1.0; mr=1.0 if m%2==0 else -1.0
                c=0.0
                if sky:
                    d=(ox-sg*k*ux[j])*sx; c+=d*d
                    if c>36: continue
                    d=(oy-sg*mr*k*uy[j])*sy; c+=d*d
                    if c>36: continue
                if los:
                    d=(oz-sg*k*uz[j])*sz; c+=d*d
                    if c>36: continue
                if dep:
                    d=(od-zs[j])*sd; c+=d*d
                    if c>36: continue
                a+=wt[j]*np.exp(-0.5*c)
        out[i,g]=a*nrm/(4*N)
    return out
def like(orb,o,s,mode=7,gam=GAM):
    return _like(*orb,np.asarray(o,float),np.asarray(s,float),mode,10.0**np.asarray(gam))
def summary(L,gam=GAM,sel=None):
    l=np.log(np.maximum(L,1e-300)); l=l if sel is None else l[sel]; t=l.sum(0); f=np.linspace(gam[0],gam[-1],4001)
    from scipy.interpolate import PchipInterpolator
    q=PchipInterpolator(gam,t)(f); p=np.exp(q-q.max()); c=np.cumsum(p); c/=c[-1]
    lo,md,hi,l2,h2=[f[np.searchsorted(c,x)] for x in (.1587,.5,.8413,.0228,.9772)]
    return dict(med=md,lo=lo,hi=hi,half95=((md-l2)/2,(h2-md)/2),peak=f[np.argmax(q)],dlnL0=float(q.max()-PchipInterpolator(gam,t)(0.0)),n=len(l))
def presort(orb): i=np.argsort(np.abs(orb[0]),kind='stable'); return tuple(u[i] for u in orb)
@nb.njit(parallel=True,fastmath=True,cache=True)
def _fast(ux,uy,uz,wt,ax,o,s,mode,scale):
    """same integral as _like (sky, or sky+los), for orbits sorted by |ux|: only the window that can contribute is visited"""
    P=o.shape[0]; G=scale.shape[0]; N=ux.shape[0]; out=np.zeros((P,G)); los=mode&2; C=25.0
    for p in nb.prange(P*G):
        i=p//G; g=p%G; k=scale[g]; a=0.0; ox=abs(o[i,0]); oy=abs(o[i,1]); oz=o[i,2]; sx,sy,sz=1/s[i,0],1/s[i,1],1/s[i,2]
        j0=np.searchsorted(ax,(ox-5*s[i,0])/k); j1=np.searchsorted(ax,(ox+5*s[i,0])/k); szx=np.sign(o[i,0]) if o[i,0]!=0 else 1.0
        nrm=sx*sy/6.283185307*(sz/2.506628275 if los else 1.0)
        for j in range(j0,j1):
            y=abs(uy[j])*k; d=(oy-y)*sy
            if d*d>C: continue
            z=uz[j]*k*(1.0 if ux[j]*szx>=0 else -1.0); x=ax[j]*k
            # four sign choices: velocity reversal carries uz with ux, mirror flips uy alone
            ex1=np.exp(-.5*((ox-x)*sx)**2); ex2=np.exp(-.5*((ox+x)*sx)**2); ey=np.exp(-.5*d*d)+np.exp(-.5*((oy+y)*sy)**2)
            if los: a+=wt[j]*ey*(ex1*np.exp(-.5*((oz-z)*sz)**2)+ex2*np.exp(-.5*((oz+z)*sz)**2))
            else: a+=wt[j]*ey*(ex1+ex2)
        out[i,g]=a*nrm/(4*N)
    return out
def fast(orb,O,S,mode,scale): q=presort(orb); return _fast(q[0],q[1],q[2],q[4],np.abs(q[0]),O,S,mode,scale)
# Integral for the 36 pairs. Their sky errors are so small that few orbits land on each pair: 1 million orbits is not enough
# (Gamma moves by 0.03 from one random set to the next), 4 million with a 0.03 v_c floor repeats to 0.002.
@nb.njit(parallel=True,fastmath=True,cache=True)
def _window(ux,uy,uz,zs,wt,ax,o,s,dep,scale):
    P=o.shape[0];G=scale.shape[0];N=ux.shape[0];out=np.zeros((P,G))
    for p in nb.prange(P*G):
        i=p//G;g=p%G;k=scale[g];a=0.0;ox=abs(o[i,0]);oy=abs(o[i,1]);oz=o[i,2];sx,sy,sz,sd=1/s[i,0],1/s[i,1],1/s[i,2],1/s[i,3];sg=1.0 if o[i,0]>=0 else -1.0
        j0=np.searchsorted(ax,(ox-5*s[i,0])/k);j1=np.searchsorted(ax,(ox+5*s[i,0])/k)
        for j in range(j0,j1):
            y=abs(uy[j])*k;d=(oy-y)*sy
            if d*d>25: continue
            z=uz[j]*k*(1.0 if ux[j]*sg>=0 else -1.0);x=ax[j]*k;c=wt[j]*(np.exp(-.5*((o[i,3]-zs[j])*sd)**2)*sd/2.5066 if dep else 1.0)
            a+=c*(np.exp(-.5*d*d)+np.exp(-.5*((oy+y)*sy)**2))*(np.exp(-.5*((ox-x)*sx)**2-.5*((oz-z)*sz)**2)+np.exp(-.5*((ox+x)*sx)**2-.5*((oz+z)*sz)**2))
        out[i,g]=a*sx*sy*sz/15.75/(4*N)
    return out
def draw(n,seed,slope=0.0):
    u=orbits(n,np.random.default_rng(seed),slope=slope); i=np.argsort(np.abs(u[0])); u=[q[i] for q in u]; return u+[np.abs(u[0])]
def fineL(U,o,e,gam,floor=.03,dep=True):
    e=e.copy(); e[:,:2]=np.hypot(e[:,:2],floor); return _window(*U,o,e,dep,10.0**gam)
def skyL(U,o,e,gam,floor=.02):
    e=np.maximum(e,floor); return _fast(U[0],U[1],U[2],U[4],U[5],o,e,1,10.0**gam)
def losL(U,o,e,gam,db=.005):
    """line of sight only: the orbits enter through the distribution of |uz| alone"""
    ed=np.arange(0,2.2+db/2,db); h=np.histogram(np.abs(U[2]),ed,weights=U[4])[0]; h=h/h.sum()/2; c=(ed[1:]+ed[:-1])/2; z,s=o[:,2:3],e[:,2:3]
    return np.stack([((np.exp(-.5*((z-k*c)/s)**2)+np.exp(-.5*((z+k*c)/s)**2))@h)/s[:,0]/2.5066 for k in 10.0**gam],1)
