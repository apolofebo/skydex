"""Controls for the swing fit: other random start, parts of the history left out, made-up histories with and without a third star's light."""
import numpy as np,json,mc,sys
from multiprocessing import Pool
def parts(f):
    f=f[None,:];l=f[:,4];r=mc.rho(l);k=mc.ci(f,np.array([2026.06,2026.13,2026.54]));o=dict(tess26=((r-abs(k[:,0])-mc.x99(l))/.0015)**2+((r-abs(k[:,1])-mc.x00(l))/.0015)**2,spherex=((mc.depth(k[:,2],l)-.056*.87)/.012)**2,quiet=(np.clip(r[:,None]-abs(mc.ci(f,mc.YT))-.001,0,None)**2/.0007**2).sum(1),seventies_asas=sum((mc.depth(mc.ci(f,np.array([y]))[:,0],l)/.01)**2 for y in mc.YQ));e=((np.array([mc.depth(mc.ci(f,np.array([y]))[:,0],l)[0] for y in mc.YP])-mc.DP)/mc.EP)
    return {a:float(np.ravel(b)[0]) for a,b in o.items()}|dict(plates=(e**2).round(1).tolist())
def one(a):
    nm,kind,arg,seed=a;L=None;n=1600
    if kind=='fake':
        F=np.load(arg);g=np.random.default_rng(seed);f=F[g.integers(len(F))];mc.DP=np.array([mc.depth(mc.ci(f[None,:],np.array([y]))[:,0],f[4:5])[0] for y in mc.YP])+mc.EP*g.standard_normal(len(mc.EP));lp=mc.make()
    elif kind=='drop':
        k=eval(arg);mc.YP,mc.DP,mc.EP=mc.YP[k],mc.DP[k],mc.EP[k];lp=mc.make()
    else:lp=mc.make(use=slice(None))
    c,m,_=mc.go(lp,L,n,seed=seed);return nm,round(-2*m,1),mc.q(c[:,4]).round(2).tolist(),mc.q(np.exp(c[:,2])).round(0).tolist(),(f[4].round(2),np.exp(f[2]).round(0)) if kind=='fake' else None
if __name__=='__main__':
    for i in(1,3):
        F=np.load(f'mc_{i}.npy');lp=mc.make(L0=None if i==1 else (.005,.005));v=lp(F);print(i,parts(F[v.argmax()]))
    A=[('other start','plain','',7),('without plates before 1924','drop','mc.YP>1924',1),('without plates 1936-1942','drop','(mc.YP<1936)|(mc.YP>1943)',1),('without plates after 1942','drop','mc.YP<1943',1)]+[('made up, no third light','fake','mc_3.npy',s) for s in range(5)]+[('made up, third light','fake','mc_1.npy',s) for s in range(5)]
    with Pool(5) as p:R=p.map(one,A,chunksize=1)
    for r in R:print(r)
    json.dump([[str(x) for x in r] for r in R],open('ctrl.json','w'))
