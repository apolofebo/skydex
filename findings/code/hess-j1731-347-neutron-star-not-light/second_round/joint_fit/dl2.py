# dl2.py: deterministic version of the image chi-square: every exposure starts from its own best basin (12 starts at a reference layout), no memory between calls
from dl import *
S12=[dict(G=G,NH=N,dNH=0.,dG=0.,al=0.,oot=1.) for G in (1.8,2.4,3.0) for N in (0.8,1.6,2.6,4.)]
class Im2(Im):
    def prep(s,lay):
        s.ref={}; t=0
        for q in s.S:
            L,La=light2(q.d,lay,g=s.g); R=[]
            for st in S12: q.Nmed=None; c=q.fit(L,La,starts=[st],niter=20); R.append((c,dict(q.p),q.Nmed))
            R.sort(key=lambda r:r[0]); s.ref[q.d.name]=[R[0][1:]]+([r[1:] for r in R[1:] if abs(r[1]['NH']-R[0][1]['NH'])>.4 and r[0]<R[0][0]+12][:1]); t+=R[0][0]
        return t+sum(d.cstat(d.light(lay,s.g)) for d in s.D)
    def parts(s,lay,niter=9):
        p=[]
        for q in s.S:
            L,La=light2(q.d,lay,g=s.g); b=1e99
            for st,nm in s.ref[q.d.name]: q.Nmed=nm; b=min(b,q.fit(L,La,starts=[st],niter=niter))
            p.append(b)
        for d in s.D: p.append(d.cstat(d.light(lay,s.g)))
        return np.array(p)
    def chi(s,lay): return s.parts(lay).sum()
BL=np.array([0,.9,1.25,1.6,9.])
def lay2(C,D,f,s,near):
    l=[]; e=np.unique(np.r_[0,FINE[FINE<D],D]); a=np.interp(e,NODES,C); m=0.5*(e[1:]+e[:-1]); dA=np.diff(a); g=np.exp(np.asarray(s))[np.clip(np.searchsorted(BL,m)-1,0,3)]
    l=[(round(float(min(x/D,.995)),4),float(f*q*w)) for x,q,w in zip(m,dA,g) if q>1e-4]
    return l+([(round(float(near[0]),3),float(near[1]))] if near[1]>1e-4 else [])
