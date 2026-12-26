# size of each fault needed by each source: shift (eV), near loss (fraction losing 50-400 eV), flat shelf (fraction), extra blur (eV)
import sys; sys.path.insert(0,'work/camera_test/sc'); from flex import *
from scipy.optimize import minimize
FB=np.array([0.6,0.7,0.8,0.9,1.0,1.1,1.2,1.35,1.5,1.75,2.0,2.5,3.0,4.0])
def app(m,c,s=0.,a=0.,t=0.,b=0.,near=(50.,400.)):
    dE=0.005; r=m.copy()
    if a: 
        i0,i1=int(near[0]/5),int(near[1]/5); cs=np.r_[np.cumsum(m),np.full(i1+1,m.sum())]; idx=np.arange(len(m)); sm=(cs[idx+i1]-cs[idx+i0-1])/(i1-i0+1); r=r+a*(sm-m)
    if t: 
        F=m/np.maximum(c-0.12-0.3,0.05)*dE; cs=np.r_[np.cumsum(F[::-1])[::-1],np.zeros(30)]; r=r+t*(cs[np.arange(len(m))+24]-m)
    if b:
        k=np.arange(-60,61)*5.; g=np.exp(-0.5*(k/abs(b))**2); g/=g.sum(); cv=np.convolve(m,g,'same'); r=r+(np.sign(b)*(cv-m))
    if s:
        cum=np.r_[0,np.cumsum(r)]; ed=np.arange(len(m)+1)*1.0; r=np.diff(np.interp(ed+s/5.,ed,cum))
    return r
class Src:
    def __init__(q,ds,s,ed=FB):
        q.f=[fold(d,s.g) for d in ds]; q.ds=q.f; q.ed=ed; q.m0=[mod(x) for x in q.f]; q.c=[0.5*(x['elo']+x['ehi']) for x in q.f]
        n=len(ed)-1; C=np.linalg.inv(s.jac.T@s.jac)[:len(KN),:len(KN)]; J=np.zeros((n,len(KN))); tot=np.zeros(n)
        for d in q.f:
            c=0.5*(d['elo']+d['ehi']); k=np.searchsorted(ed,c)-1; B=basis(0.5*(d['e'][1:]+d['e'][:-1])); M=d['M'].tocoo(); w=(k[M.row]>=0)&(k[M.row]<n); tot+=np.bincount(k[M.row[w]],M.data[w],n)
            for i in range(len(KN)): J[:,i]+=np.bincount(k[M.row[w]],(M.data*B[i][M.col])[w],n)
        J/=tot[:,None]; q.C=J@C@J.T; q.o,q.v,_,_=bands(q.f,q.m0,ed)
    def chi(q,full=False,sysf=0.02,**k):
        p=bands(q.f,[app(m,c,**k) for m,c in zip(q.m0,q.c)],q.ed)[2]; r=q.o/p; V=q.C+np.diag(q.v/p**2+sysf**2); I=np.linalg.inv(V); u=np.ones(len(r)); n0=(u@I@r)/(u@I@u); z=r-n0; x=z@I@z
        return (x,r/n0,np.sqrt(np.diag(V))/n0) if full else x
    def one(q,name):
        sc=dict(s=10.,a=0.05,t=0.02,b=30.)[name]; g=np.linspace(-4,8,97) if name!='b' else np.linspace(-2,4,49); x=np.array([q.chi(**{name:v*sc}) for v in g]); i=x.argmin(); j=slice(max(i-2,0),i+3); P=np.polyfit(g[j],x[j],2); ok=g[x<x.min()+1]; return -P[1]/2/P[0]*sc if P[0]>0 else g[i]*sc,(ok.max()-ok.min())/2*sc,x.min()
def show(lab,q):
    x0,r,e=q.chi(full=True); out=[q.one(n) for n in ('s','a','t','b')]
    print(f'{lab:20s} chi2 none {x0:5.1f}/12 | shift {out[0][0]:+5.1f}±{out[0][1]:3.1f} eV ({out[0][2]:5.1f}) | near loss {100*out[1][0]:+5.1f}±{100*out[1][1]:3.1f}% ({out[1][2]:5.1f}) | shelf {100*out[2][0]:+5.2f}±{100*out[2][1]:4.2f}% ({out[2][2]:5.1f}) | blur {out[3][0]:+5.0f}±{out[3][1]:3.0f} ({out[3][2]:5.1f})',flush=True)
if __name__=='__main__':
    for src in sys.argv[1:]:
        D=load(src); mos=[D[k] for k in D if k[2]!='pn' and k[3]=='r20']; obs=sorted({k[1] for k in D}); s=fit(mos,verbose=False); print(src)
        if src!='J1708': show('MOS itself',Src(mos,s))
        for lab,oo in [(o,[o]) for o in obs]+([('FF all',FF)] if src=='CCO' else []):
            for t in ('r20','s20','d20'):
                ds=[D[(src,o,'pn',t)] for o in oo if (src,o,'pn',t) in D]
                if len(ds)==len(oo): show(f'{lab} {t}',Src(ds,s))
