# gfit.py: the joint likelihood (spectra + X-ray images + stars' dust) and its sampler
from spec import *; import emcee,time,json
ATMF=dict(carbatm='work/second_analysis/carbf.npz',nsx='work/global/nsxf.npz'); _A={}
def atm(n):
    if n not in _A: _A[n]=Atm(ATMF[n])
    return _A[n]
NAMES=['T','M','R','NH','D','lnf','s1','s2','s3','s4','xl','Tl','amax','lninf']
L0=np.r_[1.0,.6,6.,.5,LO,-3.]; H0=np.r_[3.6,2.8,20.,4.,HI,3.]
_LD=np.loadtxt('work/final/lnL_D.txt')
DP=dict(flat=None,nh='nh',plx='plx',d5=(2.5,.125,.125),star=(2.50,.12,.14),cloud=(1.81,.14,.18))
def lnD(D,p):
    if DP.get(p,p) is None: return np.zeros(len(D))
    if p=='nh': return np.interp(D,_LD[:,0],_LD[:,1])
    if p=='plx': return -.5*((1/D-.41)/.04)**2
    m,a,b=DP.get(p,p); return -.5*((D-m)/np.where(D<m,a,b))**2
class ImgLike:
    def __init__(s,f='work/final/image_emulator.npz',dm=120):
        import trainfit as train, dust; z=np.load(f); cur=dust.CUR; dust.CUR=curves()['decaps6'];   # the images were fitted with this curve
        s.e,y,k,P,w=train.fit(z['Q'],z['Y'],dm); s.zm=np.abs(s.e.z(P)).max(0)*1.3; s.ymin=y.min(); s.shift=None; s.sc=XSC; s.off=0
        r=s.e(P)[:,0]-y[k]; s.rms=r[y[k]<y.min()+30].std(); s.Q=z['Q'][k]; dust.CUR=cur
    def __call__(s,P):
        z=s.e.z(P); 
        if s.shift is not None: z=z-s.shift
        c=(terms(np.clip(z,-9,9),s.e.deg)@s.e.c)[:,0]; c=np.maximum(c,s.ymin-6)+20*np.maximum(np.abs(z)-s.zm,0).sum(1)**1*XSC; return c
