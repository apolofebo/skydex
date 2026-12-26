# fitx.py: joint fit of radius x energy tables (XMM). Linear: star counts A_k, background B_k (per band), remnant N_j (per annulus). Nonlinear: x,T (layout), Gamma, NH of remnant
import numpy as np, sys, os, time
from model import *
from scipy.optimize import minimize
H='work/halo/'
BANDS=[(1000,1200),(1200,1400),(1400,1600),(1600,1800),(1800,2000),(2000,2250),(2250,2500),(2500,3000),(3000,3500),(3500,4000),(4000,5000),(5000,7200)]
_tb=np.load(H+'tbabs.npz')
def arf(ob,ins):
    from astropy.io import fits
    d=fits.getdata(f'work/red/{ob}/spec/{ins}_a.arf','SPECRESP'); return 0.5*(d['ENERG_LO']+d['ENERG_HI']).astype(float),d['SPECRESP'].astype(float),(d['ENERG_HI']-d['ENERG_LO']).astype(float)
class DS:
    def __init__(s,ob,ins,bands=BANDS,rmin=0,rmax=600,merge0=15,psf=None,bkg='both',tabname=None,snr=True,rmf=True):
        s.name=ob[1:4]+ob[-3:]+ins; s.ob,s.ins=ob,ins
        t=np.load(tabname or H+f'tab_{ob}_{ins}.npz'); rb=t['rb']; eb=t['eb']
        C=np.array([t['C'][:,(eb[:-1]>=a)&(eb[1:]<=b)].sum(1) for a,b in bands]); CE=np.array([t['CE'][:,(eb[:-1]>=a)&(eb[1:]<=b)].sum(1) for a,b in bands]); O=np.array([t['O'][:,(eb[:-1]>=a)&(eb[1:]<=b)].sum(1) for a,b in bands])
        s.Em=np.array([ (CE[k][rb[1:]<=60].sum()/max(C[k][rb[1:]<=60].sum(),1))/1000 if True else 0 for k in range(len(bands))])
        w=np.clip((s.Em-1.5)/2,0,1)[:,None]; W=(1-w)*t['W1'][None]+w*t['W3'][None]; W0=t['W0']; geo=t['geo']
        # merge inner bins into 0-merge0
        n0=np.searchsorted(rb,merge0); nmax=np.searchsorted(rb,rmax)
        def mg(q): return np.concatenate([q[...,:n0].sum(-1,keepdims=True),q[...,n0:nmax]],-1) if n0>0 else q[...,:nmax]
        s.R=np.concatenate([[0],rb[n0:nmax+1]]) if n0>0 else rb[:nmax+1]
        s.C=mg(C); s.O=mg(O); s.W0=mg(W0); s.geo=mg(geo); s.W=mg(W); s.eff=s.W/s.geo[None]  # mean exposure x coverage
        s.keep=(s.R[:-1]>=rmin)|(s.R[:-1]==0); 
        ok=mg(t['area'])/s.geo>0.12; s.keep&=ok
        s.nk,s.nj=s.C.shape; s.bands=bands; s.live=float(t['live'])
        e,ar,de=arf(ob,ins); s.e,s.ar,s.de=e,ar,de; s.sig=np.interp(e,_tb['e'],_tb['s'])
        s.psf=psf; s.bkg=bkg; s.snr=snr; s.rad=None; s.rm=None
        if rmf: s.rm=rmfband(ob,ins,bands,e)
    def snrshape(s,G,nh):
        f=s.ar*np.exp(-nh*s.sig)*s.e**(-G)*s.de
        if s.rm is not None: v=s.rm@f
        else: v=np.array([f[(s.e>=a/1000)&(s.e<b/1000)].sum() for a,b in s.bands])
        return v/v.max()
    def light(s,sheets,psf=None,g=None):
        p=psf or s.psf; 
        if s.rad is None: s.rad=Rad(s.R,dk=1e-3,kmax=2.5)
        out=[]
        for k in range(s.nk):
            r0,al=p(s.Em[k]) if callable(p) else p
            F=s.rad.enc(expo(s.rad.k,s.Em[k],sheets,g)*khat_king(s.rad.k,r0,al)); F[0]=0; out.append(np.diff(F))
        return np.array(out)
    def design(s,L,sh):
        nk,nj=s.nk,s.nj; kp=s.keep; jj=np.where(kp)[0]; n=len(jj); rows=nk*n
        cols=[]; 
        A=np.zeros((rows,nk+ (nk if s.bkg in('vig','unvig') else 2*nk) + (n if s.snr else 0)))
        for k in range(nk):
            sl=slice(k*n,(k+1)*n); A[sl,k]=(L[k]*s.eff[k])[jj]
            if s.bkg=='vig': A[sl,nk+k]=s.W[k][jj]
            elif s.bkg=='unvig': A[sl,nk+k]=s.W0[jj]
            else: A[sl,nk+k]=s.W[k][jj]; A[sl,2*nk+k]=s.W0[jj]
            if s.snr: A[np.arange(k*n,(k+1)*n),A.shape[1]-n+np.arange(n)]=sh[k]*s.W[k][jj]
        return A,jj
    def chi(s,L,sh,full=False,v=None):
        A,jj=s.design(L,sh); D=(s.C-s.O)[:,jj].ravel(); C=s.C[:,jj].ravel()
        sc=np.sqrt((A**2).sum(0)); sc[sc==0]=1; A=A/sc
        v=np.maximum(C,4.) if v is None else v
        for it in range(3 if v is not None else 3):
            w=1/np.sqrt(v); c,*_=np.linalg.lstsq(A*w[:,None],D*w,rcond=1e-10); m=A@c; v=np.maximum(m+s.O[:,jj].ravel(),3.)
        ch=((D-m)**2/v).sum()+np.log(v).sum()*0
        if full: return ch,c/sc,D.reshape(s.nk,-1),m.reshape(s.nk,-1),v.reshape(s.nk,-1),jj,A.shape
        return ch
    def best(s,L,p0=(2.4,2.5),fixed=False):
        if fixed or not s.snr: return s.chi(L,s.snrshape(*p0)),p0
        f=lambda p: s.chi(L,s.snrshape(np.clip(p[0],0,6),np.clip(p[1],0,8)))+ (100*(max(0,-p[1])+max(0,p[1]-8)+max(0,-p[0])))+((p[0]-2.5)/0.4)**2
        m=minimize(f,p0,method='Nelder-Mead',options=dict(xatol=5e-3,fatol=0.03,maxiter=60,initial_simplex=[[p0[0],p0[1]],[p0[0]+.2,p0[1]],[p0[0],p0[1]+.4]])); return m.fun,tuple(m.x)
