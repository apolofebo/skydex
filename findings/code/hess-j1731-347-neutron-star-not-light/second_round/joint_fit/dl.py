# dl.py: image chi-square (same likelihood as in joint.py) for dust laid out by the star-based curve A_V(d) and a star at distance D
import sys, os, time, csv
sys.dont_write_bytecode=True
HD='work/halo/'; sys.path.insert(0,HD)
import numpy as np
from joint import mk, cx, ST, OPT
from model import gdust
from sol import light2
from model import oneminus, tau1
OPT['amax35']=dict(g=gdust(amax=0.35)); OPT['amax40']=dict(g=gdust(amax=0.40))
DM='work/dustmap/'
class Im:
    """chi-square of any list of sheets (x, strength); the remnant and background nuisances start from the last best fit of each exposure"""
    def __init__(s,name='base',cxo=True,xmm=True,ds=None,**ck):
        s.S,s.g=mk(name,ds) if xmm else ([],None); s.D=cx(**ck) if cxo else []; s.best={}; s.n=0
    def parts(s,lay,fresh=False,niter=7):
        p=[]; s.n+=1; new={}
        for q in s.S:
            L,La=light2(q.d,lay,g=s.g); st=ST if (fresh or q.d.name not in s.best) else [s.best[q.d.name]]
            p.append(q.fit(L,La,starts=st,niter=12 if fresh else niter)); new[q.d.name]=dict(q.p)
        for d in s.D: p.append(d.cstat(d.light(lay,s.g)))
        p=np.array(p); 
        if s.n==1 or p.sum()<getattr(s,'cb',1e99): s.best=new; s.cb=p.sum()
        return p
    def chi(s,lay,**k): return s.parts(lay,**k).sum()
NODES=np.array([0,.25,.5,.75,.9,1,1.1,1.2,1.3,1.4,1.5,1.6,1.75,2,2.25,2.5,2.75,3,3.25,3.75,5])
def curves():
    """cumulative A_V(d) on NODES: medians of the star fits, and maps"""
    o={}
    for k,f in (('decaps6','los_decaps_6_-0.05'),('xp6','los_xp_6_-0.05'),('decaps12','los_decaps_12_-0.05'),('xp10','los_xp_10_-0.05'),('gsp12','los_gsp_12_-0.05')):
        z=np.load(DM+f'data/{f}.npz'); o[k]=np.median(z['C'],0)
    g=np.loadtxt(DM+'data/gtomo_050.txt'); o['gtomo50']=np.interp(NODES*1000,g[:,0],g[:,2])
    return o
FINE=np.concatenate([np.arange(0.05,1.0,.1),np.arange(1.0,1.6,.05),np.arange(1.625,2.5,.125),np.arange(2.5,5,.25)])
def layout(C,D,f,near=None,nodes=NODES,xmax=0.995):
    """dust of the curve in front of a star at D (kpc) as sheets; f = scattering strength per magnitude of A_V; near = (x, strength)"""
    e=np.unique(np.r_[0,FINE[FINE<D],D]); a=np.interp(e,nodes,C); m=0.5*(e[1:]+e[:-1])/D; dA=np.diff(a)
    lay=[(round(float(min(x,xmax)),4),float(f*q)) for x,q in zip(m,dA) if q>1e-4]
    if near is not None and near[1]>0: lay=lay+[(near[0],near[1])]
    return lay
def total(lay): return sum(t for x,t in lay)
