import numpy as np, glob, sys
from astropy.io import fits
sys.path.insert(0,'work/second_analysis')
HC=12.398419843
RB={}
def rmf(f):
    """returns true-energy edges and matrix restricted lazily: M[energy,channel] (cm2 included), channel edges keV"""
    if f in RB: return RB[f]
    h=fits.open(f); m=[x for x in h if x.name in('MATRIX','SPECRESP MATRIX')][0]; eb=h['EBOUNDS'].data; d=m.data; n=len(eb)
    fcol=[i+1 for i,c in enumerate(m.columns) if c.name=='F_CHAN'][0]; off=m.header.get('TLMIN%d'%fcol,1)
    lo=d['ENERG_LO'].astype(float); hi=d['ENERG_HI'].astype(float); keep=np.where((hi>.32)&(lo<2.8))[0]
    M=np.zeros((len(keep),n),np.float32); ng=d['N_GRP']; fc=d['F_CHAN']; nc=d['N_CHAN']; mt=d['MATRIX']
    for a,i in enumerate(keep):
        k=0; F=np.atleast_1d(fc[i]); N=np.atleast_1d(nc[i]); r=np.asarray(mt[i])
        for g in range(ng[i]):
            s=int(F[g])-off; l=int(N[g]); M[a,s:s+l]=r[k:k+l]; k+=l
    RB[f]=(lo[keep],hi[keep],M,eb['E_MIN'].astype(float),eb['E_MAX'].astype(float)); return RB[f]
class S: pass
def load(src,bkg,rsp):
    s=S(); a=fits.open(src); b=fits.open(bkg); A=a['SPECTRUM']; B=b['SPECTRUM']; s.names=A.data.names
    g=lambda H,k:(H.data[k].astype(float) if k in H.data.names else np.full(len(H.data),float(H.header.get(k,1))))
    s.c=g(A,'COUNTS'); s.b=g(B,'COUNTS'); s.exp=A.header['EXPOSURE']; s.bexp=B.header['EXPOSURE']
    s.sb=g(A,'BACKSCAL'); s.bb=g(B,'BACKSCAL'); s.sa=g(A,'AREASCAL'); s.ba=g(B,'AREASCAL')
    s.q=np.maximum(g(A,'QUALITY'),g(B,'QUALITY')) if 'QUALITY' in A.data.names else np.zeros(len(s.c))
    with np.errstate(all='ignore'): s.r=np.where(s.bb*s.ba*s.bexp>0, s.sb*s.sa*s.exp/(s.bb*s.ba*s.bexp),0)
    s.lo,s.hi,s.M,s.e0,s.e1=rmf(rsp); s.em=.5*(s.e0+s.e1); s.good=(s.q==0)&(s.sb>0)&(s.bb>0); return s
def fold(s,E,F,halo=None):
    """E edges, F photons/cm2/s/bin; expected net counts per channel"""
    if halo is not None: F=F*halo(.5*(E[1:]+E[:-1]))
    C=np.concatenate([[0],np.cumsum(F)]); ph=np.interp(s.hi,E,C)-np.interp(s.lo,E,C); return (ph@s.M)*s.exp*s.sa
def band(s,p,lo,hi):
    q=s.good&(s.em>=lo)&(s.em<hi); return s.c[q].sum(),(s.b*s.r)[q].sum(),(s.b*s.r**2)[q].sum(),p[q].sum(),s.b[q].sum(),q.sum()
SOFT=(.9,1.15); NORM=(1.35,1.9)