def rmfband(ob,ins,bands,e):
    """matrix band x arf energy from the rmf (EBOUNDS keV)"""
    fn=H+f'rm_{ob}_{ins}_{bands[0][0]}_{len(bands)}.npy'
    if os.path.exists(fn): return np.load(fn)
    from astropy.io import fits
    with fits.open(f'work/red/{ob}/spec/{ins}_a.rmf',memmap=True) as h:
        nm=[x.name for x in h]; m=h['MATRIX' if 'MATRIX' in nm else 'SPECRESP MATRIX']; eb=h['EBOUNDS'].data; lo=eb['E_MIN'].astype(float); hi=eb['E_MAX'].astype(float); mid=0.5*(lo+hi); c0=eb['CHANNEL'][0]
        tl=m.header.get('TLMIN4',c0); d=m.data; out=np.zeros((len(bands),len(d))); bi=np.full(len(mid),-1)
        for i,(a,b) in enumerate(bands): bi[(mid>=a/1000)&(mid<b/1000)]=i
        for r in range(len(d)):
            ng=int(d['N_GRP'][r]); fc=np.atleast_1d(d['F_CHAN'][r]); nc=np.atleast_1d(d['N_CHAN'][r]); M=d['MATRIX'][r]; p=0
            for g in range(ng):
                a=int(fc[g]-tl); n=int(nc[g]); q=bi[a:a+n]; mm=M[p:p+n]; okk=q>=0; np.add.at(out[:,r],q[okk],mm[okk]); p+=n
        er=0.5*(d['ENERG_LO']+d['ENERG_HI'])
    if len(er)!=len(e): out=np.array([np.interp(e,er,o) for o in out])
    np.save(fn,out); return out
PSF={'pn':lambda E:(5.85,1.60),'mos1':lambda E:(5.0,1.47),'mos2':lambda E:(5.0,1.47)}
if __name__=='__main__':
    t0=time.time()
    for ob,ins in (('0694030101','pn'),('0722090101','pn')):
        d=DS(ob,ins,psf=PSF[ins],bkg='unvig'); print(d.name,'Em',np.round(d.Em,3),'nj',d.nj,d.keep.sum(),'t %.1f'%(time.time()-t0))
        for lay in ([],[(0.5,1.)],[(0.7,1.)],[(0.8,1.)],[(0.88,1.)],[(0.95,1.)],[('u',1.)]):
            L=d.light(lay); c,p=d.best(L); print('  ',lay,'chi2 %.1f'%c,'Gamma,NH',np.round(p,2),'t %.1f'%(time.time()-t0)); sys.stdout.flush()
