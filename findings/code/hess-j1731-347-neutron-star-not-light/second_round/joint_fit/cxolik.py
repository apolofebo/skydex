# cxolik.py: Chandra likelihood (Poisson) for a dust layout; per band: A_k free, flat background b_k free (or smooth: + shape)
import numpy as np, sys, time
from model import *
from cxofit import wing, CR
H='work/halo/'
class CX:
    def __init__(s,ob,rmax=120,kmin=0,wingsc=1.0,quad=False,rmin=0,reef=True,pile=True):
        t=np.load(H+f'cxo/tab_{ob}.npz'); s.R=t['R']; n=np.searchsorted(s.R,rmax); s.R=s.R[:n+1]; s.C=t['C'][kmin:,:n].astype(float); s.W=t['W'][kmin:,:n]; s.geo=t['geo'][:n]; s.Em=t['Em'][kmin:]; s.eff=s.W/s.geo; s.ob=ob; s.quad=quad; s.eff[:,0]=1.
        if pile: s.eff[:,0]=np.load(H+'cxo/pile.npz')['k'+ob][kmin:]   # recorded/true direct light inside 4 arcsec
        s.rad=Rad(s.R,dk=2e-3,kmax=8.); s.kh=khat_king(s.rad.k,0.9,3.0); s.enc0=s.rad.enc(s.kh); s.enc0[0]=0
        s.wi=np.array([[wing(E,max(a,.5),b) if i>0 else 0 for i,(a,b) in enumerate(zip(s.R[:-1],s.R[1:]))] for E in s.Em])*wingsc
        s.wout=np.array([wing(E,s.R[1],1500.) for E in s.Em])*wingsc
        if reef:   # ray-trace encircled energy (CALDB REEF, off-axis 2.6') inside 10 arcsec, memo wings outside
            a=np.load(H+'cxo/reef.npy').astype(float); ecf=np.arange(1,101)/100.; Eg=np.arange(1,41)*.25
            def beyond(E,r):
                o=[]
                for ie in (int(E/.25)-1,int(E/.25)):
                    f=[np.mean([1-np.interp(r,a[ie,p,t,:],ecf) for p in range(8)]) for t in (5,6)]; o.append(.4*f[0]+.6*f[1])
                w=(E-Eg[int(E/.25)-1])/.25; return o[0]*(1-w)+o[1]*w
            for k,E in enumerate(s.Em):
                for i in range(1,len(s.R)-1):
                    if s.R[i+1]<=9: s.wi[k][i]=max((beyond(E,s.R[i])-beyond(E,s.R[i+1]))*wingsc,s.wi[k][i])
                s.wout[k]=s.wi[k][1:].sum()+wing(E,s.R[-1],1500.)*wingsc
        s.use=s.R[:-1]>=rmin; s.use[0]=True
    def light(s,sheets,g=None):
        out=[]
        for k,E in enumerate(s.Em):
            I=expo(s.rad.k,E,sheets,g); F=s.rad.enc(I*s.kh); F[0]=0; dr=np.exp(-sum(T for x,T in sheets)*tau1(E)) if sheets else 1.
            halo=np.diff(F-dr*s.enc0); halo=np.maximum(halo,0); direct=np.zeros(len(s.geo)); direct[0]=1-s.wout[k]; direct[1:]=s.wi[k][1:]
            out.append(dr*direct+halo)
        return np.array(out)
    def cstat(s,L,full=False):
        tot=0; res=[]
        rm=0.5*(s.R[:-1]+s.R[1:]); u=s.use
        for k in range(len(s.Em)):
            cols=[L[k]*s.eff[k],s.W[k]]
            if s.quad: cols.append(s.W[k]*(rm/s.R[-1])**2)
            M=np.array(cols).T[u]; n=s.C[k][u]; v=np.maximum(n,1.)
            for it in range(12):
                w=1/v; H0=M.T@(M*w[:,None]); c=np.linalg.solve(H0,M.T@(n*w)); m=np.maximum(M@c,1e-3); v=m
            q=2*np.sum(m-n+np.where(n>0,n*np.log(np.maximum(n,1e-9)/m),0)); tot+=q; res.append((c,m))
        return (tot,res) if full else tot
if __name__=='__main__':
    t0=time.time(); D=[CX('9139'),CX('22423')]
    np.set_printoptions(linewidth=200,suppress=True)
    for lay in ([],[(0.0,1.)],[(0.5,1.)],[(0.6,1.)],[(0.7,1.)],[(0.8,1.)],[(0.88,1.)],[(0.95,1.)],[('u',1.)]):
        c=[d.cstat(d.light(lay)) for d in D]; print(lay,'C-stat',np.round(c,1),'sum %.1f'%sum(c),'n',D[0].C.size,'t %.1f'%(time.time()-t0))
    Ts=np.array([0.1,.2,.3,.4,.5,.6,.75,.9,1.05,1.25,1.5,1.8,2.2,2.7,3.3,4.])
    for x in (0,0.3,0.5,0.6,0.7,0.75,0.8,0.85,0.88,0.92,0.95,0.98,'u'):
        cc=np.array([sum(d.cstat(d.light([(x,T)])) for d in D) for T in Ts]); i=cc.argmin(); print('x',x,'best T %.2f C %.1f'%(Ts[i],cc[i]),' T range(dC<3.84)',Ts[cc<cc.min()+3.84].min(),Ts[cc<cc.min()+3.84].max()); sys.stdout.flush()