class Joint:
    def __init__(s,sd,img,le,atmo='carbatm',Dp='flat',Rp=None,NHp=None,sinf=.5,useimg=True,usespec=True,fix=None,sheet=None,Mmin=.6):
        s.sd,s.img,s.le,s.A=sd,img,le,atm(atmo); s.Dp,s.Rp,s.NHp,s.sinf,s.ui,s.us=Dp,Rp,NHp,sinf,useimg,usespec; s.fix=fix; s.L0=L0.copy(); s.L0[1]=Mmin; s.sheet=None if sheet is None else lib.kx(sheet[0],sheet[1])[KE]
    def ff(s,x,P=None):
        
        if s.sheet is not None: F=s.A(x[:,0],x[:,1],x[:,2])*(2.5/x[:,4:5])**2*np.exp(-x[:,3:4]*(SG+s.sheet)); return np.concatenate([F]*len(s.sd.keys),1)
        P=psi(x[:,4:13]) if P is None else P; F=s.A(x[:,0],x[:,1],x[:,2])*(2.5/x[:,4:5])**2*np.exp(-x[:,3:4]*SG); return s.sd.stack(F,s.le(P))
    def lp(s,x,parts=False):
        x=np.atleast_2d(x); o=np.full(len(x),-np.inf); M,R=x[:,1],x[:,2]; ok=((x>=s.L0)&(x<=H0)).all(1)&(R>2.9*GM*M); z=np.maximum(1-2*GM*M/np.maximum(R,2*GM*M+.1),1e-3); lg=np.log10(1.32712e26*M/(R*1e5)**2/np.sqrt(z)); ok&=(lg>=13.7)&(lg<=14.9)
        if not ok.any(): return o
        y=x[ok]; p=lnprior(y[:,4:13])+lnD(y[:,4],s.Dp)-.5*(y[:,13]/s.sinf)**2
        if s.Rp: p=p-.5*((y[:,2]-s.Rp[0])/s.Rp[1])**2
        P=psi(y[:,4:13])
        if s.NHp:   # optional: hydrogen column against the dust column (Foight et al. 2016: 0.287e22 per mag), width in ln
            p=p-.5*(np.log(y[:,3]/(.287*sheets(y[:,4:13])[2].sum(1)))/s.NHp)**2
        ci=s.img(P)/XSC if s.ui else 0*p; c,ld,c0=s.sd.chi(s.ff(y,P),y[:,13]) if s.us else (0*p,0*p,0*p)
        if parts: return dict(img=ci,chi=c,ld=ld,c0=c0,prior=p)
        o[ok]=p-.5*(ci+c+ld); return np.where(np.isfinite(o),o,-np.inf)
    def init(s,n,rng,D=None):
        o=[]; Q=s.img.Q
        while len(o)<n:
            q=Q[rng.integers(len(Q))].copy()
            if D is None and DP.get(s.Dp,s.Dp) is not None: m=DP.get(s.Dp,s.Dp)
            else: m=D
            if isinstance(m,str): m=(2.44,) if m=='plx' else None
            if m is not None and abs(q[0]-m[0])>.15: continue
            DD=q[0]; R=np.clip(4.0*DD*rng.normal(1,.12),6.2,16); M=rng.uniform(.65,min(R/(2.95*GM),.62*DD+.1)); x=np.r_[2.2*rng.normal(1,.08),M,R,2.25*rng.normal(1,.04),q,rng.normal(0,.2)]; x=np.clip(x,L0+1e-4,H0-1e-4)
            if np.isfinite(s.lp(x[None]))[0]: o.append(x)
        return np.array(o)
    def ref(s,rng=None,net=None,iters=2,x0=None):
        """find a reference spectrum and freeze the error matrix there"""
        rng=rng or np.random.default_rng(0); us=s.us; s.us=False; p=s.init(64,rng) if x0 is None else x0; s.us=us
        s.sd.build(s.ff(p[:1]) if x0 is not None else s.ff(np.r_[2.35,1.45,9.8,2.29,2.5,-.6,0,0,0,0,.892,.217,.25,0.][None]),net)
        for i in range(iters):
            r=s.sample(p,400,0,rng); f=s.sm.get_log_prob(flat=True); b=s.sm.get_chain(flat=True)[f.argmax()]; s.sd.build(s.ff(b[None]),net); p=s.sm.get_chain()[-1]; p=p[np.isfinite(s.lp(p))]; p=p[rng.integers(len(p),size=64)]+rng.normal(size=(64,14))*1e-4
        s.b=b; return p
    def sample(s,p,n,burn,rng,prog=False):
        s.sm=emcee.EnsembleSampler(len(p),14,s.lp,vectorize=True,moves=[(emcee.moves.DEMove(),.65),(emcee.moves.DEMove(gamma0=1.0),.1),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.15)]); s.sm.random_state=np.random.RandomState(int(rng.integers(1e9))).get_state(); s.sm.run_mcmc(p,n,skip_initial_state_check=True); return s.sm.get_chain(discard=burn,flat=True)
def wq(a,q,w=None):
    if w is None: return np.percentile(a,q)
    i=np.argsort(a); c=np.cumsum(w[i]); return np.interp(np.asarray(q)/100,(c-.5*w[i])/c[-1],a[i])
def summary(ch,w=None):
    W=np.ones(len(ch)) if w is None else w; W=W/W.sum(); o={n:[round(float(v),3) for v in wq(ch[:,i],[2.5,16,50,84,97.5],w)] for n,i in (('M',1),('R',2),('D',4),('T',0),('NH',3),('amax',12),('inf',13))}
    o['inf']=[round(float(np.exp(v)),2) for v in o['inf']]; o.update(P10=round(float(W[ch[:,1]<1.0].sum()),3),P117=round(float(W[ch[:,1]<1.17].sum()),3),ESS=int(1/(W**2).sum())); return o
def show(n,o): return '%-30s M %.2f [%.2f-%.2f; %.2f-%.2f] R %.1f [%.1f-%.1f; %.1f-%.1f] D %.2f [%.2f-%.2f; %.2f-%.2f] P<1 %.3f P<1.17 %.3f | T %.2f NH %.2f amax %.2f inf %.2f'%(n,*[o['M'][i] for i in (2,1,3,0,4)],*[o['R'][i] for i in (2,1,3,0,4)],*[o['D'][i] for i in (2,1,3,0,4)],o['P10'],o['P117'],o['T'][2],o['NH'][2],o['amax'][2],o['inf'][2])
